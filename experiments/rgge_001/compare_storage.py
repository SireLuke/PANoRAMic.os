"""Compare explicit coordinate caching with procedural queries on identical addresses."""
import itertools
import json
import random
import time
import tracemalloc
import unittest
from array import array
from coupled import coupled
from seed_storage import encode, decode

def compare(width=16, queries=10000):
    paths=[encode(p) for p in itertools.product(range(width),repeat=3)]
    rng=random.Random(214)
    indices=[rng.randrange(len(paths)) for _ in range(queries)]
    tracemalloc.start()
    t=time.perf_counter()
    cache=array("d")
    for p in paths: cache.extend(coupled(decode(p)))
    build=time.perf_counter()-t
    _,peak=tracemalloc.get_traced_memory()
    tracemalloc.stop()
    t=time.perf_counter()
    explicit=[cache[8*i+k] for i in indices for k in range(8)]
    cached_time=time.perf_counter()-t
    t=time.perf_counter()
    lazy=[v for i in indices for v in coupled(decode(paths[i]))]
    lazy_time=time.perf_counter()-t
    if explicit!=lazy: raise AssertionError("coordinate mismatch")
    return {"addresses":len(paths),"queries":queries,"cache_bytes":len(cache)*cache.itemsize,
            "cache_build_seconds":build,"cache_build_traced_peak_bytes":peak,
            "cached_query_seconds":cached_time,"lazy_query_seconds":lazy_time,
            "exact_float_agreement":True,
            "scope":"same sampled address set; shared address list excluded from cache bytes; timings not end-to-end memory comparison"}

class Audit(unittest.TestCase):
    def test_agreement(self):
        self.assertTrue(compare(3,100)["exact_float_agreement"])

if __name__=="__main__":
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Audit))
    if not result.wasSuccessful(): raise SystemExit(1)
    print(json.dumps(compare(),indent=2))
