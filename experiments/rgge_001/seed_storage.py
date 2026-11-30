"""RGGE stage 3: compact immutable seed and reproducible storage benchmark."""
import json
import math
import random
import time
import unittest
from rgge import ROOTS
from coupled import coupled, depth_two

SEED = bytes(x+128 for r in ROOTS for x in r)

def encode(path):
    if any(not isinstance(i,int) or not 0<=i<240 for i in path):
        raise ValueError("invalid root index")
    return bytes(path)

def decode(address):
    if any(i>=240 for i in address):
        raise ValueError("invalid root index")
    return tuple(address)

def storage(depth):
    if depth<1: raise ValueError("positive depth required")
    return {"depth":depth,"paths":240**depth,"explicit_float64_bytes":64*240**depth,
            "canonical_seed_bytes":len(SEED),"single_address_bytes":depth,
            "all_addresses_bytes":depth*240**depth}

def benchmark(depth=5,count=10000):
    rng=random.Random(214)
    addresses=[encode(tuple(rng.randrange(240) for _ in range(depth))) for _ in range(count)]
    t=time.perf_counter()
    checksum=math.fsum(coupled(decode(a))[0] for a in addresses)
    elapsed=time.perf_counter()-t
    return {"depth":depth,"queries":count,"seconds":elapsed,
            "queries_per_second":count/elapsed,"checksum":checksum,
            "scope":"lazy query throughput, not comparative speedup"}

class Audit(unittest.TestCase):
    def test_seed(self):
        self.assertEqual(len(SEED),1920)
        self.assertEqual(tuple(tuple(x-128 for x in SEED[i:i+8]) for i in range(0,len(SEED),8)),ROOTS)
    def test_address(self):
        for p in [(),(0,239,17),tuple(range(240))]:
            self.assertEqual(decode(encode(p)),p)
        with self.assertRaises(ValueError): decode(bytes([240]))
    def test_storage(self):
        self.assertEqual(storage(2)["explicit_float64_bytes"],3686400)
    def test_reconstruction(self):
        p=(1,17,239)
        self.assertEqual(coupled(p),coupled(decode(encode(p))))

if __name__=="__main__":
    import sys
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Audit))
    if not result.wasSuccessful(): raise SystemExit(1)
    report={"storage":[storage(d) for d in range(1,7)],"benchmark":benchmark()}
    if "--census" in sys.argv: report["census"]=depth_two()
    print(json.dumps(report,indent=2))
