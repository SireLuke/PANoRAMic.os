"""Step 3 protocol (Val design, Lucas greenlight 2026-12-11, Cosmo build).

Four controls, full storage overhead charged:
 A raw address (12b) + independent checksum (16 hex = 64b stored separately)
 B duplicated address (24b) + independent checksum
 C Golay address (24b) + traveling checksum
 D Golay address (24b) + independent checksum
Corruption: random flips, clustered flips (contiguous burst),
verification-path corruption (checksum bits flipped).
Score: exact / flagged / silent-wrong. Overhead reported per method.
"""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from golay_memory_address import (MemoryStore, golay_encode, dup_encode,
    dup_decode, golay_decode_checked, chunk_checksum)

OVERHEAD = {  # bits charged per memory chunk, address + checksum path
    "A raw+indep": 12 + 64,
    "B dup+indep": 24 + 64,
    "C golay+travel": 24 + 64,
    "D golay+indep": 24 + 64,
}

def run(trials=1000, seed=20261211):
    rng = random.Random(seed)
    store = MemoryStore()
    facts = {i: f"memory chunk {i}: fact-{i*37%1000}" for i in range(256)}
    for a, t in facts.items():
        store.store(a, t)
    methods = list(OVERHEAD)
    for mode in ("random", "clustered", "verify-path"):
        print(f"\n== corruption: {mode} ==")
        print(f"{'flips':>5} " + " ".join(f"{m:>28}" for m in methods))
        for flips in range(0, 8):
            res = {m: [0,0,0] for m in methods}  # exact flagged silent
            for _ in range(trials):
                addr = rng.randrange(256)
                if flips == 0:
                    positions = []
                elif mode == "clustered":
                    start = rng.randrange(24)
                    positions = [(start+i) % 24 for i in range(flips)]
                else:
                    positions = rng.sample(range(24), flips)
                expected = store.checksums[addr]
                # verification-path corruption: flip bits in expected checksum
                exp_corrupt = expected
                if mode == "verify-path" and flips:
                    b = bytearray(bytes.fromhex(expected))
                    for p in rng.sample(range(64), flips):
                        b[p//8] ^= (1 << (p % 8))
                    exp_corrupt = b.hex()
                for m in methods:
                    if m.startswith("A"):
                        w = addr
                        for p in positions:
                            if p < 12: w ^= (1 << p)
                        got = w
                        ok_addr = got in store.chunks
                        text = store.chunks.get(got)
                        chk_ok = ok_addr and chunk_checksum(text) == exp_corrupt
                    elif m.startswith("B"):
                        w = dup_encode(addr)
                        for p in positions: w ^= (1 << p)
                        got = dup_decode(w)
                        text = store.chunks.get(got)
                        chk_ok = text is not None and chunk_checksum(text) == exp_corrupt
                    elif m.startswith("C"):
                        w = golay_encode(addr)
                        for p in positions: w ^= (1 << p)
                        got, status = golay_decode_checked(w)
                        if status != "exact":
                            res[m][1] += 1; continue
                        text = store.chunks.get(got)
                        if text is None:
                            res[m][1] += 1; continue
                        chk_ok = chunk_checksum(text) == store.checksums[got]
                    else:  # D
                        w = golay_encode(addr)
                        for p in positions: w ^= (1 << p)
                        got, status = golay_decode_checked(w)
                        if status != "exact":
                            res[m][1] += 1; continue
                        text = store.chunks.get(got)
                        if text is None:
                            res[m][1] += 1; continue
                        chk_ok = chunk_checksum(text) == exp_corrupt
                    if chk_ok and got == addr: res[m][0] += 1
                    elif chk_ok: res[m][2] += 1
                    else: res[m][1] += 1
            cells = []
            for m in methods:
                e, f, s = [x/trials for x in res[m]]
                cells.append(f"ok{e:.2f} fl{f:.2f} sw{s:.2f}")
            print(f"{flips:>5} " + " ".join(f"{c:>28}" for c in cells))
    print("\noverhead bits/chunk:", OVERHEAD)

if __name__ == "__main__":
    run()
