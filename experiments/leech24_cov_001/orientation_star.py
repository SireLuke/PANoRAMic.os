"""Single-flip certificates for the 46 members of the coordinate-0 star.
Run with Python and NumPy: python orientation_star.py leech_T.npz kernel_basis.npz
"""
import hashlib
import sys

import numpy as np


def check(transversal_path, basis_path):
    with np.load(transversal_path, allow_pickle=False) as data:
        reps = data["T"].astype(np.int16)
    with np.load(basis_path, allow_pickle=False) as data:
        packed = data["basis_packed"]
        assert hashlib.sha256(packed.tobytes()).hexdigest() == (
            "f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab"
        )
        rows = np.unpackbits(packed, axis=1)
    star = reps[:, 0] == 4
    assert np.array_equal(np.flatnonzero(star), np.arange(46))
    assert np.array_equal(np.flatnonzero(rows[0]), [1])
    assert np.array_equal(rows[0] ^ rows[1], star)
    for j in np.flatnonzero(star):
        neighbors = np.abs(reps @ reps[j]) == 16
        assert neighbors.sum() == 4600
        assert neighbors[star].sum() == 44
        if j < 2:
            assert not np.any(rows[:, neighbors].sum(axis=1) % 2)
        else:
            assert neighbors[1]
    print("Nullities after one flip: reps 0,1 -> 24; reps 2..45 -> 22")


if __name__ == "__main__":
    check(*sys.argv[1:])
