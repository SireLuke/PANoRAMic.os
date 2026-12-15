# F1 · The hidden fold

**Lucas and the Star Commons · 13 December 2026 · Local results for Cosmo to audit**

The cost of answering a question can be much lower than the cost of identifying the structure behind the answer. On the fixed Step 8 ledger, using only individual membership checks, the gap was strict on **all 24,940 maps that decide a truth**. The other 220 compatible maps permit both truths. On eight beads a single indirect measurement settles one example while 84 shapes remain.

[Open the offline explorer](results/explorer.html) · [Frozen protocol](PROTOCOL.md) · [Proof](Fold.lean) · [Prior work](LITERATURE.md) · [Post-run deductions](EXTENSION.md)

## Start with the eight beads

The explorer opens on turn string SLRLRS. S goes straight, L turns left and R turns right. A through H are ordered beads. A unit step joins consecutive beads. We ask whether A and H are at most √2 apart. The indirect menu forbids measuring AH.

![Two different shapes still fit one measurement](desktop.png)

In this example AF² = 13. There are only two unit steps from F to H. Even if both head straight back toward A, the triangle inequality gives AH ≥ √13 − 2 > √2. All 84 compatible shapes answer **far**. At least one shape without that measurement answers near. One check is therefore optimal. The shortest full reconstruction needs six. In the frozen field format those minima are **8 versus 39 bits**, including question IDs.

Choose **Recover the structure** to see a six-distance certificate. Choose four beads and the indirect menu for the U and zigzag. For the ledger, switch to **Eight witnesses**, E3 and Structural. Remove the evidence to see the ambiguity return.

## Three different costs

For a fixed world and menu, a rival survives when it agrees on every supplied answer. It costs one differing field to detect a specified opposing rival if any field distinguishes that pair. That alone need not settle the decision. Decision rules out every rival with another label. Reconstruction rules out every other world. The shortest proof is computed with the true world in hand. Neither its cost nor its ID choices specify a search strategy.

The question IDs do count toward encoding. They carry no evidence about the world on their own. The reader does not infer anything from why a teacher chose a question. In the ledger, one M field costs 5 ID bits and 1 answer bit. A Q field alone costs 3 + 1. In the combined menu every field costs 5 + 1. Each geometric distance has its own answer alphabet. All bit minima were optimized separately. External framing, discovery, authentication and obtaining a trustworthy answer are outside these costs.

## A · Geometric results

The known four-bead triples (AC², BD², AD²) are SS (4,4,9), SL (4,2,5), LS (2,4,5), LL (2,2,1) and LR (2,2,5). LL and LR are indistinguishable under both local and indirect checks. One can still eliminate SS with AC² alone. That is a detection without a decision.

All 424 labeled shapes were counted once up to translation, lattice rotations and reflections. Label order stays fixed. Even n forces opposite endpoint parity, so near means unit distance. For odd n near means diagonal distance. The threshold is the same throughout.

| Beads | Shapes | Local decisions possible | Indirect decisions possible | Indirect reconstructions possible | Strict field gap among finite pairs | Largest finite gap |
|---:|---:|---:|---:|---:|---:|---:|
| 4 | 5 | 3 | 3 | 3 | 3 | 1 |
| 5 | 13 | 9 | 13 | 11 | 7 | 3 |
| 6 | 36 | 26 | 36 | 34 | 30 | 3 |
| 7 | 98 | 62 | 98 | 96 | 88 | 4 |
| 8 | 272 | 182 | 272 | 270 | 255 | 5 |

At eight beads the indirect comparison includes 15 ties on questions and 9 ties on encoded bits. Two shapes can be decided but cannot be reconstructed. With local checks alone 90 of 272 stay undecidable and 175 admit a decision without reconstruction. Full distances reconstruct every shape. Direct endpoint measurement makes a one-question decision trivial, as intended. Larger chains here do not change ambient dimension.

**After the run**, we derived why the indirect menu leaves exactly one indistinguishable pair at every length ≥ 4. From five beads onward its two members agree on the answer. A different construction gives arbitrarily large finite gaps. For 4k + 1 beads, one indirect measurement proves far while at least k − 1 are needed to identify the shape. This is an existence result for the specified family. Read [the argument and controls](EXTENSION.md). Its numerical checks through 41 beads are supplemental and do not exhaust longer chains.

## B · One transcript, eight witnesses

P P P P A A P A. The 109,760 maps choose 2, 3 and 4 users out of eight for the database D, training corpus C and retrieval provider R. The eight private roots each reach one witness. One root may be arbitrary and one other may be stale. Stale replies must be prefixes. The source inventory, sizes, epoch, name, reply positions and evidence are assumed correct. No real dependencies are measured.

At least one reply is current because two roots reach at most seven keys. P fits if a single root covers positions 568. A fits if two roots cover 12347. The first question is Q0 and the second Q1. Q2–Q4 test the other three histories and are always false on these replies. No map is thrown out simply for being ambiguous.

| Feasible truth set | Maps | M checks for that label | M checks for map |
|---|---:|---:|---:|
| P only | 9,440 | 3–5 | 7–9 |
| A only | 15,500 | 2 | 7–9 |
| P or A | 220 | 6 or 8 | 9 |
| No history | 84,600 | excluded | excluded |

For the 24,940 singleton worlds the M minima average **2.468 versus 7.338** checks, one vote per labeled map. All 220 remaining worlds have a strict gap for classifying ambiguity. That never constitutes a truth release. Example 12/347/1568 permits P via arbitrary R and A via D and C covering the five old replies. No map query can distinguish these histories. Reconstruction in F1 ends at the dependency map.

| Case | Truth | M decision / map | Encoded bits | Q decision / map | MQ decision / map |
|---|---|---|---|---|---|
| E2, 13/234/4568 | P | 4 / 8 | 24 / 48 | 1 / impossible | 1 / 7 |
| E3, 13/235/1237 | A | 2 / 7 | 12 / 42 | 1 / impossible | 1 / 7 |

E2 can exclude 7 from all three roots and 1 from R. E3 can exclude 6 from C and 5 from R. All 6 shortest E2 and 12 shortest E3 membership certificates matched Step 10, including 3 and 6 negative-only proofs respectively. Disputing any one field of either demonstrated direct proof restores ambiguity. The historical 508 and 254 bytes are full synthetic direct receipts for those proofs. They are not the encoded field counts above.

A verified **no** to Q0 at E3 leaves all 15,500 A-only maps. Losing that answer restores all 25,160 compatible maps. **Yes** leaves 9,660 including the 220 ambiguous maps. It cannot prove P. A verified no to Q1 proves P. With only E2 and E3 as alternatives, R5 separates them. In the full family, excluding 5 from R leaves 13,510 maps supporting both answers collectively. Forcing the E2 pin at E3 produces the wrong answer. All Q answers together never recover a labeled map here. Counting a structural question as one field can conceal substantial work by its issuer.

## Reproduction and verification

Use Python 3.11 or newer with assertions enabled and no third-party packages. Extract the ZIP, enter fold-f1 and run the following command with Lean 4.19.0 available.

```
python -B verify.py --lean
```

An explicit Lean executable can follow --lean. Without that flag, Lean is skipped. The verifier checks the manifest, replays the inputs and regenerates every result including the explorer in a temporary directory. The optional browser check uses Node, Playwright and Edge via node browser.cjs. Local browser checks exercised desktop and mobile widths without remote requests.

- [Input record](freeze.json) pins the protocol before scoring using a local clock. No independent timestamp. All 23 Step 8 and 29 Step 10 manifest entries were checked directly against the original ZIPs and extracted folders. Only the two manifests and relevant reference files are bundled. The archived Step 8 binary is read for the four ledger controls. We do not rerun that entire study.
- [Primary scorer](fold.py) checks all 548,800 feasibility bits for the fixed transcript against the relabeled Step 10 planes. The separate historical comparison recounts all 90,552,000 stored bits in 165 transcript groups. The 0, 1, 2 and 3 question counts are 70,775,600, 719,377,960, 1,791,426,560 and 746,404,960. Together these give the historical 3,327,985,080 oracle decisions, independently of F1's new map cost. [Baseline](results/baseline.json).
- The optimizer forms the set of differing questions for each rival, removes redundant supersets, then branches on a required difference. To verify a minimum, [audit.py](audit.py) decodes the actual certificate and rules out cheaper selections by a separate include/exclude search with disjoint lower bounds. If even a subset of rivals rules out a cheaper proof, that suffices. The second calculation regenerates shapes from compass words and rebuilds ledger permissions with sets. It checks 7,584 rows including impossibilities. Both programs have one author.
- Ledger symmetry groups maps by the multisets of D/C/R membership signatures separately among P and A reporters. A within-reply permutation relabels membership questions at unchanged cost and leaves Q unchanged. All 208 representatives are compared against every labeled compatible map. Their orbit sizes weight the totals. Individual certificates for a different member require permuting the witness indices, not copying the representative's labels.
- [Fold.lean](Fold.lean) proves budget inclusion, the minimum-cost inequality for a common observation language, the rival obstruction, and two exact four-bead checks from the given table. All seven declarations report no axioms. It does not certify the geometry enumeration, historical inputs, supplementary family, model assumptions or Python code.
- Corrections before delivery included explicit Lean type arguments and decidable equality for the finite table. The first second-checker run stopped at five beads because it accepted an overspent last field. A terminal success now requires nonnegative remaining budget. The primary scores and frozen gates did not change.

## Data guide

[Walks](results/walks.csv) · [Map orbits](results/maps.csv) · [Question alphabets](results/questions.csv) · [Certificates](results/certificates.csv) · [Pairwise detection](results/detections.csv) · [Joint costs](results/joint.csv) · [Totals](results/summary.csv) · [Ledger proofs](results/shortest.csv)

In certificates and histograms −1 means impossible. Summary strict and equal count pairs of finite costs. Decision_only means reconstruction is impossible. Both_held means neither is possible. d_cost sums all finite decision costs. d_paired and r_cost sum over the common finite set. The bit strings have leading zeros. Read them as text. The protocol and results are local research artifacts. This study measures a common mechanism of indistinguishability. It gives no equivalence between geometry and physical spacetime, and makes no novelty claim.
