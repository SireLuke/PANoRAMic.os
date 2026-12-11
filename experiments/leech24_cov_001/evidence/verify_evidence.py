"""Verify outer hashes and internal archive manifests; no archive code executed."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile

root = Path(__file__).resolve().parent

def require(ok, message):
    if not ok:
        raise ValueError(message)

def entries(text):
    for line in text.splitlines():
        if line.strip():
            digest, name = line.split(maxsplit=1)
            yield digest, name.lstrip("*")

outer = inner = 0
for digest, name in entries((root / "SHA256SUMS.txt").read_text()):
    path = root / name
    require(path.is_file(), f"Missing: {name}")
    require(sha256(path.read_bytes()).hexdigest() == digest, f"Outer mismatch: {name}")
    outer += 1
    if path.suffix == ".zip":
        with ZipFile(path) as archive:
            require(archive.testzip() is None, f"CRC error: {name}")
            for expected, member in entries(archive.read("SHA256SUMS.txt").decode()):
                require(sha256(archive.read(member)).hexdigest() == expected, f"Inner mismatch: {name}: {member}")
                inner += 1
print(f"Verified {outer} payloads and {inner} internal manifest entries.")
