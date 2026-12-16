# GEO-LIGHT-002 — Dual Leech coupling

Status: local computational pass; independent audit pending. Concept/direction: maintainer; construction: Val (ChatGPT). No physical model, novelty, or certification claim.

Reproduce with Python 3 and NumPy:

```
python verify.py > replay.json
diff -u results.json replay.json
sha256sum verify.py results.json
```

Two local runs produced identical JSON bytes. The generator uses the scaled integer Leech construction from the earlier Fold work (norm squared 32; physical lattice coordinates are divided by sqrt(8)). 36 deterministic references, 12 per family, match all seven row valencies. The global census is inferred from the classical Leech shell 11-design theorem, the known inner product alphabet, and antipodal symmetry, not from direct enumeration of all 38,635,833,600 ordered pairs. Second and fourth moments uniquely solve the unknown valencies. Source: Cohn and Kumar, https://doi.org/10.4007/annals.2009.170.3/p01 . The seven-row association eigenmatrix is reused from PANoRAMic.os experiments/leech24_eqbit_001/local_shell_audit.py (blob cbb31c5a4941a8217b6c78b7f7431f8666f86180); it is not independently re-derived here.

The model restricts both vectors to norm squared 4. At beta=1, the Gibbs kernel is K(x,y)=exp(2 rho x.y), with common factor exp(-8) canceled by normalization. The partition ratio relative to rho=0 is sum_k v_k exp(2 rho k)/196560. At rho=.83 this is 2.4318777799695854, mean cosine .25939905691894594; sphere control .2593415595877003, partition ratio Leech/sphere 1.000034065060707. The normalized kernel has eigenvalues listed in results.json. Rank one at rho=0, all seven spectral eigenvalues positive at the seven sampled positive couplings. Real even and odd sectors each have dimension 98280, distinct from the GF(2) kernel. Exact positive definiteness for every rho>0 also follows from the exponential kernel's power series and polynomial interpolation on distinct finite points. This is activation of existing eigenspaces, not creation of new representations.

The exact unit-dot moments through degree 11 equal the sphere control; degree 12 differs by 345/101384192. This is a consequence of classical design theory, not a new design theorem. In the normalized exponential generating function the first differing Taylor coefficient is therefore (345/101384192)/12! when its argument is the coefficient of unit-dot (8 rho at beta=1). Sphere control evaluated by a convergent series, float64, 100 terms including j=0. Full continuous Gaussian volume ratio at rho=.83 is 1216745.830505244, not comparable as an equal-domain shell partition ratio. Finite shell stays bounded as rho approaches 1; the full Gaussian has a soft mode and diverges.

Next gate: full coupled theta sum on Lambda x Lambda, with radial shells and convergence bounds; compare degree-two Siegel theta coefficients, https://www.jstage.jst.go.jp/article/kyushujm/68/1/68_053/_article/-char/en . In the full continuous quadratic model the orthogonal sum/difference coordinates have coefficients 1-rho and 1+rho. Discrete coordinates cannot be treated as independent Leech copies: under x+y and x-y the two lattice vectors are congruent mod 2 Lambda. This is a candidate Fold linkage, not tested here. No physics or energy-law derivation. No repository mutations.
