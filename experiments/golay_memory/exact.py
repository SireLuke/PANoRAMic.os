"""Exact finite counts independent of the trial seed."""
import csv
from collections import Counter
from itertools import combinations
from math import comb

from memory import CODEWORDS, LEADERS, METHODS, address, decode
from run import burst


def masks(width, k, kind):
    if kind == "burst":
        # Count starts, including equivalent masks at k=0.
        for start in range(width):
            yield burst(start, k, width)
    else:
        for bits in combinations(range(width), k):
            yield sum(1 << b for b in bits)


def address_rows():
    # Prefix stores are binary subspaces. The decoded XOR offset alone
    # decides membership for every request, including high-copy decoding.
    for k in range(8):
        for kind in ("uniform", "burst"):
            hist = {m: Counter() for m in ("A24", "A12", "B", "D")}
            for width, methods in [(24, ("A24", "B", "D")), (12, ("A12",))]:
                for mask in masks(width, k, kind):
                    for m in methods:
                        hist[m][address(m, 0, mask)] += 1
            for size in (256, 4096):
                for method in METHODS:
                    offsets = hist.get(method, hist["D"])
                    total = offsets.total()
                    good = offsets[0]
                    rejected = offsets[None]
                    missing = sum(n for d, n in offsets.items() if d is not None and d >= size)
                    wrong = total - rejected - missing - good
                    silent = wrong if method == "C" else 0
                    yield [size, kind, k, method, total, good, rejected, missing,
                           wrong, wrong-silent, silent]


def multiply(a, b):
    """Truncated ordinary generating-function product through degree seven."""
    return [sum(a[i]*b[k-i] for i in range(k+1)) for k in range(8)]


def tag_rows():
    # Independent cross-check on the last decoded slice. For one block,
    # count accepted errors with and without nonzero padding.
    accepted, padded = [], []
    for k in range(8):
        deltas = Counter(decode(e) for e in masks(24, k, "uniform"))
        accepted.append(deltas.total()-deltas[None])
        padded.append(sum(n for d, n in deltas.items() if d is not None and d >= 16))
    good = [1]+[0]*7
    valid_five = good
    for _ in range(5):
        valid_five = multiply(valid_five, accepted)
    valid = multiply(valid_five, accepted)
    padding = multiply(valid_five, padded)
    for _ in range(6):
        good = multiply(good, [1, 24, 276, 2024, 0, 0, 0, 0])
    with open("counts.csv") as file:
        observed = {(int(r["size"]), int(r["k"])): int(r["exact"])
                    for r in csv.DictReader(file)
                    if r["method"] == "F" and r["mode"] == "independent_uniform"}
    for k in range(8):
        total = comb(144, k)
        yield [k, total, good[k], total-valid[k], padding[k],
               valid[k]-padding[k]-good[k], format(good[k]/total, ".12f"),
               observed[256, k], observed[4096, k]]


def main():
    weights = Counter(w.bit_count() for w in CODEWORDS)
    assert weights == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert len(LEADERS) == 2325
    with open("address_exact.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["size", "exposure", "k", "method", "masks", "exact",
                         "address_decode", "missing", "wrong_present",
                         "independent", "silent_wrong"])
        writer.writerows(address_rows())
    with open("tag_exact.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["k", "masks", "exact", "tag_decode", "padding", "independent",
                         "probability", "observed_256_of_1000", "observed_4096_of_1000"])
        writer.writerows(tag_rows())


if __name__ == "__main__":
    main()
