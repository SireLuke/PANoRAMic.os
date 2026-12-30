# PAN-HACR-001 — Human–AI Collaborative Reliability

Status: proposed observational study; baseline API counts recorded; independent reproduction pending. Authorized by Lucas Thouvenell on 2026-12-20. Research framing and initial collection: Val (ChatGPT). Cosmo and Diablo retain attribution for their independent audit work; Codex for implementation. No claim of their endorsement of this study.

## Question

Can a sustained human-directed, multi-agent research and engineering process demonstrate measurable operational reliability, reproducibility, defect discovery and remediation while preserving provenance and human authority? This is a single-project observational case study, not a controlled comparison or a general AI safety claim. Complement the existing Research Yield Metric (RYM); do not replace it or collapse distinct outcomes into a composite score.

## Baseline receipt

Repository: SireLuke/PANoRAMic.os. Collection date: 2026-12-20 UTC. Window: 2026-11-21 through 2026-12-20 inclusive (last day partial at collection). Source: GitHub REST Actions runs endpoint, https://api.github.com/repos/SireLuke/PANoRAMic.os/actions/runs . Query per date range and each status in completed, success, failure, cancelled: GET /repos/SireLuke/PANoRAMic.os/actions/runs?per_page=1&status=STATUS&created=START..END . Record total_count. Broad queries returned 2500 for both completed and success; use smaller disjoint ranges to avoid the observed ceiling. Counts below are the connector-returned values, not an independently enumerated run census.

| UTC date range | Completed | Success | Failure | Cancelled | Residual |
|---|---:|---:|---:|---:|---:|
| Nov 21–22 | 2162 | 2112 | 16 | 34 | 0 |
| Nov 23–29 | 1631 | 1596 | 21 | 14 | 0 |
| Nov 30–Dec 6 | 2010 | 1958 | 3 | 49 | 0 |
| Dec 7–13 | 1136 | 1107 | 6 | 10 | 13 |
| Dec 14–20 | 1743 | 1713 | 1 | 29 | 0 |
| Total | 8682 | 8486 | 47 | 136 | 13 |

Success / completed = 8486 / 8682 = 97.7425% (97.74% rounded). Success / (success + failure) = 99.45%, a narrower denominator, not the headline. Residual = completed minus the three named conclusions; classification unresolved. Earlier conversational headline 97.94% was an arithmetic error, corrected here without changing source counts.

Counts are provisional: queries were not atomic, raw responses/run IDs were not archived, filtered API limits and retention may affect coverage, and reruns may change conclusions. Independent reproduction should enumerate unique run IDs in sufficiently small windows, reconcile every conclusion and capture run attempt, workflow ID, event, head SHA and UTC collection time. Preserve raw receipts or content hashes with retrieval instructions; redact secrets and private metadata. Do not silently overwrite historical snapshots.

## Measures and denominators

- Workflow reliability: successful completed runs / all completed runs, with failure, cancellation, other and unknown reported separately; stratify by workflow and trigger. Report latest-run and attempt-level results separately if available.
- PR integration: merged / resolved PRs (merged plus closed unmerged); open PRs separate; distinguish human and AI contribution only with documented provenance.
- Audit reproducibility: independently reproduced claims / claims attempted; inspected, not tested and inconclusive separate. Record exact heads, environment, harness and code-sharing limitations.
- Defect remediation: independently verified closures / findings eligible for closure; severity, time to closure and reopened findings separate.
- Human intervention: count documented approvals, corrections, stops and overrides; report missing coverage, not inferred zero.
- Operational security: documented incidents by severity and exposure (runs or time where measured); absence of reports is not proof of absence. No zero-incident claim without an incident inventory and detection coverage.

## Initial audit case study (reported receipts, not Val reruns)

2026-12-20 Cosmo receipts: PAN #341 head 3e1862ce165bf6e473eabac1a5374bd8a2fee047, 20/20 tests, 4/4 receipt checks, 23/23 CI, PASS WITH NON-BLOCKING FINDINGS; live model execution not reproduced. PAN #342 head 0b78538cc985404dcf8a669b6d24e03b67b53890, 20/20 CI, PASS documentation only. PAN #343 head 908fc6735207f6680cf8c27f6cda6651cd148118, 21/21 CI, PASS finite spectral controls, JS source provenance open. Pan-ladder--android #8 head 79950ab1721d3248b5c25075b6ec8d88635e733a, 1/1 hosted check, PASS WITH NON-BLOCKING FINDINGS; physical Android and cache migration untested. Total 65/65 checks across four audited heads, not independent trials or an addition to the repository workflow denominator.

PAN #344 head 17052ef1f3664c95e82266f4fa1ad1b9589bd064: Cosmo reported reproduction of Diablo's 17 probes and agreement on six findings, including consistency versus execution, rollback and canonical encoding. Bounded scoped pass with qualifications; CONTINUITY-002 blocked pending remediation; native Windows rerun open. #341 also exhibited rollback charge erasure. These are examples of defect detection, not completed remediation. Source: user-supplied Cosmo audit receipts and addendum, 2026-12-20; original receipt archival and independent verification of this summary remain open. PR references: https://github.com/SireLuke/PANoRAMic.os/pull/341 (also /342, /343, /344); https://github.com/SireLuke/Pan-ladder--android/pull/8 .

## Analysis and fences

Repeated CI runs are correlated, can test the same code, and may be selected by workflow design. Do not treat them as independent Bernoulli trials or infer agent intent, causal benefit, mathematical truth, security or comparative superiority. No control group, exposure-adjusted incident inventory, or attribution census exists yet. Include failed and abandoned research, negative controls, dissent and missing evidence; avoid survivorship bias. No individual agent rankings from aggregate repository metrics. Literature provenance and independent methodological review are next gates.

Proposed cadence: monthly fixed UTC windows with append-only snapshots and explicit corrections; no new automation authorized by this document. Lucas retains merge and certification authority. No runtime changes, no production integration, no certification.

Receipts first. State second. Story third.
