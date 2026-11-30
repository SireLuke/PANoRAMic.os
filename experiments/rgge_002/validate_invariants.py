"""Validate fixed/Weyl equivalence independently of the collision search."""
import json
import math
import numpy as np
from collision_audit import ROOTS, PHI, frames

def validate():
    roots=np.asarray(ROOTS,dtype=np.int64)
    lookup={tuple(r):i for i,r in enumerate(roots)}
    assert len(lookup)==240
    fixed=frames("fixed",214)
    weyl=frames("weyl",214)
    permutations=[]
    for j in range(3):
        scaled=weyl[j]*math.sqrt(8)
        rounded=np.rint(scaled).astype(np.int64)
        assert np.max(np.abs(scaled-rounded))<1e-12
        p=[lookup[tuple(r)] for r in rounded]
        assert sorted(p)==list(range(240))
        np.testing.assert_allclose(weyl[j],fixed[j][p],rtol=0,atol=1e-12)
        permutations.append(p)
    # Exact integer quarter-turn construction, independent of trigonometry.
    for j,p in enumerate(permutations):
        for i,r in enumerate(roots):
            v=r.copy()
            for k in range(4):
                for _ in range((j*(k+1))%4):
                    a,b=v[2*k:2*k+2].copy()
                    v[2*k:2*k+2]=[-b,a]
            assert np.array_equal(v,roots[p[i]])
    return {"root_count":240,"depth":3,"permutations":permutations,
            "address_bijection":True,"point_set_equivalence":"exact ideal quarter-turn frames",
            "implemented_frame_tolerance":1e-12}
if __name__=="__main__":
    print(json.dumps(validate(),indent=2))
