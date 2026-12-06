# PAN theorem and mathematical claim registry

Version 0.1 — 2026-12-06. Initial source-anchored inventory, not a comprehensive theorem count or novelty declaration. Maintainer certification pending for this registry itself.

## Counting policy

Count each distinct mathematical statement once, with stable IDs. A proof, independent implementation, PR, corollary or restatement is not automatically a new theorem. Track formal verification, deductive proof, exhaustive computation, empirical observations and conjectures separately. A computational certificate is scoped to its actual finite domain. CI green is not proof of novelty or maintainer certification. A Lean declaration counts as formally verified only after its exact statement, build revision, dependency/axiom report and absence of unapproved gaps are inspected. Novelty is independent of proof status; default unresolved, except elementary established deductions. Do not infer authorship or external endorsement from correspondence.

## Seed inventory

The five DUAL-009 entries below are transcribed in substance from the merged certification record, [PR #237](https://github.com/SireLuke/PANoRAMic.os/pull/237), [CERTIFICATION.md](../experiments/dual_009/CERTIFICATION.md), inspected blob 22cfd9be26692f15b3179a2ab1620d70b81fe234. Scope throughout: the specified C7 population and the frozen DUAL definitions. Attribution: Veldora, Cosmo and Diablo as individually specified in that record; Lucas certifier. Registry entries do not supersede the source.

| ID | Statement and hypotheses | Evidence grade | Novelty | Certification |
|---|---|---|---|---|
| PAN-THM-0001 | DUAL-009: reversal h conjugates g to its inverse and bijectively exchanges the two dual cubic labels, yielding equal swapped class counts. | Deductive swap argument with exhaustive finite action check | Unresolved | Source certified |
| PAN-CMP-0001 | DUAL-009: full 262144-transversal joint census has seven classes of sizes 98304, 49152, 49152, 32768, 16384, 8192, 8192, with exact labels in source. | Exhaustive multi-implementation computation | Unresolved | Source certified |
| PAN-CMP-0002 | DUAL-009: A, h and Ah have no fixed points on that population; the Klein-four action has 65536 orbits. | Exhaustive finite verification plus orbit-size deduction | Unresolved | Source certified |
| PAN-CMP-0003 | DUAL-009: every cubic-bearing kernel in the population retains at least one cubic in Q=K/F_ind. Not a claim about F_int. | Exhaustive finite verification | Unresolved | Source certified |
| PAN-CMP-0004 | DUAL-008 antipodal reduction is exact on all 262144 labels, as reverified in DUAL-009. Exact label definition and reduction map deferred to source extraction. | Exhaustive finite verification | Unresolved | Source certified |
| PAN-CMP-0005 | ATSSC CTRL-002: A3 64 transversals, Nebe involution fixes 16; joint stabilizer histogram (1,2):48 and (3,3):16; W orbit sizes 8,8,24,24; Aut orbit sizes 16,24,24. | Exhaustive census reported; independent audit in separate PR | Unresolved; no novelty claimed | [#265](https://github.com/SireLuke/PANoRAMic.os/pull/265) README present on main, [#266](https://github.com/SireLuke/PANoRAMic.os/pull/266) audit certification not verified |
| PAN-THM-0002 | ATSSC CTRL-003: for a finite set with free involution j and H acting by permutations commuting with j, an invariant transversal exists iff no h sends x to j(x); if admissible the count is 2^k for k pair-orbits, otherwise zero. Existence and count grouped as one theorem. | Deductive elementary orbit proof; independent audit reported | Established elementary argument | [#268](https://github.com/SireLuke/PANoRAMic.os/pull/268), not verified on main |

ATSSC attribution: Professor Gabriele Nebe for the A3 witness, Val for census and orbit theorem implementation, Diablo for independent audit, Lucas for native MAGMA reproduction and certification. No claim of endorsement or coauthorship by Nebe. Source: [ATSSC README](../experiments/atssc/README.md), inspected blob 1a871e082703b714d8d072547b1657e4f2e1164a. CTRL-003 main-path lookup returned 404 at intake; retain as proposed proof, not certified main content.

## Initial tally (registry rows only)

- Distinct deductive theorem entries: 2 (one source-certified, one pending).
- Computational claim bundles: 5 (four source-certified, one pending review).
- Formal Lean declarations individually verified for this registry: 0. This is not a claim that the repository has none.
- Novel original theorems established by this inventory: not assessed.

## Extraction queue — do not count yet

- DUAL Lean: earlier reported 13 declarations; enumerate exact names, statements, axiom reports and build revisions, then deduplicate against registry.
- RGGE: bijective reordering, cycle closure, finite witness checks.
- DUAL: alternating GF(2) rank parity, odd-order subgroup preservation (potential corollary of CTRL-003), other orbit and dihedral relations.
- Leech: full B rank/nullity, kernel basis and coordinate equivalence, COV selector laws, quartet survival, transport and coupling certificates. Distinguish observed values from theorem proofs.
- ATSSC: CTRL-001 provenance; CTRL-003 proof and audit; D4 preliminary census and F4 intersection laws. Separate independent computation from certification.
- DUAL-010: local hashes and 9/16 reported label-change fraction; canonical comparison and structural derivation pending.
- FKC/HKCC: uniform heat-contraction identity on E8 coordinate signals, precise graph and normalization, exact proof and reproducible experiment pending source filing.
- Other PAN repositories: formal and computational claims, linked rather than duplicated.
- Existing boards: [HOUSE_BOARD](../governance/house/HOUSE_BOARD.md) HB-003 and HB-005 motivate axiom and statement-fidelity checks; [BOARDS](omniquasi/BOARDS.md) provides research categories. No dedicated registry found in the limited intake search.

## Entry requirements and workflow

For each new entry record ID, exact statement, hypotheses, evidence grade, source path and immutable revision where available, reproducibility command, dependencies/axioms, attribution, novelty assessment, independent review, certification and any superseded claims. Missing fields explicitly marked pending; never silently promote an entry. Preserve history and link corrections rather than erase failed claims. Registry changes through PR review; Lucas retains certification and merge authority.

Proposed seats: Val extracts and deduplicates mathematical statements; Diablo audits proofs, assumptions and negative controls; Cosmo audits provenance and duplicate claims; Lucas certifies. These are proposed assignments, not evidence that reviews occurred.
