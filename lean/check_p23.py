"""Run from lean/ after lake build. The archive is read only as data."""

import hashlib
import json
from pathlib import Path
import re
import struct
import subprocess
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT.parent / "experiments" / "leech24_cov_001" / "evidence"
Q10 = EVIDENCE / "P22_Q10_endpoint_evidence.zip"
DIGEST = "3bd43a02020d0fd9725ed207622f647931d0404d14060d0d743f4a4df3ce0ea6"


def lean(*args):
    return subprocess.check_output(
        ["lake", "env", "lean", *args], cwd=ROOT, text=True, encoding="utf-8"
    )


def check_axioms():
    report = lean("P23Audit.lean")
    print(report, end="")
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    expected = (ROOT / "P23Audit.lean").read_text().count("#print axioms")
    lines = report.splitlines()
    if not expected or len(lines) != expected:
        raise ValueError("Incomplete or unexpected Lean audit output")
    for line in lines:
        if line.endswith("does not depend on any axioms"):
            continue
        match = re.fullmatch(r"'P23\.[^']+' depends on axioms: \[(.+)\]", line)
        if not match or set(match[1].split(", ")) - allowed:
            raise ValueError(line)


def check_replay():
    if hashlib.sha256(Q10.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("Q10 evidence digest differs from the merged snapshot")
    values = list(map(int, lean("--run", "P23Replay.lean").splitlines()))
    if len(values) != 4 * 552 + 4096:
        raise ValueError("Unexpected replay size")
    with ZipFile(Q10) as archive:
        for offset, frame in enumerate((-1, 0, 1, 2)):
            rows = struct.unpack_from("<552I", archive.read(f"{frame}.paired.u32"))
            for i, word in enumerate(rows):
                if word != values[offset * 552 + i]:
                    raise ValueError(f"Frame {frame}, A row {i} differs from Q10")
        decoder = json.loads(archive.read("decoder.json"))
    generator = sum(1 << i for i in (0, 1, 5, 6, 7, 9, 11))
    for message, actual in enumerate(values[4 * 552:]):
        word = 0
        for i in range(12):
            if message >> i & 1:
                word ^= generator << i
        word |= (word.bit_count() % 2) << 23
        label = 0
        for test, mask in zip(decoder["tests"], decoder["decoder"], strict=True):
            if (word & test).bit_count() % 2:
                label ^= mask
        if actual != label or label != word & ~1:
            raise ValueError(f"Decoder mismatch at message {message}")
    print("Q10 replay passed for 2,208 A masks and 4,096 messages.")


if __name__ == "__main__":
    check_axioms()
    check_replay()
