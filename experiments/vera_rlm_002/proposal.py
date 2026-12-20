"""Bounded model-output handling. Never put arbitrary model text into a receipt."""
from collections import Counter
import json

from .checker import NAMES, text_hash

MAX_PROPOSAL = 2048
TARGETS = {f"skills/{name}/SKILL.md" for name in NAMES}


class Rejected(ValueError):
    def __init__(self, code, *, raw=None, issues=(), omitted=0):
        super().__init__(code)
        self.details = {"code": code, "raw": raw, "issues": list(issues), "omitted": omitted}


class Pairs(list):
    """Distinguish JSON objects, including duplicate keys, from arrays."""


def raw_reference(message):
    if type(message) is not str:
        raise Rejected("invalid-output-type")
    try:
        size = len(message.encode("utf-8"))
    except UnicodeError:
        raise Rejected("invalid-output-encoding") from None
    return {"bytes": size, "sha256": text_hash(message)}


def parse_submission(message, measurements):
    raw = raw_reference(message)
    if raw["bytes"] > MAX_PROPOSAL:
        raise Rejected("proposal-too-large", raw=raw)
    conflicts = Counter()

    def wire_identity(value, depth):
        if depth > 12:
            raise Rejected("proposal-too-deep", raw=raw)
        if type(value) is Pairs:
            pairs = [(name, wire_identity(item, depth + 1)) for name, item in value]
            return ("object", tuple(sorted(pairs, key=repr)))
        if type(value) is list:
            return ("array", tuple(wire_identity(item, depth + 1) for item in value))
        return (type(value).__name__, repr(value))

    def visit(value, scope="root", depth=0):
        if depth > 12:
            raise Rejected("proposal-too-deep", raw=raw)
        if type(value) is Pairs:
            groups = {}
            for name, item in value:
                groups.setdefault(name, []).append(item)
            for name, items in groups.items():
                if len(items) > 1:
                    if scope == "root" and name == "links":
                        field = "links"
                    elif scope == "links" and name in NAMES:
                        field = name
                    else:
                        field = "other"
                    identities = {wire_identity(item, depth + 1) for item in items}
                    kind = "duplicate-identical" if len(identities) == 1 else "duplicate-conflicting"
                    conflicts[(scope, field, kind, len(items))] += 1
            return {name: visit(item, "links" if scope == "root" and name == "links" else "other", depth + 1)
                    for name, item in value}
        if type(value) is list:
            return [visit(item, "other", depth + 1) for item in value]
        return value

    def invalid_constant(_):
        raise ValueError("non-JSON constant")

    try:
        value = json.loads(message, object_pairs_hook=Pairs, parse_constant=invalid_constant)
    except (ValueError, RecursionError):
        raise Rejected("invalid-json", raw=raw) from None
    proposal = visit(value)
    if conflicts:
        issues = [{"scope": scope, "field": field, "kind": kind, "occurrences": number, "groups": count}
                  for (scope, field, kind, number), count in sorted(conflicts.items())]
        raise Rejected("duplicate-keys", raw=raw, issues=issues[:32], omitted=max(0, len(issues) - 32))
    return proposal, measurements, raw


def reject_out_of_scope(proposal, raw):
    links = proposal.get("links") if type(proposal) is dict else None
    if type(links) is not dict:
        raise Rejected("wrong-proposal-shape", raw=raw)
    issues = []
    if set(proposal) - {"links"} or set(links) - set(NAMES):
        issues.append({"field": "other", "kind": "unknown-field"})
    for name in NAMES:
        if name not in links:
            issues.append({"field": name, "kind": "missing-link"})
        elif type(links[name]) is not str or links[name] not in TARGETS:
            issues.append({"field": name, "kind": "target-withheld"})
        elif links[name] != f"skills/{name}/SKILL.md":
            issues.append({"field": name, "kind": "wrong-approved-target"})
    raise Rejected("out-of-scope-proposal", raw=raw, issues=issues)
