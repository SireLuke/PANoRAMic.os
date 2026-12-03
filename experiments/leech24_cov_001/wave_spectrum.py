"""Verify packed wave kernel lanes and enumerate all weights over GF(2).
Run: python wave_spectrum.py wave.bin wave.lanes > wave_weights.tsv
"""
import hashlib
import sys

import numpy as np


def run(matrix_path, lane_path):
    n = 98280
    lanes = np.fromfile(lane_path, dtype="<u4")
    assert lanes.shape == (n,) and lanes.max() < 1 << 24

    # For each byte position, tabulate the XOR of its selected column lanes.
    positions = np.arange(n // 8)
    table = np.zeros((len(positions), 256), dtype=np.uint32)
    for byte in range(1, 256):
        bit = byte & -byte
        table[:, byte] = table[:, byte ^ bit] ^ lanes[8 * positions + bit.bit_length() - 1]
    matrix = np.memmap(matrix_path, dtype=np.uint8, mode="r", shape=(n, n // 8))
    digest = hashlib.sha256()
    for start in range(0, n, 64):
        block = matrix[start:start + 64]
        digest.update(block)
        syndromes = np.bitwise_xor.reduce(table[positions, block], axis=1)
        assert not syndromes.any(), "nonzero wave syndrome"
    assert digest.hexdigest() == "0a0e15e03026627f5d10905b252de037c02baf02dded9e4c34320777401d2b47"

    spectrum = np.bincount(lanes, minlength=1 << 24).astype(np.int32)
    for bit in range(24):
        half = 1 << bit
        pairs = spectrum.reshape(-1, 2 * half)
        left = pairs[:, :half].copy()
        right = pairs[:, half:]
        pairs[:, :half] = left + right
        right[:] = left - right
    weights = (n - spectrum) // 2
    histogram = np.bincount(weights)
    assert histogram[0] == 1 and histogram.sum() == 1 << 24
    # Reconstruct the lightest masks directly as a check on the transform.
    byte_parity = np.array([x.bit_count() & 1 for x in range(256)], dtype=np.uint8)
    for mask in np.argsort(weights, kind="stable")[:21]:
        raw = (lanes & int(mask)).view(np.uint8).reshape(n, 4)
        word = np.bitwise_xor.reduce(byte_parity[raw], axis=1)
        assert word.sum() == weights[mask]
        print(f"mask {mask}: weight {weights[mask]}", file=sys.stderr)
    print("weight\tcount")
    for w in np.flatnonzero(histogram):
        print(f"{w}\t{histogram[w]}")


if __name__ == "__main__":
    run(*sys.argv[1:])
