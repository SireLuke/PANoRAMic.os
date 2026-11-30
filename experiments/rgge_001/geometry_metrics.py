"""Read-only geometry-to-metrics adapter; never mutates V8 or Hydra seeds."""
import math
import unittest
from coupled import coupled
from rgge import inverse, PHI

V8_ORDER=("h","R","u","d","tau","chi","s","f")

def geometry_metrics(path,ratio=PHI**-2,gain=1.,chirality=1):
    p=coupled(path,ratio,gain,chirality)
    q=coupled(inverse(path),ratio,gain,chirality)
    return {"schema":"pan.rgge.geometry_metrics.v1","address":list(path),
            "depth":len(path),"chirality":chirality,"radius":math.hypot(*p),
            "inversion_residual":math.hypot(*(a+b for a,b in zip(p,q))),
            "v8_order":V8_ORDER,"semantic_mapping":"unassigned",
            "hydra_pair_candidate":"ChiralDNA/ChiralVoid",
            "physical_interpretation":"none"}

class Audit(unittest.TestCase):
    def test_metrics(self):
        p=(1,2,3)
        a=geometry_metrics(p)
        b=geometry_metrics(inverse(p))
        self.assertEqual(a["address"],list(p))
        self.assertAlmostEqual(a["radius"],b["radius"],places=12)
        self.assertLess(a["inversion_residual"],1e-12)
        self.assertEqual(a["semantic_mapping"],"unassigned")
        self.assertEqual(len(a["v8_order"]),8)

if __name__=="__main__": unittest.main()
