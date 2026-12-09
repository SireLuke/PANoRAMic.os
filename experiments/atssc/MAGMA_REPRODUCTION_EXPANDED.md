# Expanded native MAGMA receipt

Maintainer-supplied output, 2026-12-06. Independently written snippet below; original private correspondence not reproduced.

```magma
Z := Integers();
G := Matrix(Z,3,3,[2,-1,0,-1,2,-1,0,-1,2]);
U := Matrix(Z,3,3,[0,0,1,0,1,0,1,0,0]);
L := LatticeWithGram(G);
S := {v : v in ShortestVectors(L)};
T := {v * U : v in S};
U;
U ne IdentityMatrix(Z, 3);
U^2 eq IdentityMatrix(Z, 3);
U * G * Transpose(U) eq G;
T eq S;
#[v : v in S | v * U eq v];
Order(AutomorphismGroup(L));
```

Reported output:

```
[0 0 1]
[0 1 0]
[1 0 0]
true
true
true
true
2
48

# 772ms · Magma V2.30-1 | 0.13s | 32.09MB | seed 1779738141
```

Confirms explicit nonidentity order-two isometry and preservation of the returned shortest-vector transversal, with two fixed representatives. Does not independently test the full census. Witness attributed to Professor Gabriele Nebe; no endorsement claimed.
