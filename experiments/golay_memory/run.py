"""Paired synthetic Step 4 trials. Standard library only."""
import csv
from collections import Counter
from dataclasses import replace
from math import lcm
from random import Random

from memory import BITS, METHODS, Fault, address, retrieve, store

SEED = 20261211
TRIALS = 1000
MODES = ("address_random", "address_burst", "independent_uniform",
         "independent_block", "traveling", "payload", "address_independent",
         "address_payload_independent", "correlated_burst")
FAILURES = ("address_decode", "missing", "tag_decode", "padding", "independent",
            "traveling", "tag_decode+traveling", "padding+traveling",
            "independent+traveling")


def burst(start, k, width):
    return sum(1 << ((start+i) % width) for i in range(k))


def sample(rng, k, width):
    return sum(1 << p for p in rng.sample(range(width), k))


def draw(rng, mode, k, widths):
    """Return shared metadata faults and payload masks by fetched bit length."""
    if mode == "correlated_burst":
        start = rng.randrange(lcm(24, 64, 144, *widths))
        fault = Fault(*(burst(start, k, w) for w in (24, 12, 64, 144, 64)))
        return fault, {w: burst(start, k, w) for w in widths}
    if mode == "address_burst":
        start = rng.randrange(24)
        return Fault(burst(start, k, 24), burst(start, k, 12)), {}
    if mode == "independent_block":
        start = rng.randrange(144)
        block, offset = divmod(start, 24)
        return Fault(independent=burst(rng.randrange(64), k, 64),
                     protected=burst(offset, k, 24) << (24*block)), {}
    fault = Fault()
    if mode.startswith("address"):
        fault = replace(fault, window=sample(rng, k, 24), confined=sample(rng, k, 12))
    if "independent" in mode:
        fault = replace(fault, independent=sample(rng, k, 64), protected=sample(rng, k, 144))
    if mode == "traveling":
        fault = replace(fault, traveling=sample(rng, k, 64))
    payloads = {}
    if "payload" in mode:
        # Restrict one random ordering to each actual length. The first k
        # eligible indices are a uniform k-subset even for shorter records.
        order = rng.sample(range(max(widths)), max(widths))
        for w in widths:
            payloads[w] = sum(1 << p for p in [i for i in order if i < w][:k])
    return fault, payloads


def cell(records, widths, rng, mode, k):
    totals = {m: Counter() for m in METHODS}
    for _ in range(TRIALS):
        request = rng.randrange(len(records))
        substitute = None
        if mode == "substitution":
            substitute = (request + rng.randrange(1, len(records))) % len(records)
            fault, payloads = Fault(), {}
        else:
            fault, payloads = draw(rng, mode, k, widths)
        for method, counts in totals.items():
            applied = fault
            if payloads:
                mask = fault.confined if method == "A12" else fault.window
                got = address(method, request, mask)
                if got is not None and got < len(records):
                    applied = replace(fault, payload=payloads[8*len(records[got].data)])
            counts[retrieve(records, method, request, applied, substitute)] += 1
    for method, counts in totals.items():
        rejected = sum(counts[f] for f in FAILURES)
        assert counts["exact"] + rejected + counts["silent_wrong"] == TRIALS
        yield [len(records), mode, k, method, BITS[method], TRIALS,
               counts["exact"], rejected, counts["silent_wrong"],
               *(counts[f] for f in FAILURES)]


def main():
    rng = Random(SEED)
    with open("counts.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["size", "mode", "k", "method", "bits", "trials",
                         "exact", "flagged", "silent_wrong", *FAILURES])
        for size in (256, 4096):
            records = store(size)
            widths = sorted({8*len(r.data) for r in records})
            for mode in MODES:
                for k in range(8):
                    writer.writerows(cell(records, widths, rng, mode, k))
            writer.writerows(cell(records, widths, rng, "substitution", None))


if __name__ == "__main__":
    main()
