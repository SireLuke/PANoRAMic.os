"""Exact zero-displacement audit for fixed and root-permuting frames.

lambda=phi^-2 satisfies lambda^2=3*lambda-1.
A+B*lambda=0 for integer vectors iff A=B=0.
"""
import json
import unittest
import numpy as np
from collision_audit import ROOTS

def certify():
    r=np.asarray(ROOTS,dtype=np.int64)
    d=np.unique((r[:,None,:]-r[None,:,:]).reshape(-1,8),axis=0)
    keys={tuple(x) for x in d}
    # d0 + lambda*d1 + lambda^2*d2 =
    # (d0-d2) + lambda*(d1+3*d2).
    # Every nontrivial collision requires d0=d2 and d1=-3*d2.
    hits=[x.tolist() for x in d if np.any(x) and tuple(-3*x) in keys]
    return {"difference_count":len(d),"nonzero_collision_differences":hits,
            "collision_free":not hits,"depth":3,
            "scope":"exact fixed frame and independent root-set permutations; golden ratio only"}

class Audit(unittest.TestCase):
    def test_certificate(self):
        self.assertTrue(certify()["collision_free"])
    def test_integer_range(self):
        r=np.asarray(ROOTS,dtype=np.int64)
        self.assertEqual(len(r),240)
        self.assertLessEqual(int(np.max(np.abs(r))),2)

if __name__=="__main__":
    result=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(Audit))
    if not result.wasSuccessful(): raise SystemExit(1)
    print(json.dumps(certify(),indent=2))
