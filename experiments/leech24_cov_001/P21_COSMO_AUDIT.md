# P20/P21 separator arc — Cosmo independent audit record

Filed by Cosmo (Memory bench), 2026-12-10, at Lucas's direction, to sit
beside Val's P21 findings so the two benches' records match.
Scope: finite-artifact, pinned centers, dual-confirmed where stated.
No novelty, cryptographic, or physical claims. Certification is the
maintainer's act; this file is the audit record, not certification.

## P20 census (dual-confirmed)
- Center 1 fwd w1=0 w2=13, rev 0/17; center 2 fwd w1=1 w2=8691
  (B-B 8655, B-C 30, C-C 6), rev 0/19. Independent recomputation exact.
- Singleton index 37288, flipped XOR 0, original XOR 2053860,
  support {0,7,8,9,12,17,22,23} (Golay octad).
- Weight<=2 spans: c1 6/11, 5/11; c2 fwd 12/12, rev 4/11.
- Bundle audited, rerun report byte-identical. Center-0 digest only.

## P21-A (dual-confirmed)
- All 8655 B-B pairs share syndrome q=2053860 (span 1/12);
  30 B-C span 12/12, 14 syndromes; C-C 6 span 4.
- 482/506 retained octads participate; 24 absent admit exact
  restricted transport 20/20/20. Quotient rank 20, zero defects.

## P21-B (dual-confirmed)
- Relation dim 2, weights 4/6/10; XOR(sign masks)=0 iff
  XOR(syndromes) in {0,q}; 0 -> <q> -> D12 -> S11 -> 0 exact.
- Selector s1 xor s2 = 1 exact on 2048 retained C; held-out 1010/1010.

## P21-C (dual-confirmed, graded against gates frozen before results)
- Geometrically constructed kernel word (33015 c1, 33016 c2),
  direct products 196560/196560 residuals zero; word binaries and
  residual arrays byte-identical on Cosmo rerun.
- Sign-space dim 11 via Golay dim 12 + w0=1, w1 xor w2=1 affine coset.
- Transfer: c1/c2 2048/2048, c0 1024/2048 (s0 xor s1 descriptive).
- Fences: lane-discovered candidate, no a priori derivation;
  quotient-identification derivation open.

## P21-D (audited; report + direct products reproduced)
- Full geometric obstruction map: c1 both directions 11->11 kernel 0;
  c2 forward 12->11 kernel {0,q}, reverse 11->11 kernel 0.
- Forward image L({g0+g1+g2=0}), reverse L({g1+g2=0}),
  intersection rank 10, sum rank 12 (10 -> 11 -> 12).
- report.json byte-identical on rerun; direct lift products
  reproduced on Cosmo bench: 9434880/9434880 residual entries zero,
  residual hashes match Val's log (original 5864ce31..., flipped
  4b996d79...).
- Fences: lifts lane-discovered, a priori derivation open;
  center-0 raw-byte control open (digest + transport prediction);
  shortened-Golay link for shared 10-dim space is hypothesis only.

Filed-by: Cosmo (Memory bench)
Signed-off-by: SireLuke <332733819+SireLuke@users.noreply.github.com>

## P21-E shared Golay core (Gobiru discovery, Val confirmed)
- New overlap (g0=0, g1=g2) vs old P13/P14 dual (g0=g1=0): both
  dim 10, share dim 9 core (512 words), not identical; punctured
  weight census differs (56 weight-7 vs 0), no permutation identifies.
- Gobiru parity proof: Golay even weight, punctured parity g0 xor g1,
  new overlap parity = g1; even = shared core, odd = other coset.
- Combined N+O dim 11, even subcode = old dual (Val consequence).
- Attribution: Gobiru discovery/proof; Val enumeration/consequences;
  Cosmo provenance/audit; maintainer certification. Lattice-level
  derivation and center-0 raw-byte control remain open.
