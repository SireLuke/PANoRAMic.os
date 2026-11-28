# PROP-VOA-001 — formal run report (Cosmo, spec rev. 3)

**Run:** 2026-11-24, Cosmo's host, at Lucas's direction. Runner:
`hidden_files/prop_voa_run/prop_voa_001_run.py`; full output:
`hidden_files/prop_voa_run/results.json`. Unfiled — filing is a
separate decision.

## Verdict: ALL CLAIMS PASS

| Claim | Result |
|---|---|
| C1a aggregate exactness | PASS — all sector splits, floors 0–5, match PR #197 exactly |
| C1b classwise exactness | PASS — every projected class verified against an independent brute-force enumeration of explicit oscillator states by type |
| C2 closure (edge-audited, amendment 7) | PASS — 50 transition edges audited, 0 violations, 0 orphans, exactly 6 seed records (floor-0 base, 4× D2, 1× D3) |
| C3 compression | PASS — canonical class table 4,138 bytes; ≈ 4.89×10^6 states per byte at floor 5 (threshold 3×10^5) |
| Budgets | PASS — 44 records (cap 512), depth 5, one grade per step |
| Controls | PASS — corrupted census (S_2 + 2) fails C1a; permuted multiplicities leave C1a unchanged and fail C1b, as designed |
| Halt check (amendment 6) | flag absent — clear to propagate |

Record counts reproduce Veldora's canonical convention independently:
44 records — 34 projected, 10 bridge — per-floor 1, 1, 4, 7, 12, 19.
Runtime 12.6 s, exact integer arithmetic, standard library only.

## Attempt 1 failed — recorded, not hidden

The first execution failed C1b and C2. Cause: a canonicalization bug
in Cosmo's runner — partition types were stored nonincreasing in the
class table but generated ascending in the edge and brute-force
paths, so mixed types (e.g. (2,1), (3,1)) never matched. Aggregates
(C1a) passed throughout, confirming the counts themselves; the
classwise and edge checks caught the labeling bug precisely because
they are not aggregate checks. Attempt 1 output preserved at
`results_attempt1_failed.json`. The fix canonicalized all type
tuples nonincreasing; attempt 2 is the result above.

## Scope

Per the spec's fences: this establishes the representation's
exactness, edge-audited closure, and measured compression for floors
0–5. No states, Griess product, characters, or group action are
constructed or claimed.
