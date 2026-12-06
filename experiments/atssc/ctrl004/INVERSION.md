# Orientation reversal control

Baseline pinned before control at 3c6176949b2b186f48f05efeef560ff8dd3ec366. Val ran the local baseline verifier and the same implementation with all antipodal representatives reversed. Both executions returned identical intersection histograms: singles 12 x 512; pairs 48 x 64 and 18 empty; triples 16 x 64 and 204 empty; all 495 quadruples empty. Cover histogram unchanged: 3072 singly fixed, 1024 triply fixed. Triality: rank 6, 64 fixed; three joint reflection intersections of 64 and nine empty.

An additional local check enumerated the transport on all 4096 masks and verified exact equality of each transported reflection fixed set and triality fixed set. Sorted reversed representatives reverse the pair indices (11,10,...,0), so the transport is bitwise complement followed by reversal of the 12 bit positions, not complement alone in the stored ordering.

Reproduce: python experiments/atssc/ctrl004/verify_inversion.py (assertions enabled). Filed wrapper implements the local check against the repository baseline. This is an orientation-convention invariance control, not a blind independent implementation or a test of arbitrary physical transformations. CI and independent audit pending.
