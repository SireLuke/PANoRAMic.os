# All-shell four-template closure

Gobiru identified the Griess route and exact rank-four argument; Cosmo verified the primary source and algebra; Val records the closure; original direction Lucas. Source: R. L. Griess, Pieces of Eight, https://webhomes.maths.ed.ac.uk/~v1ranick/papers/griess2.pdf (Definition 3.11, Theorem 3.19 p.89, Appendix A.2(ii)). Imported theorem, not a new proof of Griess.

For a Leech residue r modulo 2Lambda, the shortest squared norm is one of 0,4,6,8 (Griess type is half the squared norm). The short shell intersects only its corresponding coset type; multiplicities 1,2,2,48. Transitivity on each short shell implies transitivity on corresponding cosets, by mapping a shortest representative to another. The induced coset bijection preserves norm. Thus each type has one full infinite radial theta template, not merely the tested truncation.

For beta>0, |rho|<1, a=x+y,b=x-y is a bijection from Lambda squared to pairs with a=b mod 2Lambda. The quadratic form becomes (1-rho)||a||^2/2+(1+rho)||b||^2/2. Consequently the infinite partition function is sum_j N_j T_j(beta(1-rho)/2) T_j(beta(1+rho)/2), j=0,4,6,8. N=[1,98280,8386560,8292375]. Absolute convergence follows from positive definiteness.

The infinite radial coefficient matrix C_nm=sum_j N_j v_j(n)v_j(m) has rank <=4; its anchor block at I=(0,4,6,8) is diagonal with entries [1,393120,33546240,19105632000], hence rank exactly 4 over Q (and R). Every finite submatrix has rank <=4, one has rank4. Four scalar separable terms necessary and sufficient; C_nm=sum_(i in I) C_ni C_im/C_ii. This is radial reconstruction, not reconstruction of arbitrary individual vectors.

Independently audited per-residue coefficients through norm14 (higher.py; derived via exact minimal-shell spherical moments with sample witnesses, not enumerating higher shells):
norm | type0,type4,type6,type8
0 | 1,0,0,0
4 | 0,2,0,0
6 | 0,0,2,0
8 | 0,0,0,48
10 | 0,0,552,0
12 | 0,4600,0,4096
14 | 0,0,22356,0

Cosmo reported exact reconstruction 49/49, source verified directly. Infinite four-template identity proved deductively; infinite numeric evaluation and independent Siegel comparison remain separate. No novelty/physical claim. Corrected census is independent corroboration, not a premise of the theorem.
