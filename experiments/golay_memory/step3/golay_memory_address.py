"""Golay-protected memory addressing (Gobiru proposal, Cosmo build 2026-12-11).

12-bit memory address -> 24-bit extended Golay codeword G24.
Corrects up to 3 flipped bits exactly; detects 4.
Control encoding: 12-bit address duplicated (24 bits, repetition),
majority/repair by nearest duplicate; same storage budget.
Test: identical corruption applied to both; score exact retrieval.
"""
import itertools, random

# Extended Golay G24 generator: systematic [I12 | B], B from quadratic
# residue construction. Standard B matrix (rows as 12-bit ints).
B_ROWS = [
    0b110111000101, 0b101110001011, 0b011100010111, 0b111000101101,
    0b110001011011, 0b100010110111, 0b000101101111, 0b001011011101,
    0b010110111001, 0b101101110001, 0b011011100011, 0b111111111110,
]

def golay_encode(addr: int) -> int:
    """12-bit address -> 24-bit codeword (addr in high 12 bits)."""
    parity = 0
    for i in range(12):
        if (addr >> (11 - i)) & 1:
            parity ^= B_ROWS[i]
    return (addr << 12) | parity

CODEWORDS = [golay_encode(a) for a in range(4096)]

def golay_decode(word: int) -> int:
    """Nearest-codeword decode (exhaustive; exact for <=3 bit flips)."""
    best, best_d = 0, 25
    for a, cw in enumerate(CODEWORDS):
        d = bin(word ^ cw).count("1")
        if d < best_d:
            best, best_d = a, d
            if d == 0:
                break
    return best

def dup_encode(addr: int) -> int:
    return (addr << 12) | addr

def dup_decode(word: int) -> int:
    hi, lo = word >> 12, word & 0xFFF
    # nearest valid duplicated word
    best, best_d = 0, 25
    for a in (hi, lo):
        d = bin(word ^ dup_encode(a)).count("1")
        if d < best_d:
            best, best_d = a, d
    # tie / other candidates: exhaustive check is cheap enough in test
    for a in range(4096):
        d = bin(word ^ dup_encode(a)).count("1")
        if d < best_d:
            best, best_d = a, d
    return best

def corrupt(word: int, flips: int, rng: random.Random) -> int:
    for pos in rng.sample(range(24), flips):
        word ^= (1 << pos)
    return word

def run_test(trials=2000, seed=20261211):
    rng = random.Random(seed)
    print(f"{'flips':>5} {'golay exact':>12} {'dup exact':>10}")
    for flips in range(0, 7):
        g = d = 0
        for _ in range(trials):
            addr = rng.randrange(4096)
            # identical corruption positions for both encodings
            positions = rng.sample(range(24), flips) if flips else []
            gw, dw = golay_encode(addr), dup_encode(addr)
            for p in positions:
                gw ^= (1 << p); dw ^= (1 << p)
            g += golay_decode(gw) == addr
            d += dup_decode(dw) == addr
        print(f"{flips:>5} {g/trials:>12.3f} {d/trials:>10.3f}")

if __name__ == "__main__":
    # Exhaustive verification: min distance of G24 must be 8
    weights = [bin(cw).count("1") for cw in CODEWORDS if cw]
    assert min(weights) == 8, min(weights)
    # All <=3-bit corruptions of a sample of codewords decode exactly
    rng = random.Random(1)
    for addr in rng.sample(range(4096), 64):
        cw = golay_encode(addr)
        for flips in range(4):
            for positions in itertools.combinations(range(24), flips):
                w = cw
                for p in positions:
                    w ^= (1 << p)
                assert golay_decode(w) == addr
    print("exhaustive checks PASS: min distance 8, <=3 flips exact")
    run_test()

def golay_decode_checked(word: int):
    """Decode with detection: returns (addr, status).
    status 'exact' if within distance 3 of a codeword (guaranteed correct),
    'detected' if nearest codeword is distance 4 (corruption flagged,
    no guess returned as fact), 'beyond' if distance >4.
    """
    best, best_d = 0, 25
    for a, cw in enumerate(CODEWORDS):
        d = bin(word ^ cw).count("1")
        if d < best_d:
            best, best_d = a, d
    if best_d <= 3:
        return best, "exact"
    if best_d == 4:
        return None, "detected"
    return None, "beyond"

def run_detection_test(trials=2000, seed=20261211):
    rng = random.Random(seed)
    print(f"{'flips':>5} {'exact-ok':>9} {'detected':>9} {'miscorrect':>11} {'beyond':>7}")
    for flips in range(0, 8):
        ok = det = mis = bey = 0
        for _ in range(trials):
            addr = rng.randrange(4096)
            w = golay_encode(addr)
            for p in (rng.sample(range(24), flips) if flips else []):
                w ^= (1 << p)
            got, status = golay_decode_checked(w)
            if status == "exact":
                if got == addr: ok += 1
                else: mis += 1
            elif status == "detected": det += 1
            else: bey += 1
        print(f"{flips:>5} {ok/trials:>9.3f} {det/trials:>9.3f} {mis/trials:>11.3f} {bey/trials:>7.3f}")

import hashlib

def chunk_checksum(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]

class MemoryStore:
    """Chunks addressed by Golay-protected 12-bit addresses,
    content guarded by checksum. Two embankments."""
    def __init__(self):
        self.chunks = {}       # addr -> text
        self.checksums = {}    # addr -> checksum
    def store(self, addr: int, text: str) -> int:
        self.chunks[addr] = text
        self.checksums[addr] = chunk_checksum(text)
        return golay_encode(addr)
    def retrieve(self, codeword: int, expected_checksum: str):
        addr, status = golay_decode_checked(codeword)
        if status != "exact":
            return None, f"address-{status}"
        text = self.chunks.get(addr)
        if text is None:
            return None, "missing"
        if chunk_checksum(text) != expected_checksum:
            return None, "checksum-mismatch"
        return text, "ok"

def run_store_test(trials=1000, seed=7):
    rng = random.Random(seed)
    store = MemoryStore()
    facts = {i: f"memory chunk {i}: fact-{i*37%1000}" for i in range(256)}
    codewords = {a: store.store(a, t) for a, t in facts.items()}
    print(f"{'flips':>5} {'ok':>7} {'flagged':>8} {'silent-wrong':>13}")
    for flips in range(0, 8):
        ok = flag = wrong = 0
        for _ in range(trials):
            addr = rng.randrange(256)
            w = codewords[addr]
            for p in (rng.sample(range(24), flips) if flips else []):
                w ^= (1 << p)
            text, status = store.retrieve(w, store.checksums[addr])
            if status == "ok" and text == facts[addr]: ok += 1
            elif status == "ok": wrong += 1
            else: flag += 1
        print(f"{flips:>5} {ok/trials:>7.3f} {flag/trials:>8.3f} {wrong/trials:>13.3f}")

def run_binding_control(trials=1000, seed=11):
    """Gobiru negative control: wrong chunk carrying its OWN valid checksum.
    Naive check (verify fetched chunk against fetched checksum) must FAIL
    to catch mix-ups; bound check (expected checksum held independently,
    tied to requested chunk) must catch them."""
    rng = random.Random(seed)
    store = MemoryStore()
    facts = {i: f"memory chunk {i}: fact-{i*37%1000}" for i in range(256)}
    codewords = {a: store.store(a, t) for a, t in facts.items()}
    print(f"{'flips':>5} {'naive silent-wrong':>19} {'bound silent-wrong':>19} {'bound flagged':>14}")
    for flips in range(0, 8):
        naive_wrong = bound_wrong = bound_flag = 0
        for _ in range(trials):
            addr = rng.randrange(256)
            w = codewords[addr]
            for p in (rng.sample(range(24), flips) if flips else []):
                w ^= (1 << p)
            got_addr, status = golay_decode_checked(w)
            if status != "exact":
                bound_flag += 1
                continue
            if got_addr not in store.chunks:
                bound_flag += 1
                continue
            fetched_text = store.chunks[got_addr]
            fetched_checksum = store.checksums[got_addr]  # travels with chunk
            # naive: chunk verifies against its own checksum -> always passes
            if chunk_checksum(fetched_text) == fetched_checksum and got_addr != addr:
                naive_wrong += 1
            # bound: expected checksum for REQUESTED chunk, independent path
            if chunk_checksum(fetched_text) == store.checksums[addr]:
                if got_addr != addr:
                    bound_wrong += 1
            else:
                bound_flag += 1
        print(f"{flips:>5} {naive_wrong/trials:>19.3f} {bound_wrong/trials:>19.3f} {bound_flag/trials:>14.3f}")
