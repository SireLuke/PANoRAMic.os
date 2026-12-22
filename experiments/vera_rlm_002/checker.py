"""Independent policy, test process, and receipt verifier. Standard library only."""
import argparse
from difflib import unified_diff
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

REPO = "SireLuke/PANoRAMic.os"
REVISION = "fa314f6334ccec600948a3d0ee4f4f6143221634"
AUTHOR_REVISION = "c6443b95f68507bfccb4ca4131b5e33c2876065a"
TARGET = "plugins/pan-commons/README.md"
BASE_HASH = "5f50bd87892753f6e96734e9a3dd528450fca3128ea13b6e8af3b2fefa0b9a3d"
NAMES = ("research-gate", "ensemble-eval", "state-handoff", "evidence-visualization", "literature-intake")
DEPENDENCIES = dict(zip(NAMES, (
    "7c2991cc88dbe94dfebdef34855564c8c46383ed6ce414dfdb7a70180459a99e",
    "b59674111caf68ce0380142baed51dd4cfe9e02fef5d9d7979a70c5ad04fd035",
    "fed93d2a884a72555424620ede0df4317b8b9c8a60c7ec99c453c4a65b9d0c1e",
    "cb8c57c04d15eb3e5f5a61b211ce539e77f2697d22cc55cc8e3f21c31f014694",
    "7ce98ac28f66fb5a4127d74a4a6b146a7ecffa2c93179dafd5b8e3571cf23751",
), strict=True))
TASK = "commons-five-skill-links/v1"
CHECK_COMMAND = ["python", "-I", "-B", "checker.py", "--test"]
LIMIT = 65_536
LEGACY = "pan.vera/engineering-run/v1"
CURRENT = "pan.vera/engineering-run/v2"
LEGACY_CHECKER = "9d27d1d689ba11711c46082faea5f162ba7de89fff4de7e6f937286d09972a80"
CLAIMS = {"model": "self-reported-by-runner", "model_digest": "self-reported-by-daemon",
          "timing": "self-reported-by-runner", "token_counts": "self-reported-by-daemon"}
REJECTIONS = {"duplicate-keys", "invalid-json", "invalid-output-type", "invalid-output-encoding",
              "proposal-too-large", "proposal-too-deep", "incomplete-output", "wrong-proposal-shape",
              "out-of-scope-proposal", "worker-error"}


def require(valid, message):
    if not valid:
        raise ValueError(message)


def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=True, allow_nan=False)


def text_hash(text):
    return sha256(text.encode("utf-8")).hexdigest()


def digest(data):
    return text_hash(canonical(data))


def bounded_text(path):
    with path.open("rb") as handle:
        data = handle.read(LIMIT + 1)
    require(len(data) <= LIMIT, "file exceeds byte limit")
    return data.decode("utf-8").replace("\r\n", "\n")


def inspect(repo):
    root = repo.resolve()

    def read(relative, pin):
        path = (root / relative).resolve()
        require(path.is_relative_to(root), "approved path escaped checkout")
        text = bounded_text(path)
        require(text_hash(text) == pin, f"approved file differs: {relative}")
        return text

    before = read(TARGET, BASE_HASH)
    for label, pin in DEPENDENCIES.items():
        read(f"plugins/pan-commons/skills/{label}/SKILL.md", pin)
    return before


def expected_patch(before):
    require(text_hash(before) == BASE_HASH, "baseline differs")
    # The verifier derives the edit from the repository's established skill directory layout.
    names = re.escape(", ".join(NAMES))
    sentence = re.compile(r"(?<=Five original portable skills: )" + names + r"(?=\.)")
    replacement = ", ".join(f"[{name}](skills/{name}/SKILL.md)" for name in NAMES)
    after, edits = sentence.subn(replacement, before)
    require(edits == 1, "expected exactly one skills sentence")
    return "".join(unified_diff(before.splitlines(keepends=True), after.splitlines(keepends=True),
                                fromfile=f"a/{TARGET}", tofile=f"b/{TARGET}"))


def check_edit(before, patch):
    require(type(patch) is str and len(patch.encode("utf-8")) <= 4096, "invalid patch size")
    require(patch == expected_patch(before), "patch changes content beyond the five approved links")
    return {"baseline": "pinned", "edit": "single approved sentence", "relative_links": len(NAMES),
            "patch_sha256": text_hash(patch)}


def checker_pin():
    return text_hash(bounded_text(Path(__file__)))


def proposal_matches(proposal):
    return proposal == {"links": {name: f"skills/{name}/SKILL.md" for name in NAMES}}


def checker_pin_for(schema):
    return LEGACY_CHECKER if schema == LEGACY else checker_pin()


def plan(schema=CURRENT):
    result = {"task": TASK, "target": TARGET, "attempts": 2, "test_command": CHECK_COMMAND,
              "checker_pin": checker_pin_for(schema)}
    if schema == CURRENT:
        result["receipt_schema"] = CURRENT
    return result


def origin():
    return {"repository": REPO, "revision": REVISION, "path": TARGET, "baseline_sha256": BASE_HASH,
            "dependencies": DEPENDENCIES}


def check_chain(rows):
    require(isinstance(rows, list) and len(rows) <= 12, "receipt count out of bounds")
    previous = "0" * 64
    for i, receipt in enumerate(rows, 1):
        require(set(receipt) == {"seq", "event", "data", "previous", "hash"}
                and receipt["seq"] == i and receipt["previous"] == previous, "broken receipt chain")
        previous = digest({key: val for key, val in receipt.items() if key != "hash"})
        require(receipt["hash"] == previous, "receipt fingerprint differs")
    return previous


def check_artifact(before, rows, *, complete=True, schema=CURRENT):
    head = check_chain(rows)
    suffix = ["worker_started", "modified", "tested"]
    prefix = ["inspected", "planned"]
    names = [r["event"] for r in rows]
    terminal = ["verified", "approval_requested"] if complete else []
    normal = prefix + suffix + terminal
    interrupted = prefix + ["worker_started", "interrupted"] + suffix + terminal
    require(names in (normal, interrupted), "unexpected successful transition sequence")
    require(rows[0]["data"] == origin() and rows[1]["data"] == plan(schema), "authorization or origin changed")
    started, modified, tested = rows[-len(terminal)-3:len(rows)-len(terminal)]
    model = started["data"]
    require(model["attempt"] == (2 if names == interrupted else 1)
            and re.fullmatch(r"[0-9a-f]{64}", model["model_digest"])
            and re.fullmatch(r"[0-9a-f]{64}", model["worker_contract_pin"]), "missing model provenance")
    if schema == CURRENT:
        require(model.get("claims") == CLAIMS, "model claims must be explicitly self-reported")
    if names == interrupted:
        require(rows[2]["data"] == {**model, "attempt": 1}
                and rows[3]["data"] == {"attempt": 1}, "invalid recovery provenance")
    data = modified["data"]
    if schema == CURRENT:
        check_raw(data["raw"], required=True)
        check_measurements(data["measurements"])
    require(proposal_matches(data["proposal"]), "worker proposal does not support the patch")
    outcome = check_edit(before, data["patch"])
    require(tested["data"] == {"command": CHECK_COMMAND, "exit": 0, "observed": outcome},
            "test receipt disagrees with independent replay")
    if complete:
        require(rows[-2]["data"] == {"checker_pin": checker_pin_for(schema), "patch_sha256": outcome["patch_sha256"]}
                and rows[-1]["data"] == {"state": "pending_human_review"},
                "verification or authority receipt differs")
    return head, outcome


def micro_signature(rows, schema=CURRENT):
    model = next(row["data"] for row in rows if row["event"] == "worker_started")
    patch = next(row["data"]["patch"] for row in rows if row["event"] == "modified")
    return {
        "schema": "pan.vera/micro-signature/v1",
        "artifact_id": "vera-rlm-002/commons-skill-links/" + text_hash(patch),
        "origin": origin(),
        "contributors": [
            {"id": "github:SireLuke", "kind": "human", "role": "source contributor",
             "basis": "repository-recorded", "evidence": AUTHOR_REVISION},
            {"id": model["model"] + "@" + model["model_digest"], "kind": "ai", "role": "patch proposal",
             "basis": "observed-run" if schema == LEGACY else "self-reported", "evidence": model["worker_contract_pin"]},
            {"id": "Codex", "kind": "ai", "role": "harness construction",
             "basis": "declared", "evidence": "VERA-RLM-002"},
        ],
        "parents": [f"git:{REPO}@{REVISION}:{TARGET}"],
        "revision_history": [{"revision": "proposal-1", "change": TASK, "parent": REVISION}],
        "verification": {"status": "checks-passed", "approval": "pending_human_review",
                         "evidence": ["receipt:tested", "receipt:verified"]},
        "dissent": [],
        "licensing": {"status": "unasserted", "note": "Origin and contributor records are retained."},
        "content_sha256": text_hash(patch),
    }


def check_raw(raw, *, required=False):
    if raw is None and not required:
        return
    require(type(raw) is dict and set(raw) == {"bytes", "sha256"} and type(raw["bytes"]) is int
            and 0 <= raw["bytes"] <= LIMIT and re.fullmatch(r"[0-9a-f]{64}", raw["sha256"]),
            "invalid raw-output fingerprint")


def check_measurements(values):
    require(type(values) is dict and set(values) == {"elapsed_ms", "prompt_tokens", "output_tokens"}
            and type(values["elapsed_ms"]) is int and values["elapsed_ms"] >= 0
            and all(values[field] is None or (type(values[field]) is int and 0 <= values[field] <= LIMIT)
                    for field in ("prompt_tokens", "output_tokens")), "invalid reported measurements")


def check_rejection(data):
    require(set(data) == {"code", "raw", "issues", "omitted"}
            and data["code"] in REJECTIONS and type(data["issues"]) is list and len(data["issues"]) <= 32
            and type(data["omitted"]) is int and 0 <= data["omitted"] <= 2048, "invalid rejection receipt")
    code = data["code"]
    check_raw(data["raw"], required=code not in {"worker-error", "invalid-output-type", "invalid-output-encoding"})
    require(bool(data["issues"]) == (code in {"duplicate-keys", "out-of-scope-proposal"})
            and (not data["omitted"] or code == "duplicate-keys"), "inconsistent rejection details")
    for issue in data["issues"]:
        if code == "duplicate-keys":
            require(set(issue) == {"scope", "field", "kind", "occurrences", "groups"}
                    and issue["scope"] in {"root", "links", "other"}
                    and issue["field"] in (*NAMES, "links", "other")
                    and issue["kind"] in {"duplicate-identical", "duplicate-conflicting"}
                    and type(issue["occurrences"]) is int and 2 <= issue["occurrences"] <= 2048
                    and type(issue["groups"]) is int and 1 <= issue["groups"] <= 2048,
                    "invalid redacted duplicate detail")
        else:
            require(set(issue) == {"field", "kind"} and issue["field"] in (*NAMES, "other")
                    and issue["kind"] in {"unknown-field", "missing-link", "target-withheld", "wrong-approved-target"},
                    "invalid redacted rejection detail")


def verify_export(repo, artifact):
    schema = artifact["schema"]
    require(schema in {LEGACY, CURRENT}, "unsupported export")
    before = inspect(repo)
    rows = artifact["receipts"]
    if schema == CURRENT and rows and rows[-1]["event"] == "worker_failed":
        head = check_chain(rows)
        sequence = [row["event"] for row in rows]
        require(sequence in (["inspected", "planned", "worker_started", "worker_failed"],
                             ["inspected", "planned", "worker_started", "interrupted", "worker_started", "worker_failed"]),
                "unexpected rejected transition sequence")
        model = rows[-2]["data"]
        require(rows[0]["data"] == origin() and rows[1]["data"] == plan()
                and model.get("claims") == CLAIMS and model["attempt"] == len(rows) // 2 - 1
                and re.fullmatch(r"[0-9a-f]{64}", model["model_digest"])
                and re.fullmatch(r"[0-9a-f]{64}", model["worker_contract_pin"]), "rejected run provenance differs")
        if len(rows) == 6:
            require(rows[2]["data"] == {**model, "attempt": 1}
                    and rows[3]["data"] == {"attempt": 1}, "invalid rejected-run recovery provenance")
        require(artifact["head"] == head and "micro_signature" not in artifact, "rejected export differs")
        check_rejection(rows[-1]["data"])
        return {"state": "rejected", "code": rows[-1]["data"]["code"], "head": head}
    head, outcome = check_artifact(before, rows, schema=schema)
    require(artifact["head"] == head and artifact["micro_signature"] == micro_signature(rows, schema),
            "export or provenance fields differ")
    return outcome


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--test", action="store_true")
    parser.add_argument("--repo", type=Path)
    parser.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.test:
        data = sys.stdin.buffer.read(LIMIT + 1)
        require(len(data) <= LIMIT, "test request exceeds limit")
        job = json.loads(data)
        result = check_edit(job["before"], job["patch"])
    else:
        if args.repo is None or args.verify is None:
            parser.error("--repo and --verify are required together")
        result = verify_export(args.repo, json.loads(bounded_text(args.verify)))
    print(canonical(result))


if __name__ == "__main__":
    main()
