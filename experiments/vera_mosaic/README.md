# VERA-MOSAIC — temporal reasoning-network research

Status: exploratory graph pilots, not production Vera or biological brain evidence. User-originated design: 24 lanes in eight three-lane chambers, static/random cross-weaves, closest-opposite undulation, crossing junctions; Val developed simulation controls. Independent audit pending. No novelty claim.

## Archived receipts

- MOSAIC-001/002: conceptual scheduler and static weave comparisons; original standalone receipts not available in this intake. Prior numeric summaries are not certified.
- MOSAIC-003: six-phase undulation baseline reproduced by MOSAIC-004/005 (mean 2.217391304347826, worst 3; frozen phase zero fails all 24 origins).
- MOSAIC-004: crossing, unrestricted random, and noncrossing swap/copy pilots. Swap preserves 48 undirected links and degree 4; copy uses 60 effective links. 200 layouts per family, 24 origins x 6 phases per arm per layout. Source and JSON preserved.
- MOSAIC-005: 200 paired layouts, 28,800 origin-phase cases per arm. Two junctions per round vs fixed/random two, zero, and all six. Global receipt mask and ordinary next-round reach are known at zero cost; 15 pair evaluations per decision. Adaptive is an oracle-like pilot, not a decentralized protocol.

Run Python 3.10+ with standard library only:

```sh
python vera_mosaic_crossing.py > crossing.replay.json
python vera_mosaic_adaptive.py > adaptive.replay.json
````

Compare JSON to the archived receipts (adaptive records SHA-256 of crossing source). No independent reproduction or actual reasoning benchmark claimed. One token, synchronous hop rounds, no congestion, crossing is a circular chord predicate rather than physical collision. Copy is additional communication, not free acceleration. No statistical independence of origins/phases assumed.

## Next investigations

MOSAIC-006 local endpoint status, charged control messages, stale state, randomized matched controls; compare propagation, control cost, and payload traffic. Later: conflicting evidence, multi-token queues, faults, equal compute budgets, real Vera tasks, and replayable visualization. COMMONS-ATLAS-001 remains a proposed read-only federation (Mathlib, arXiv, OEIS, LMFDB, OpenAlex, PAN plus Kiwix/ZIM and optional DLMF). No production integration in this PR.
