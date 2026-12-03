"""Enumerate all kernel weights. Run: python weight_census.py kernel_basis.npz"""
import hashlib
import sys

import numpy as np


def census(path):
    with np.load(path, allow_pickle=False) as archive:
        packed = archive["basis_packed"]
        digest = hashlib.sha256(packed.tobytes()).hexdigest()
        if digest != "f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab":
            raise ValueError("unexpected packed basis")
        rows = np.unpackbits(packed, axis=1)
        assert np.array_equal(rows[:, archive["free_cols"]], np.eye(24))

    # At a column of type t, the bit for coefficient mask m is parity(m & t).
    types = np.zeros(rows.shape[1], dtype=np.int32)
    for bit, row in enumerate(rows):
        types |= row.astype(np.int32) << bit
    spectrum = np.bincount(types, minlength=1 << 24).astype(np.int32)
    for bit in range(24):
        half = 1 << bit
        blocks = spectrum.reshape(-1, 2 * half)
        left = blocks[:, :half].copy()
        right = blocks[:, half:]
        blocks[:, :half] = left + right
        right[:] = left - right

    weights = (rows.shape[1] - spectrum) // 2
    histogram = np.bincount(weights)
    assert histogram[0] == 1 and histogram.sum() == 1 << 24
    assert np.array_equal(weights[1 << np.arange(24)], rows.sum(axis=1))
    for mask in np.flatnonzero(weights < 20000):
        selected = [i for i in range(24) if int(mask) & (1 << i)]
        direct = np.bitwise_xor.reduce(rows[selected], axis=0, initial=0)
        assert direct.sum() == weights[mask]
        print(int(mask), int(weights[mask]))
    print("weight count")
    for weight in np.flatnonzero(histogram):
        print(weight, histogram[weight])


if __name__ == "__main__":
    census(sys.argv[1])
