# RGGE-E2A — Results Record

Author: Cosmo (Memory bench). Auditor: Veldora. Certifier: maintainer.
Executed locally by Cosmo, 2026-11-30, on the branch
`cosmo/rgge-e2a-dihedral-2026-11-30` against OS main `d30c6371`.
Raw stage outputs: `checks_output.json`, `verify_output.json`,
`exhaustive_output.json`, `census_output.json` in this directory.

## Group construction (stage word: `checks`)

All five of Veldora's executable checks pass:

| Check | Result |
|---|---|
| g^12 = I, no smaller positive order | pass (observed order 12) |
| r^2 = I | pass |
| r g r = g^-1 | pass |
| Exactly 24 distinct elements | pass |
| Every element permutes all 240 roots | pass |
| Generator sign parity even | pass |
| Adversarial single-quarter-turn generator rejected | pass |
| Adversarial witness | root (−1)^8 → image with seven −1 entries (not a root) |

Unit suite: 9/9 pass (`python -m unittest test_e2a`), including group
closure over all 24×24 products and a proof-test that a zero census
distance would force the trivial difference triple.

## Address-map verification (stage words: `verify`, `verify-exhaustive`)

- Depth-2 coupled map, exhaustive: 0 failures.
- Depth-3, 200,000 seeded samples (seed 20261130), coupled and
  independent maps: 0 failures.
- **Depth-3 coupled map, exhaustive (Veldora's additional acceptance
  condition): 13,824,000 / 13,824,000 addresses streamed, inverse
  recovered sequentially for every address, 0 failures, 0.69 s.**

## Census (stage word: `census`) — corrected run

Exact minimum separation over the 9,361-element difference set,
candidates by nearest-neighbour search, all comparisons in exact
integer arithmetic (squared distances as (U − V√5)/16):

- Level-0 case: minimum squared distance exactly **(2576 − 1152√5)/16**;
  decimal **0.05572809000077103**; achieved by exactly **240** difference
  triples, which are also the only candidates inside the search radius
  (0.17 in √8-scaled units), so the second-smallest distance exceeds
  0.0601. Witness: A = (6,6,0,0,0,0,0,0), B = (−16,−16,0,0,0,0,0,0),
  from d0 = (2,2,0,0,0,0,0,0), d1 = d2 = (−4,−4,0,0,0,0,0,0).
- Level-1 case: no candidate inside the radius; minimum > 0.0601.
- Level-2 case: λ² = 0.1458980337503154.
- **Global minimum 0.0557280900008 = the filed RGGE-002 fixed-frame
  baseline 0.055728090000841134** (agreement to 12 decimal places;
  residual ~7×10⁻¹⁴ is float-rendering noise in the two pipelines —
  the exact content is the surd). The theorem-grade prediction holds:
  the dihedral schedules' point set has the fixed frame's minimum
  separation. Runtime 489 s.

Precision (Veldora's amendment): the theorem requires equality of the
**mathematical** minimum, not bit-for-bit equality of its floating-
point representation; any numerical discrepancy must fall within a
justified error bound. Here the exact minimum is the surd above.
Rendering it in float64 has a justified bound of ≲ 2×10⁻¹³: the
subtraction 2576 − 1152√5 cancels about four significant digits, the
operand error is ≲ 2.9×10⁻¹³ absolute (float64 ulp at magnitude
~2576), which propagates to ≲ 1.6×10⁻¹³ on the rendered distance.
The filed baseline's float differs from the exact rendering by
7.0×10⁻¹⁴ — inside the bound.

## Retained failure: first census run

**Classification: implementation defect, not a geometric collision.**
(Veldora's audit classification, 2026-11-30; the run is retained in
this record and is not discarded.)

The first census execution (2026-11-30, 469 s) reported minimum
separation **0.0**. Cause: the case split by first differing level
omitted each case's defining non-vanishing condition (level 0 requires
d0 ≠ 0), so the search compared an address to itself via the all-zero
difference triple. RGGE-002's own exhaustive code carries the condition
correctly; E2-A's first version dropped it.

Census criterion (Veldora): the first-differing-level partition must
be both exhaustive and mutually exclusive over **distinct** address
pairs; self-comparisons must never enter the separation census. The
corrected run satisfies it: filters at candidate generation and at
exact evaluation enforce d0 ≠ 0 (level 0) and d1 ≠ 0 (level 1), plus a
regression test proving that within the difference set, d1 = −3·d2
forces d2 = 0 — so a zero distance cannot be hidden by the filter.

## Fences

No physical claim, no speedup claim, no security claim. E2-B is not
implemented (specification-only under the authorization). Address
reordering is not a separation improvement.
