"""PAN JANUS 011 | A three-reading repair, private pilot
Lucas Thouvenell proposed eight triplets. Val tested the following model.
Run python Janus-011-triplets.py with SymPy 1.14.0 and NumPy 2.3.5.

A fixed scalar angular signal is a polynomial of degree <=4 on the unit
sphere. One ideal reading samples a direction at its center. A camera's
full image, cone integral, optical path and interior tomography are outside
this model. All earlier readings must be retained.

Scale the unit sphere to radius sqrt(a^2+2), a=1+sqrt(2). This invertible
scale preserves the function space. Replace z^2 by a^2+2-x^2-y^2. The 25
remaining monomials are independent: if A(x,y)+z B(x,y) vanishes, compare
both signs of z above the open disk. Then A and B vanish on an open set.

Three invisible signals on the scaled sphere are (u^2-1)(u^2-a^2) for
u=x,y,z. At every original sensor all three vanish. They are independent
by evaluating at the three coordinate poles (diagonal entries 2(a^2+1)
and off-diagonal entries a^2). The exact rank below shows these exhaust
the ambiguity. A scalar reading can raise rank by at most one. Hence three
extra readings are necessary, and in this example sufficient.

The tilted rotation uses tan(angle/2)=sqrt(14)/220. Its matrix has rational
entries. The z control uses 1/59 instead for a nearby, also exact angle.
Rotating around z preserves the invisible z pattern at EVERY angle.
A full-rank design may amplify noise. The last check illustrates conditioning
in a stated basis, not experimental performance or a universal noise bound.
"""
from itertools import product
from math import atan, degrees, sqrt
from sympy import Matrix, eye, sqrt as root, QQ
from sympy.polys.matrices import DomainMatrix
import numpy as np

a = 1+root(2)
points = [Matrix([s[j]*(a if j == i else 1) for j in range(3)])
          for s in product([-1,1], repeat=3) for i in range(3)]
K = QQ.algebraic_field(root(2))

def rotation(x,y,z,d):
    W = Matrix([[0,-z,y],[z,0,-x],[-y,x,0]]) / d
    R = (eye(3)+W)*(eye(3)-W).inv()
    assert R.T*R == eye(3) and R.det() == 1
    return R

def design(vectors):
    return Matrix([[x**i*y**j*z**k for k in (0,1)
                    for i in range(5-k) for j in range(5-k-i)]
                   for x,y,z in vectors])

def rank(M):
    return DomainMatrix.from_Matrix(M.expand(), extension=True).convert_to(K).rank()

if __name__ == '__main__':
    base = design(points)
    assert base.shape == (24,25) and rank(base)==22
    print('Initial rank 22/25')
    R = rotation(1,2,3,220)
    print('Tilt in degrees', degrees(2*atan(sqrt(14)/220)))
    Z = rotation(0,0,1,59)
    assert rank(base.col_join(design([Z*v for v in points]))) == 24
    print('All 24 remeasured after z turn: rank 24/25')
    for i in range(8):
        extra = [R*v for v in points[3*i:3*i+3]]
        # Evaluate the original null basis on just the three new directions.
        response = Matrix([[(u**2-1)*(u**2-a**2) for u in v] for v in extra])
        assert rank(response)==3
        # Cross-check using the whole matrix in unit-sphere coordinates.
        radius = sqrt(float(a*a+2))
        scaled = [np.array(v,dtype=float).flatten()/radius for v in points+extra]
        H = np.array(design(scaled),dtype=float)
        sv = np.linalg.svd(H,compute_uv=False)
        assert sv[-1]>1e-6
        print('Triplet',i+1,'rank 25/25, condition number %.1f'%(sv[0]/sv[-1]))
