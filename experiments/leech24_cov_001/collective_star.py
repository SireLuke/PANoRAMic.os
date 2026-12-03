"""Build the packed GF(2) cut matrix for the collective star flip.

Usage: python collective_star.py leech_T.npz kernel_basis.npz wave.bin
Then compile rank_packed.c with libm4ri and run it on wave.bin.
"""
import argparse
import hashlib

import numpy as np


def binary_rank(rows):
    pivots = {}
    for row in rows:
        value = int.from_bytes(np.packbits(row), "big")
        while value:
            pivot = value.bit_length()
            if pivot not in pivots:
                pivots[pivot] = value
                break
            value ^= pivots[pivot]
    return len(pivots)


def run(transversal, basis, output):
    with np.load(transversal, allow_pickle=False) as data:
        reps = data["T"].astype(np.int16)
    with np.load(basis, allow_pickle=False) as data:
        packed = data["basis_packed"]
        if hashlib.sha256(packed.tobytes()).hexdigest() != (
            "f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab"
        ):
            raise ValueError("unexpected packed basis")
        rows = np.unpackbits(packed, axis=1)
    flipped = np.arange(2, 46)
    outside = np.r_[0:2, 46:len(reps)]
    cut = (np.abs(reps[flipped] @ reps[outside].T) == 16).astype(np.uint8)
    # Old kernel words have zero old syndrome. Only the crossing blocks change.
    syndromes = np.column_stack((
        (rows[:, outside] @ cut.T) % 2,
        (rows[:, flipped] @ cut) % 2,
    ))
    print("Crossing block rank:", binary_rank(cut))
    print("Old/new kernel intersection dimension:", len(rows) - binary_rank(syndromes))

    reps[flipped] *= -1
    # These small integral dot products are exact in binary32.
    reps = reps.astype(np.float32)
    digest = hashlib.sha256()
    with open(output, "xb") as stream:
        for start in range(0, len(reps), 256):
            dots = reps[start:start + 256] @ reps.T
            assert ((np.abs(dots) == 16).sum(axis=1) == 4600).all()
            block = np.packbits(dots == -16, axis=1, bitorder="little").tobytes()
            digest.update(block)
            stream.write(block)
    print("Matrix SHA-256:", digest.hexdigest())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("transversal", "basis", "output"):
        parser.add_argument(name)
    args = parser.parse_args()
    run(args.transversal, args.basis, args.output)
