"""Proposal-only adapter for two installed, bounded loopback Ollama model tags."""
from contextlib import closing
from http.client import HTTPConnection
import json
from pathlib import Path
import re
from time import perf_counter

from .proposal import Rejected, parse_submission, raw_reference
from .checker import CLAIMS, NAMES, bounded_text, canonical, digest, require, text_hash

MODELS = ("qwen3.5:2b-q4_K_M", "phi4-mini:latest")
OPTIONS = {"num_ctx": 2048, "num_predict": 256, "temperature": 0, "seed": 42}
TARGETS = sorted(f"skills/{name}/SKILL.md" for name in NAMES)
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["links"],
          "properties": {"links": {"type": "object", "additionalProperties": False, "required": list(NAMES),
                                   "properties": {name: {"type": "string", "enum": TARGETS} for name in NAMES}}}}
PROMPT = (
    "Propose one safe documentation edit. Return a JSON object with a links object mapping each "
    "named skill to an exact path copied from the supplied inventory. Match the directory name "
    "to the skill name. Include the skills/ prefix. Do not return Markdown, prose or commands."
)
MAX_RESPONSE = 65_536
TIMEOUT_SECONDS = 30


def request(path, body=None):
    # Fixed loopback, no credentials, proxy, redirect, or tool API.
    with closing(HTTPConnection("127.0.0.1", 11434, timeout=TIMEOUT_SECONDS)) as connection:
        connection.request("GET" if body is None else "POST", path,
                           None if body is None else canonical(body).encode(),
                           {"Content-Type": "application/json"})
        with connection.getresponse() as reply:
            require(reply.status == 200, f"local Ollama returned HTTP {reply.status}")
            payload = reply.read(MAX_RESPONSE + 1)
    require(len(payload) <= MAX_RESPONSE, "Ollama response exceeds byte limit")
    return json.loads(payload)


class LocalWorker:
    def __init__(self, model):
        require(model in MODELS, "model must be an approved local tag")
        entries = request("/api/tags")["models"]
        item = next((x for x in entries if x["name"] == model), None)
        require(item is not None and 0 < item["size"] <= 3_500_000_000
                and not (item.get("remote_host") or item.get("remote_model")),
                "model must already be installed locally and fit the 3.5 GB capability limit")
        details = request("/api/show", {"model": model, "verbose": False})
        require(details.get("model_info") and not (details.get("remote_host") or details.get("remote_model")),
                "local model metadata unavailable")
        pin = item["digest"]
        require(re.fullmatch(r"[0-9a-f]{64}", pin), "invalid installed model digest")
        self.identity = {"model": model, "model_digest": pin, "model_bytes": item["size"], "claims": CLAIMS,
                         "worker_contract_pin": digest({"prompt": PROMPT, "schema": SCHEMA, "options": OPTIONS,
                                                        "adapter": text_hash(bounded_text(Path(__file__))),
                                                        "parser": text_hash(bounded_text(Path(__file__).with_name("proposal.py")))})}

    def propose(self):
        task = {"labels": NAMES, "target_inventory": TARGETS}
        start = perf_counter()
        response = request("/api/chat", {
            "model": self.identity["model"],
            "messages": [{"role": "system", "content": PROMPT}, {"role": "user", "content": canonical(task)}],
            "format": SCHEMA, "options": OPTIONS, "stream": False, "think": False,
        })
        message = response["message"]["content"]
        if response.get("done") is not True or response.get("done_reason") == "length":
            raise Rejected("incomplete-output", raw=raw_reference(message))
        stats = {"elapsed_ms": round((perf_counter() - start) * 1000)}
        for dest, name in (("prompt_tokens", "prompt_eval_count"), ("output_tokens", "eval_count")):
            count = response.get(name)
            stats[dest] = count if type(count) is int and 0 <= count <= 65_536 else None
        return parse_submission(message, stats)
