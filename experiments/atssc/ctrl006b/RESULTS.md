# ATSSC-006B — geometric lifts
Val bench. Preliminary computational certificate, independent audit and maintainer certification pending.

The exhaustive simple-root Gram-preserving image enumeration yields 1152 distinct D4 automorphisms. The induced action on the 16 CTRL004 triple blocks has 576 permutations, each with two lifts, kernel exactly ±I. All 16 XOR translations lift. After removing offsets, every action is binary linear, with 36 linear permutations equal as a set to the tensor-product action of GL(2,2) x GL(2,2). Thus the block image is F2^4 semidirect (S3 x S3), order 576. Six family permutations each occur 96 times. This identifies the finite block action, not a splitting of the central extension Aut(D4) itself.

Reproduce with python experiments/atssc/ctrl006b/verify.py. Depends only on merged CTRL004 verifier, inspected blob 38ef4587f4b3960acb1ef3c5023b2751ba288963; does not import CTRL005 or require PR274. Local original verifier rerun passed against local CTRL004; filed version adds explicit assertions for the printed fiber and family histograms and needs repository execution. No literature novelty claim. No changes to Diablo's audit branches.

Local receipt:
Aut 1152; line image 576; block image 576; kernel 2; fiber histogram {2:576}.
Translations lifted 16; linear image 36; affine offsets 16.
Family quotient: six permutations, each 96.
PASS.
