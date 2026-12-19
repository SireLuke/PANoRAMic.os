# PAN-CONTINUITY-000 · inspection before implementation

Snapshot of main on 2026-12-18. PANoRAMic.os at 2d0d19bf0c4f8a0c58a934e7ee0acb6309ea2c39. Search covered tracked paths, code for task queues, leases, retries, checkpoints and provenance, and the board and registry material below. No contest responses needed. These findings are scoped to inspected sources. An absent search result cannot rule out private deployments.

| Maturity | Existing component | Use or boundary |
|---|---|---|
| Reusable | [Reactive board](../omniquasi/reactive/README.md), projects.json, .github/workflows/reactive-research-board.yml and [yield observatory](../omniquasi/yield/README.md) | Keep the existing PR, schedule and artifact reporting. Delivery state and audit are separate. No board write-back or task authority. |
| Reusable | [SAPADAL-001](../../experiments/sapadal_001/), [002](../../experiments/sapadal_002/), [003](../../experiments/sapadal_003/) and corresponding sapadal-00N.yml workflows | Replay the three existing deterministic Node programs, in registry dependency order, against their checked-in results. Preserve the byte comparison for 001 and numerical tolerance for 002/003. No change to those workflows. |
| Reusable | [Experiment registry](../omniquasi/registry/README.md), [recovery index](../recovery/RECOVERY_INDEX.md), [AI board](../omniquasi/boards/AI_SYSTEMS.md) | Keep discovery, historical qualifications and review in their existing homes. This tooling pilot adds no new claim to the experiment registry. |
| Partial | experiments/dual_009/census_dual009.py and experiments/leech24_eqbit_001/leech_b_rank_v2.py | Durable workload-specific cursors. The latter distinguishes rank from the next column. Neither owns cross-workload authorization or review. Do not repurpose their state. |
| Partial | core/data/funnelScheduler.ts and core/data/provenance.ts | Ingestion timers and source tracking. No evidence of durable, bounded research leases in this path. |
| Partial | [RelayWorks](https://github.com/SireLuke/RelayWorks/tree/b47807df3a5a6fde9a2ddfd0b43fd3b79dc47605) backend/src/services/task.service.ts, routes and middleware, dual2/README.md | Human task assignment, roles, review and council clients. Importing the agency service would add a database and identity assumptions. No automatic independent judgment. |
| Partial | [Kernel placement ledger](https://github.com/SireLuke/pan-fractal-kernel/blob/4e8f5818e807dec6dd2c216b7d05383486af0650/abom_v8/routing/ledger.py) and experiment CI | Adopt the hash-linked event pattern and its external-anchor caveat. Placement events have different semantics. |
| Partial | Wayfinder III/IV local receipts, verification scripts, [Lemma Vera plugin](../../plugins/lemma-vera/README.md), [MOSAIC](../../experiments/vera_mosaic/) | Local pins, resource stops, offline scoring, opt-in skills and revocation simulations serve different roles. Preserve the Wayfinder stop. Do not replay inference or publish local bundles. |
| Proposed only here | VERA-CONTEST-001 protocol, SAPADAL-003 follow-on storage/provenance work | Carry objections and scoped recusal forward. No contest evaluation, new experiment or policy change authorized by this inventory. |
| Missing in inspected interfaces | Local bounded handoff from a pinned task to restartable quarantined results with independent review still closed | Add a single fixed replay adapter. No general scheduler, remote access, agents, polling service, cloud fallback or local-model layer. |

The three pinned main snapshots above received code inspection. Five other indexed owner repositories received a metadata and default-branch keyword screen only (scheduler, checkpoint, idempotency, dead-letter, Wayfinder and SAPADAL). A document hit and an application checkpoint hit did not establish another research runner. No equivalence claim about unindexed branches.

## Obstructions

The reactive projects.json snapshot contains 14 records. Ten say audit pending, three not started, one not recorded. A pending audit is a queue signal, not proof a researcher is idle. The separate [census](obstructions.json) samples concrete constraints and explicitly labels controls. It cannot measure a share of hours lost. Instrument wait start/end and overlapping reasons before comparing review delays with compute delays. Do not infer more inference capacity would unblock review.
