"""Portable fingerprints for trusted local contract and implementation sources."""
from hashlib import sha256
import json
from pathlib import Path
import re


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value):
    return sha256(encode(value).encode("utf-8")).hexdigest()


def is_digest(value):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def implementation_digest(name):
    # read_text normalizes line endings, keeping the same revision portable across checkouts.
    source = Path(__file__).with_name(name).read_text(encoding="utf-8")
    return sha256(source.encode("utf-8")).hexdigest()
