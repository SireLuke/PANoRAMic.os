# FKC-001 — Recursive lattice cryptographic hardness (proposal)
Maintainer direction 2026-11-30; Veldora draft. Adjacent to RGGE. No encryption product or security claim.

A: exact address counts, collision and entropy accounting for E8 and Leech. B: symmetry and address recovery controls, including public prefix permutations and meet-in-the-middle where applicable. C: distinguish secret entropy from nominal address count; specify attacker observations and public parameters. D: bounded synthetic known-plaintext tests against toy constructions only. E: classical operation counts and conditional quantum query estimates; no hardware speedup claim. F: compare threat models with ML-KEM, not merely key-space sizes.

Null hypothesis: recursive geometry alone adds no demonstrated cryptographic hardness. Report successful attacks and failures. Freeze threat model, seeds, budgets and controls before runs. Never use real secrets. Visualization: address tree, collision classes and measured recovery costs, with exact data provenance. No run authorized by this draft. No deployment; use established cryptography for real data.
