# VERA-MOSAIC — temporal reasoning-network research

Status: exploratory graph pilots, not production Vera or biological brain evidence. User-originated design: 24 lanes in eight three-lane chambers, static/random cross-weaves, closest-opposite undulation, crossing junctions; Val developed simulation controls. Cosmo independently reproduced MOSAIC-003–008 at the two historical heads listed in AUDIT_STATUS.md; MOSAIC-009–011 independent review pending. No novelty claim.

## Archived receipts

- MOSAIC-001/002: conceptual scheduler and static weave comparisons; original standalone receipts not available in this intake. Prior numeric summaries are not certified.
- MOSAIC-003: six-phase undulation baseline reproduced by MOSAIC-004/005/006/007 (mean 2.217391304347826, worst 3; frozen phase zero fails all 24 origins).
- MOSAIC-004: crossing, unrestricted random, and noncrossing swap/copy pilots. Swap preserves 48 undirected links and degree 4; copy uses 60 effective links. 200 layouts per family, 24 origins x 6 phases per arm per layout. Source and JSON preserved.
- MOSAIC-005: 200 paired layouts, 28,800 origin-phase cases per arm. Two junctions per round vs fixed/random two, zero, and all six. Global receipt mask and ordinary next-round reach are known at zero cost; 15 pair evaluations per decision. Adaptive is an oracle-like pilot, not a decentralized protocol.

- MOSAIC-006: local endpoint bids and delayed status; 4.98% lower mean arrival than random, with 11.35% more payload sends and additional control bits. Centralized arbitration.
- MOSAIC-007: phase-local pulses match polling arrival and completion in 14,400 cases; 62.15% fewer emitted control bits, identical reserved slots. Eager notifications cost 5.59% more emitted bits than polling.
- MOSAIC-008: conflicting claims and delayed stipulated witness; small conflict-aware gain over coverage, but staggered first-claim wrong rate increases vs random. Witness is not a proof verifier.
- MOSAIC-009: revocation and replacement; weighted revocation ties coverage on stale exposure in all 5,760 cases, slows replacement on average. Synthetic tokens only; see scope and accounting in MOSAIC-009.md.

- MOSAIC-010: simultaneous competing evidence; revocation weight four reduces stale exposure 1.59% against coverage, increases mean complete delay 0.51%; same control budget, losses retained. Recursive dependency-depth follow-up proposed in MOSAIC-010.md.

- MOSAIC-011: bounded dependency BFS, 81,920 exhaustive graph/root/budget cases against Warshall closure. Conservative quarantine eliminates false acceptance under complete mandatory-dependency model; availability cost retained. Standalone, not temporal transport.

Run Python 3.10+ with standard library only:

```sh
python vera_mosaic_crossing.py > crossing.replay.json
python vera_mosaic_adaptive.py > adaptive.replay.json
python vera_mosaic_local.py > local.replay.json
python vera_mosaic_events.py > events.replay.json
python vera_mosaic_conflicts.py > conflicts.replay.json
python vera_mosaic_revocation.py > revocation.replay.json
python vera_mosaic_priority.py > priority.replay.json
python vera_mosaic_depth.py > depth.replay.json
````

Compare parsed JSON to the archived receipts; integer/float formatting may differ. Adaptive records SHA-256 of crossing source. Independent reproduction of 003–008 is recorded separately; no actual reasoning benchmark claimed. One token in 003–007, multiple synthetic tokens in 008–010; synchronous hop rounds, no congestion, crossing is a circular chord predicate rather than physical collision. Copy is additional communication, not free acceleration. No statistical independence of origins/phases assumed.

## Next investigations

MOSAIC-011 recursive dependency depth, explicit control latency, and matched total traffic budgets. Later: conflicting evidence, multi-token queues, faults, equal compute budgets, real Vera tasks, and replayable visualization. COMMONS-ATLAS-001 remains a proposed read-only federation (Mathlib, arXiv, OEIS, LMFDB, OpenAlex, PAN plus Kiwix/ZIM and optional DLMF). No production integration in this PR.
