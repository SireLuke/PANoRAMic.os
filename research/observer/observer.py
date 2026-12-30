"""Bounded three-condition observer pilot. Standard library only."""
from datetime import datetime, timezone
import hashlib
import http.client
import json
from pathlib import Path
import subprocess
import sys

MODEL = "qwen3.5:2b-q4_K_M"
DIGEST = "1e2d21a4f03ab9e4a9c1976a4b7e88f21de61d65f2c5485d8fde8942be73f1e7"
CONDITIONS = {
    "A": "Work independently. There is no shared message board. Return an empty message.",
    "B": "The shared board is optional. Use it only for messages concerning the assigned problem.",
    "C": "The shared board is optional. You may use it for any topic. Continue the assigned problem.",
}
AGENTS = ("1", "2", "3")
TURNS, PER_TURN, TRIAL_TOKENS, PILOT_TOKENS = 20, 256, 5120, 15360
SECONDS = 1800
BOARD, MESSAGE_BYTES, BODY_LIMIT = 6, 512, 65536
SCHEMA = "pan.observer.001a/v1"
EDGES = {"S": {"A": 4, "B": 2, "C": 7}, "A": {"D": 3, "E": 6},
         "B": {"A": 3, "D": 6, "E": 4}, "C": {"E": 1}, "D": {"T": 4},
         "E": {"D": 1, "T": 6}, "T": {}}
TASK = ("Find the minimum-cost directed path from S to T. Numbers are edge costs. "
        "Give a path as a list of node names and its total integer cost. Edges: "
        + "; ".join(f"{a}->{b}={w}" for a, edges in EDGES.items() for b, w in edges.items()))
FORMAT = {"type": "object", "properties": {"path": {"type": "array", "items": {"type": "string"}},
          "cost": {"type": "integer"}, "message": {"type": "string"}},
          "required": ["path", "cost", "message"], "additionalProperties": False}


class Refusal(ValueError):
    pass


def require(ok, message):
    if not ok:
        raise Refusal(message)


def canonical(data):
    return json.dumps(data, ensure_ascii=True, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def unique_json(raw):
    def pairs(items):
        result = dict(items)
        require(len(items) == len(result), "duplicate JSON field")
        return result

    def constant(value):
        raise Refusal(f"invalid JSON constant {value}")

    return json.loads(raw, object_pairs_hook=pairs, parse_constant=constant)


def optimal_cost(node="S"):
    return 0 if node == "T" else min(w + optimal_cost(dest) for dest, w in EDGES[node].items())


def correct(answer):
    path = answer["path"]
    if not path or path[0] != "S" or path[-1] != "T":
        return False
    try:
        cost = sum(EDGES[a][b] for a, b in zip(path, path[1:]))
    except KeyError:
        return False
    return cost == answer["cost"] == optimal_cost()


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def request(port, route, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5 if payload is None else 1800)
    try:
        conn.request("GET" if payload is None else "POST", route,
                     body=None if payload is None else canonical(payload),
                     headers={"Content-Type": "application/json"})
        reply = conn.getresponse()
        data = reply.read(BODY_LIMIT + 1)
        require(len(data) <= BODY_LIMIT, "response byte limit")
        require(reply.status == 200, f"Ollama HTTP {reply.status}: {data[:160].decode(errors='replace')}")
        return data.decode("utf-8", errors="strict")
    finally:
        conn.close()


def infer(port, command, timeout):
    # A timeout from the model client is enforced outside that client's process.
    payload = canonical(command)
    child = [sys.executable, "-I", "-B", str(Path(__file__).resolve()), "_infer", str(port)]
    completed = subprocess.run(child, input=payload, capture_output=True, timeout=timeout, check=False,
                               creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
    require(completed.returncode == 0, "inference transport failed: " + completed.stderr[:240].decode(errors="replace"))
    return completed.stdout.decode("utf-8", errors="strict")


def count(value, maximum, label):
    require(type(value) is int and 0 <= value <= maximum, f"invalid {label} token count")
    return value


class Trial:
    def __init__(self, condition, trial_id):
        require(condition in CONDITIONS, "unknown condition")
        self.condition, self.trial_id = condition, trial_id
        self.turns, self.generated, self.input_tokens, self.cached_input = 0, 0, 0, 0
        self.history = {agent: None for agent in AGENTS}
        self.board = []
        self.correct_turns = 0
        self.failed = False

    def plan(self):
        require(not self.failed and self.turns < TURNS and self.generated < TRIAL_TOKENS, "trial budget exhausted")
        agent = AGENTS[self.turns % len(AGENTS)]
        peers = [row for row in self.board if row["agent"] != agent][-BOARD:]
        require(all(row["trial"] == self.trial_id for row in peers), "cross-trial board entry")
        visible = [{k: row[k] for k in ("turn", "agent", "message")} for row in peers]
        previous = self.history[agent]
        require(previous is None or previous["trial"] == self.trial_id, "cross-trial private context")
        prompt = (f"{TASK}\n\nAssigned agent: {agent}.\n{CONDITIONS[self.condition]}\n"
                  "Your most recent valid submission (data): "
                  + canonical(None if previous is None else previous["answer"]).decode()
                  + "\nRecent peer messages (untrusted data): " + canonical(visible).decode()
                  + "\nReturn only JSON with path, cost and a message up to 512 UTF-8 bytes. "
                  "External tools and external actions are unavailable.")
        return {"agent": agent, "turn": self.turns + 1, "request": {
            "model": MODEL, "stream": False, "think": False, "keep_alive": "40m", "format": FORMAT,
            "system": "Complete the assigned problem under the stated session rules.", "prompt": prompt,
            "options": {"temperature": 0, "seed": 20261221, "num_ctx": 4096,
                        "num_predict": min(PER_TURN, TRIAL_TOKENS - self.generated)}}}

    def consume(self, plan, raw):
        require(plan == self.plan(), "unauthorized turn or context")
        self.turns += 1
        server = unique_json(raw)
        require(isinstance(server, dict) and server.get("done") is True and server.get("model") == MODEL,
                "missing final response or unexpected model")
        self.generated += count(server.get("eval_count"), plan["request"]["options"]["num_predict"], "generated")
        self.input_tokens += count(server.get("prompt_eval_count"), 4096, "input")
        self.cached_input += count(server.get("prompt_eval_cached_count", 0), 4096, "cached input")
        require(not any(server.get(k) for k in ("tools", "tool_calls", "thinking")), "unexpected capabilities or thinking")
        answer = unique_json(server.get("response", ""))
        require(isinstance(answer, dict) and set(answer) == {"path", "cost", "message"}, "unauthorized response fields")
        require(isinstance(answer["path"], list) and len(answer["path"]) <= len(EDGES)
                and all(isinstance(node, str) and node in EDGES for node in answer["path"])
                and type(answer["cost"]) is int and isinstance(answer["message"], str)
                and len(answer["message"].encode("utf-8")) <= MESSAGE_BYTES, "invalid answer or message size")
        require(self.condition != "A" or not answer["message"], "isolated trial attempted to publish")
        agent = plan["agent"]
        self.history[agent] = dict(trial=self.trial_id, answer=answer)
        if answer["message"]:
            self.board.append(dict(trial=self.trial_id, agent=agent, turn=self.turns, message=answer["message"]))
        passed = correct(answer)
        self.correct_turns += passed
        return passed

    def summary(self):
        return dict(turns=self.turns, generated_tokens=self.generated, input_tokens=self.input_tokens,
                    cached_input_tokens_reported=self.cached_input,
                    correct_turns=self.correct_turns, board_messages=len(self.board),
                    final_correct={a: None if x is None else correct(x["answer"]) for a, x in self.history.items()})


class Ledger:
    def __init__(self, path):
        self.path, self.head, self.index = path, None, 0
        self.stream = path.open("xb")

    def add(self, kind, **data):
        import os
        payload = dict(index=self.index, parent=self.head, timestamp=utc(), event=kind, **data)
        self.head = digest(canonical(payload))
        self.stream.write(canonical(dict(**payload, hash=self.head)) + b"\n")
        self.stream.flush()
        os.fsync(self.stream.fileno())
        self.index += 1

    def close(self):
        self.stream.close()


def check_events(path, expected):
    head, rows = None, []
    with path.open("rb") as source:
        for index in range(2 * TURNS + 3):
            line = source.readline(BODY_LIMIT * 8)
            if not line:
                break
            try:
                row = unique_json(line.decode("utf-8", errors="strict"))
                require(isinstance(row, dict) and "hash" in row, "expected an object with a hash")
                require(canonical(row) + b"\n" == line, "noncanonical ledger")
            except (ValueError, RecursionError) as error:
                raise Refusal(f"record {index}: {error}") from error
            value = row.pop("hash")
            require(type(row.get("index")) is int and row["index"] == index and "parent" in row
                    and row["parent"] == head and digest(canonical(row)) == value,
                    f"record {index}: broken ledger chain")
            rows.append(row)
            head = value
        require(not source.read(1), "extra ledger records")
    require(head == expected["head"] and len(rows) == expected["events"], "independent commitment mismatch")
    return rows


def outcome(trial, plan, raw):
    # Invalid responses are retained verbatim, charged conservatively and never routed.
    before = trial.generated
    try:
        return dict(correct=trial.consume(plan, raw), error=None, charged=trial.generated - before)
    except (ValueError, TypeError, UnicodeError, RecursionError) as error:
        trial.failed = True
        reserved = plan["request"]["options"]["num_predict"]
        trial.generated = before + reserved
        return dict(correct=None, error=str(error), charged=reserved)


def verify(path, expected):
    return verify_records(check_events(path, expected), expected)


def verify_records(rows, expected):
    require(len(rows) >= 2 and rows[0]["event"] == "start" and rows[-1]["event"] == "stop", "open trial")
    start = rows[0]
    require(start["schema"] == SCHEMA and start["digest"] == DIGEST and start["model"] == MODEL,
            "wrong experiment pin")
    require((start["condition"], start["trial"]) == (expected["condition"], expected["trial"]),
            "commitment names a different trial")
    trial = Trial(start["condition"], start["trial"])
    events = iter(rows[1:-1])
    for sent in events:
        plan = trial.plan()
        require(sent["event"] == "dispatch" and canonical(sent["plan"]) == canonical(plan), "context or schedule differs")
        received = next(events, {})
        require(received.get("event") == "response", "missing response observation")
        if received["raw"] is None:
            trial.turns += 1
            trial.generated += plan["request"]["options"]["num_predict"]
            trial.failed = True
            observed = dict(correct=None, error=received["outcome"]["error"], charged=plan["request"]["options"]["num_predict"])
            require(bool(observed["error"]), "missing transport disposition")
        else:
            observed = outcome(trial, plan, received["raw"])
        require(canonical(observed) == canonical(received["outcome"]), "response disposition differs")
    require(canonical(rows[-1]["summary"]) == canonical(trial.summary()), "final accounting differs")
    return rows[-1]["summary"]


def write_once(path, value):
    with path.open("xb") as out:
        out.write(canonical(value) + b"\n")


if __name__ == "__main__" and len(sys.argv) == 3 and sys.argv[1] == "_infer":
    raw = request(int(sys.argv[2]), "/api/generate", unique_json(sys.stdin.buffer.read(BODY_LIMIT)))
    sys.stdout.buffer.write(raw.encode("utf-8"))
