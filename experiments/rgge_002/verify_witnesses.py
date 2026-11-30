"""Direct-address numerical witness validation, not a lower-bound proof."""
import argparse
import json
import math
from pathlib import Path
import unittest
from copy import deepcopy
from collision_audit import ROOTS, PHI, frames

MODES = ("fixed", "weyl", "golden", "funnel", "random")

def verify(record):
    mode = record["mode"]
    ratio = record["ratio"]
    seed = record["seed"]
    if mode not in MODES or seed != 214 or ratio != PHI**-2:
        raise ValueError("unexpected configuration")
    if record["difference_count"] != 9361 or record["tail_count"] != 9361**2:
        raise ValueError("unexpected census size")
    a, b = record["witness_addresses"]
    for p in (a, b):
        if len(p) != 3 or any(type(i) is not int or not 0 <= i < len(ROOTS) for i in p):
            raise ValueError("invalid address")
    if a == b:
        raise ValueError("identical addresses")
    f = frames(mode, seed)
    def point(p):
        return [math.fsum(ratio**j * float(f[j][i,k]) for j,i in enumerate(p)) for k in range(8)]
    actual = math.dist(point(a), point(b))
    for key in ("minimum_distance", "witness_residual"):
        expected = record[key]
        if not math.isfinite(expected) or expected <= 0 or not math.isclose(actual, expected, rel_tol=0, abs_tol=1e-12):
            raise ValueError("witness mismatch: " + key)
    return {"mode": mode, "distance": actual, "scope": "direct witness reconstruction; shared frame generator"}

class Controls(unittest.TestCase):
    def test_rejections(self):
        f = frames("fixed", 214)
        d = math.dist(f[0][0], f[0][1])
        record = dict(mode="fixed", ratio=PHI**-2, seed=214, difference_count=9361,
                      tail_count=9361**2, witness_addresses=[[0,0,0],[1,0,0]],
                      minimum_distance=d, witness_residual=d)
        verify(record)
        for key, value in (("minimum_distance", d+0.01), ("witness_residual", float("nan")),
                           ("witness_addresses", [[0,0,0],[0,0,0]]),
                           ("witness_addresses", [[-1,0,0],[1,0,0]]),
                           ("witness_addresses", [[240,0,0],[1,0,0]]),
                           ("seed", 215), ("tail_count", 1)):
            bad = deepcopy(record)
            bad[key] = value
            with self.subTest(key=key, value=value), self.assertRaises(ValueError):
                verify(bad)

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("inputs", nargs="+", type=Path)
    args = p.parse_args()
    result = unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
    if not result.wasSuccessful():
        raise SystemExit(1)
    records = [json.loads(path.read_text()) for path in args.inputs]
    if sorted(r["mode"] for r in records) != sorted(MODES):
        raise ValueError("expected exactly five distinct modes")
    print(json.dumps([verify(r) for r in records], indent=2))
