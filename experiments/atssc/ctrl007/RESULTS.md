# ATSSC-007 — Weyl subgroup closure

For a finite reduced crystallographic root system Phi and H <= W(Phi), an H-invariant antipodal transversal exists iff |H| is odd. Proof: the established general orbit criterion excludes any h sending a root to its negative. Odd-order elements cannot reverse a root. If |H| is even, Cauchy's theorem gives a nonidentity involution w. Carter (1972), Lemma 5, expresses w as a product of reflections in mutually orthogonal roots. Each such root is negated by w, so the criterion excludes H. This uses imported theory, not a new classification or a constructive enumeration of all involutions.

Reference: R. W. Carter, Conjugacy classes in the Weyl group, Compositio Mathematica 25 (1972), 1–59, Lemma 5. https://www.numdam.org/item/CM_1972__25_1_1_0/

For E8 the Dynkin diagram has trivial automorphism group, so Aut(Phi)=W(Phi). A3 full automorphism group is not W(A3), explaining why Nebe's counterexample does not contradict the restricted statement. Likewise D4 outer automorphisms are outside W(D4).

Local exact Python run: 240 doubled integer roots, 120 antipodal pairs; 128 even diagonal sign actions, 256 products of a fixed frame of eight mutually orthogonal root reflections. Families overlap; not an exhaustive census of E8 conjugacy classes. All nonidentity sampled involutions reverse a root. Frame census tuples (number of reflections, reversed pairs, coefficient rank, consistent): multiplicities:
(0,0,0,true):1; (1,1,28,false):8; (2,2,44,false):28; (3,3,52,false):56; (4,4,56,false):56; (4,12,48,false):14; (5,13,52,false):56; (6,30,44,false):28; (7,63,28,false):8; (8,120,0,false):1.
Diagonal census: (0,0,0,true):1; (2,2,44,false):28; (4,12,48,false):70; (6,30,44,false):28; (8,120,0,false):1.

Reproduce: python experiments/atssc/ctrl007/verify.py. Local prototype executed PASS; repository CI and independent audit pending. Novelty not claimed. PR271 and PR272 remain independent review gates. Registry inclusion and external correspondence require maintainer review.
