"""Run or independently check the bounded, anchored SAPADAL v2 replay."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import sqlite3
import subprocess
import sys

# Isolated Python omits the script directory from the import path.
if sys.flags.isolated:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from assurance import PIN, is_hash, pinned_inputs, require, sha
import protocol


def read_packet(path):
    with path.open("rb") as stream:
        data = stream.read(8193)
    require(len(data) <= 8192, "oversized commitment packet")
    return protocol.decode(data)


def protocol_pin():
    return sha(protocol.canonical([
        sha(path.read_bytes().replace(b"\r\n", b"\n"))
        for path in (Path(__file__), Path(protocol.__file__))
    ]))


class AnchoredReplay:
    def __init__(self, expected, anchor):
        self.expected, self.anchor = expected, anchor
        self.task, self.references = pinned_inputs(check_working_copy=False)
        protocol.validate_expected(expected)

    def check_environment(self, live):
        environment = dict(live, protocol=protocol_pin())
        require(environment == self.expected["environment"], "live environment differs from independent pins")
        return environment

    def open(self, folder):
        return RuntimeJournal(folder, self)


class RuntimeJournal(protocol.Journal):
    def __init__(self, folder, policy):
        self.policy = policy
        super().__init__(folder, policy.task["limits"]["quarantine_bytes"], policy.anchor,
                         lambda rows: protocol.validate_v2(rows, policy.task, policy.expected, policy.references))

    def append(self, kind, **details):
        timestamp = datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")
        super().append(dict(schema=protocol.SCHEMA, run=self.policy.expected["run"],
                            event=kind, utc=timestamp, parent=self.head, manifest=PIN,
                            certification="blocked", **details))


def verify(folder, expected, commitment):
    """Verify a quiescent export using an independently obtained finalized commitment."""
    policy = AnchoredReplay(expected, None)
    require(set(commitment) == {"run", "count", "head"} and commitment["run"] == expected["run"]
            and type(commitment["count"]) is int and is_hash(commitment["head"]), "invalid held commitment")
    rows, head, _, _ = protocol.inventory(folder, policy.task["limits"]["quarantine_bytes"])
    require(head == commitment["head"] and len(rows) == commitment["count"], "journal differs from held commitment")
    state = protocol.validate_v2(rows, policy.task, expected, policy.references)
    return dict(schema="pan.continuity.assurance/v2", run=expected["run"], journal_head=head,
                event_count=len(rows), environment=expected["environment"], certification="blocked",
                journal_consistency="verified", execution_attestation="unestablished",
                independent_result_verification="pinned_reference_match" if state["execution"] == "complete"
                else "incomplete", **state)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("provision", "run", "status", "commitment", "verify"))
    parser.add_argument("--journal", required=True, type=Path)
    parser.add_argument("--expectations", required=True, type=Path)
    parser.add_argument("--anchor", type=Path)
    parser.add_argument("--held-commitment", type=Path)
    args = parser.parse_args()
    try:
        expected = read_packet(args.expectations)
        protocol.validate_expected(expected)
        if args.action == "verify":
            require(args.held_commitment is not None, "an independent commitment is required")
            result = verify(args.journal, expected, read_packet(args.held_commitment))
        else:
            require(args.anchor is not None and
                    not args.anchor.resolve().is_relative_to(args.journal.resolve()),
                    "an anchor outside the journal is required")
            anchor = protocol.Anchor(args.anchor, expected["run"])
            if args.action == "provision":
                require(not args.journal.exists(), "provisioning requires a new journal")
                protocol.Anchor.provision(args.anchor, expected["run"])
                result = dict(run=expected["run"], provisioned=True)
            elif args.action == "commitment":
                count, head, pending = anchor.read()
                require(pending is None and head is not None, "no quiescent finalized commitment")
                print(protocol.canonical(dict(run=expected["run"], count=count, head=head)).decode(), end="")
                return 0
            else:
                import replay
                result = replay.run(args.journal, args.action == "run", anchored=AnchoredReplay(expected, anchor))
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error, subprocess.SubprocessError) as error:
        parser.exit(1, f"Continuity refused: {error}\n")
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if result.get("execution") not in (None, "complete") else 0


if __name__ == "__main__":
    raise SystemExit(main())
