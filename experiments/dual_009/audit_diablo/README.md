# DUAL-009 audit scripts (Diablo, audit seat)

Filed per `../CERTIFICATION.md`, "Closing requirement". These are the scripts behind the audit review on
PR #235 and the note on PR #232. They are an **audit record, not a certification**; certification is the
human signatory's act. STRATA record: `experiments/strata/runs/STRATA-DUAL-009-AUDIT-001.json`.
Lean facts about the certified table: `lean/GossetOrthoplex/Dual009Census.lean` (not compiled; see its header).

Requirements: Python 3 with numpy; Node (only to regenerate Val's label stream). Run from this directory
as `python3 script.py` (not `python3 -I`, which hides the local modules).

## Plain-language summary

Every one of the 262,144 allowed sign choices was classified by computer four different ways
(two filed implementations, two from the audit) and they all agree on the same seven classes. Flipping every
sign at once never changes a class. Reversing the 7-cycle swaps the two mirror-image cubic pieces, so their
counts match. The one soft spot: the claim "both cubics survive the quotient" holds only for the narrow
definition of F; with the broader definition it never happens.

## Scripts

| Script | What it does | Expected result |
|---|---|---|
| `struct_check.py` | Rebuilds E8 roots and the filed orbit pairs; checks `h g h^-1 = g^-1` on all 240 roots; recomputes the pair map of `h` from the roots; checks fixed masks of A, H, AH over all 2^18 masks; checks root-level transport on 3,004 random masks | all-ones pair is **pair 8**; perm 13<->15, flips on pairs 1,3,5; fixed masks 0/0/0; 65,536 orbits; 0 transport mismatches |
| `eval_audit.py coord\|cartan N\|full [LABELS]` | Independent evaluator: kernel components by stacked ranks `120 - rank[B; p(g)]`, F components by ranks of `p(g)F`. `cartan` builds E8 from the Bourbaki Cartan matrix with the Coxeter element `s1 s3 s4 s5 s6 s7` (order 7 asserted) and a different enumeration | `full`: 262,144 masks, about 9 min each, seven classes with the certified counts; `coord full LABELS`: 0 per-mask mismatches |
| `hidden_symmetry.py LABELS` | Tests that the label depends on the mask only through `T(m)` (see `cells.py`) | rank 6, 64 cells of 4,096 masks, label constant on all cells; cell counts 12/4/24/12/8/2/2 |
| `falt_cells.py` | F_ind vs F_int over the population via the 64 cells | 114,688 masks unchanged, 147,456 change; under F_int no mask keeps both cubics |
| `falt.py N` | Same comparison on 256 + N random masks (sample) | about 58% change |
| `cells.py` | Shared helpers | |

## Regenerating the label stream

`census-independent.cjs` computes mask-ordered labels internally (`labelStream`). To dump them, copy the script
(do not edit the filed one) and add `fs.writeFileSync(output + '/labels.txt', labelStream);` after the
`labelStream` assignment, then `node copy.cjs OUTDIR ../dual_008/PILOT.json`. Expected SHA-256 of the label
stream: `3c200de4e1995f2fe26e84d800185d926ca294b3fddf7895b1b85f27be48fd67`; of the histogram TSV:
`3d9b9d6ea8ab2b900426f675b713daf0a3376acfe1d3acd4ad303be615b0550b` (both reproduced on an independent
machine, Linux / Node 22).

## Fences

- F_int numbers come from one implementation and are sampled-verified per cell, not an exhaustive F_int census.
- The 64-cell factorization is empirical; DUAL-010 verifies it separately.
- The cut-sign convention (+1 instead of -1) was checked on a 4,000-mask sample only.
- Literature novelty is UNDETERMINED; the Carter 1972 lead is unread.
