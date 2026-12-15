# MOSAIC-006 — Local endpoint bidding

Exploratory pilot, seed 20261216, 100 paired layouts, 14,400 origin-phase cases per arm. Same two-junction maximum for random, local, stale and oracle; zero for base. Each candidate scores its two extra links by counting informed/uninformed endpoint pairs. Central arbiter grants top two bids with index tie-break; no global reach mask is supplied to arbiter. This is local sensing with centralized arbitration, not fully decentralized. Stale uses preceding round's status (initial status at round one).

Run: python vera_mosaic_local.py > local.replay.json. Compare parsed JSON to vera_mosaic_local_results.json. Local source executed in container; independent audit pending.

Local mean 2.02713 vs random 2.13348 (4.98% lower); stale 2.04230; oracle 2.00362; base 2.21739. Worst full spread 3 in every arm. Local beats random on all 100 layout means but loses 650 of 14,400 paired cases. Stale loses 1,377. No universal dominance claim. Local captures roughly 82% of oracle's improvement over random.

Cost fence: local averages 110.65 potential payload sends vs random 99.38, plus 125.98 logical control bits. Every round charges 24 endpoint status bits, 12 bid bits and 6 grant bits; no framing, IDs, routing, contention, or control latency included. Payload sends count all informed sender incidences, including duplicates. Oracle control cost uncharged by design, not a claim of free implementation. Lower mean arrival is not lower bandwidth or wall-clock cost. Completion is simulator-observed; termination detection not implemented. No real Vera workloads or biological interpretation.

Next: event-triggered bids, deduplicated sends, explicit control latency, conflicting/multiple evidence tokens, and fixed-budget comparisons. Do not treat this exploratory result as a preregistered confirmation.
