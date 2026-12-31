"""Replay the archived Janus experiments without rewriting their outputs."""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def verify(folder):
    lines = (folder / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    for line in lines:
        expected, name = line.split(maxsplit=1)
        if hashlib.sha256((folder / name).read_bytes()).hexdigest() != expected:
            raise SystemExit(f"Hash mismatch in {folder / name}")
    print(f"PASS {folder.relative_to(ROOT)} ({len(lines)} hashes)", flush=True)


def main():
    for directory in (".", "002/supplement", "003"):
        verify(ROOT / directory)
    for script in ("002/base/check.py", "002/supplement/extend.py", "003/check.py"):
        path = ROOT / script
        result = subprocess.check_output([sys.executable, path.name], cwd=path.parent)
        if result.replace(b"\r\n", b"\n") != (path.parent / "results.json").read_bytes():
            raise SystemExit(f"Archived output mismatch in {script}")
        print(f"PASS {script} matches results.json", flush=True)
    subprocess.run(["node", "test-demo.cjs"], cwd=ROOT / "003", check=True)


if __name__ == "__main__":
    main()
