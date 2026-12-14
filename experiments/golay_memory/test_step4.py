"""Independent sphere counts and end-to-end invariants for the frozen grid."""
import csv
import unittest
from collections import Counter
from itertools import combinations
from math import comb
from random import Random

import memory
from run import FAILURES, MODES, burst, draw
from step3 import golay_memory_address as reference


def read(path):
    with open(path) as file:
        return list(csv.DictReader(file))


def sphere(weight, k):
    """Weight-k masks within distance three of one weight-w center."""
    return sum(comb(weight, overlap)*comb(24-weight, k-overlap)
               for overlap in range(k+1) if weight+k-2*overlap <= 3)


def accepted(limit, k):
    # Systematic address deltas below limit, including zero.
    weights = Counter(x.bit_count() for x in reference.CODEWORDS[:limit])
    return sum(n*sphere(w, k) for w, n in weights.items())


class DecoderTests(unittest.TestCase):
    def test_reference_all_cosets(self):
        # One representative per syndrome, translated by a nonconstant message.
        self.assertEqual(len(memory.LEADERS), 2325)
        for s in range(4096):
            word = reference.golay_encode((97*s+1) % 4096) ^ s
            decoded, status = reference.golay_decode_checked(word)
            self.assertEqual(memory.decode(word), decoded)
            self.assertEqual(status, "detected" if decoded is None else "exact")

    def test_four_flips(self):
        for positions in combinations(range(24), 4):
            mask = sum(1 << p for p in positions)
            self.assertIsNone(memory.decode(mask))
            self.assertEqual(memory.decode_tag(mask << 120), (None, "tag_decode"))

    def test_high_tie(self):
        # The reference also tries every other possible duplicate.
        for word in (0x001fff, 0xdeadbe, 0xfff000, 0xabcdef, 0x000001):
            self.assertEqual(memory.address("B", 0, word), reference.dup_decode(word))

    def test_padding(self):
        for tag in (0, (1 << 64)-1, 0x0102030405060708):
            coded = memory.encode_tag(tag)
            self.assertEqual(memory.decode_tag(coded), (tag, None))
            for bit in range(4, 12):
                # A valid final codeword with the same low nibble must fail.
                changed = coded ^ (reference.golay_encode(1 << bit) << 120)
                self.assertEqual(memory.decode_tag(changed), (None, "padding"))
        records = memory.store(256)
        self.assertEqual(records[0].tag.to_bytes(8, "little").hex(),
                         reference.chunk_checksum("memory chunk 0: fact-0"))
        # Five flips can also induce this padding error by miscorrection.
        octad = next(x for x in reference.CODEWORDS if x.bit_count() == 8 and x >> 16)
        support = [i for i in range(24) if octad >> i & 1]
        fault = memory.Fault(protected=sum(1 << (120+i) for i in support[:5]))
        for method in ("F", "G"):
            self.assertEqual(memory.retrieve(records, method, 0, fault), "padding")

    def test_rehash_and_binding(self):
        records = memory.store(256)
        fault = memory.Fault(payload=0x80)
        self.assertEqual(memory.retrieve(records, "E", 1, fault), "independent+traveling")
        switch = memory.Fault(window=reference.golay_encode(1))
        self.assertEqual(memory.retrieve(records, "C", 0, switch), "silent_wrong")
        self.assertEqual(memory.retrieve(records, "G", 0, switch), "independent")
        for m in memory.METHODS:
            self.assertEqual(memory.retrieve(records, m, 0, memory.Fault(), 1), "silent_wrong")

    def test_fault_shapes(self):
        self.assertEqual(burst(23, 3, 24), (1 << 23) | 3)
        rng = Random(9)
        for k in range(8):
            for mode in MODES:
                f, data = draw(rng, mode, k, [168, 176, 184])
                active = ("address" in mode, "independent" in mode,
                          mode == "traveling", "payload" in mode)
                fields = ([f.window, f.confined], [f.independent, f.protected],
                          [f.traveling], list(data.values()) or [0])
                for enabled, masks in zip(active, fields):
                    for mask in masks:
                        self.assertEqual(mask.bit_count(), k if enabled or mode == "correlated_burst" else 0)
                if mode == "independent_block" and k:
                    self.assertEqual(len({p//24 for p in range(144) if f.protected >> p & 1}), 1)


class CountTests(unittest.TestCase):
    def test_address(self):
        rows = read("address_exact.csv")
        self.assertEqual(len(rows), 256)
        for row in rows:
            size, k, m = int(row["size"]), int(row["k"]), row["method"]
            n = int(row["masks"])
            uniform = row["exposure"] == "uniform"
            width = 12 if m == "A12" else 24
            self.assertEqual(n, comb(width, k) if uniform else width)
            if m in ("A24", "B", "A12"):
                good = comb(width-12, k) if uniform else (width if not k else max(width-11-k, 0))
                valid = n
                free = width-12 + (8 if size == 256 else 12)
                present = comb(free, k) if uniform else (width if not k or free == width else free-k+1)
            elif uniform:
                good = sphere(0, k)
                valid = accepted(4096, k)
                present = accepted(size, k)
            else:
                # Independent direct lookup for the small burst space.
                dec = [reference.golay_decode_checked(burst(i, k, 24))[0] for i in range(24)]
                valid = sum(x is not None for x in dec)
                present = sum(x is not None and x < size for x in dec)
                good = dec.count(0)
            self.assertEqual([int(row[t]) for t in ("exact", "address_decode", "missing",
                                                    "wrong_present", "silent_wrong")],
                             [good, n-valid, valid-present, present-good, (present-good if m=="C" else 0)])

    def test_tag(self):
        # Up to seven flips, at most one block can exceed radius three.
        for row in read("tag_exact.csv"):
            k = int(row["k"])
            n = comb(144, k)
            failed = rejected = padding = 0
            for w in range(4, k+1):
                rest = comb(120, k-w)
                failed += 6*comb(24, w)*rest
                rejected += 6*(comb(24, w)-accepted(4096, w))*rest
                padding += (accepted(4096, w)-accepted(16, w))*rest
            self.assertEqual([int(row[t]) for t in ("masks", "exact", "tag_decode", "padding", "independent")],
                             [n, n-failed, rejected, padding, failed-rejected-padding])

    def test_grid(self):
        rows = read("counts.csv")
        self.assertEqual(len(rows), 1168)
        grid = {}
        for r in rows:
            size, mode, m = int(r["size"]), r["mode"], r["method"]
            k = int(r["k"]) if r["k"] else None
            outcomes = tuple(int(r[key]) for key in ("exact", "flagged", "silent_wrong", *FAILURES))
            self.assertEqual(int(r["trials"]), 1000)
            self.assertEqual(sum(outcomes[:3]), 1000)
            self.assertEqual(sum(outcomes[3:]), outcomes[1])
            if k == 0:
                self.assertEqual(outcomes[0], 1000)
            if k is None:
                self.assertEqual(outcomes[2], 1000)
            if mode == "independent_block" and k == 4 and m in ("F", "G"):
                self.assertEqual(int(r["tag_decode"]), 1000)
            grid[size, mode, k, m] = outcomes
        for size in (256, 4096):
            for mode in (*MODES, "substitution"):
                for k in ([None] if mode == "substitution" else range(8)):
                    group = {m: grid[size, mode, k, m] for m in memory.METHODS}
                    if mode in ("address_random", "address_burst"):
                        for m in ("E", "F", "G"):
                            self.assertEqual(group[m], group["D"])
                    if mode in ("independent_block", "independent_uniform", "address_independent"):
                        self.assertEqual(group["F"], group["G"])


if __name__ == "__main__":
    unittest.main()
