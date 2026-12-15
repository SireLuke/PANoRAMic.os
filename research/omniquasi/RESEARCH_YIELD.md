# PAN Research Yield Metrics — RYM-001

2026-12-14 — Lucas (direction), Val (draft). Proposed for Cosmo audit and maintainer certification.

A rejected hypothesis can yield a useful counterexample. Keep outcome and usefulness separate; do not relabel a rejection as confirmation.

## Census contract

One row per distinct, frozen hypothesis or bounded claim, not per assertion, fixture, permutation, rerun, or PR. Assign stable claim IDs; link source pin, preregistered criterion (or explicitly retrospective), evidence, and supersession history. Separate exploratory from confirmatory cohorts. Count dependent claims transparently; do not infer statistical independence.

Required fields: claim_id, family, hypothesis, criterion, cohort, outcome (confirmed/rejected/inconclusive/not_tested), evidence_kind (proof/formal/computational/empirical), source_pin, receipt, reproduction (independent/same_implementation/none), formal_status (verified/not_verified/not_applicable), unexpected_finding (description or none), reviewer, date. Failed execution is not a rejected hypothesis; expected negative controls are control receipts, not separate discoveries.

## Reporting

- Confirmation fraction C/(C+R), rejection fraction R/(C+R); negative-to-pass ratio R:C, with raw counts. Undefined if denominator zero.
- Report inconclusive and untested separately, plus total cohort size.
- Independent reproduction fraction among resolved claims eligible for reproduction; report denominator and exclusions.
- Formal verification fraction among claims eligible for formalization; report denominator and exclusions.
- Unexpected findings: count distinct evidence-backed findings, linked to originating claims, separately from outcomes; no double counting.
- Report by family, cohort, and date; no inference of future discovery probability from historical rates.

## Initial calibration (not a portfolio census)

VERA-TENSOR-001 (PR #308): exhaustive 40,320 layouts, training 111→36; matched control 32→8; deliberately shifted control 19→67; all 32 training optima worse than baseline on shifted workload. One experiment, multiple bounded observations; the shifted control is constructed, not a blinded generalization test. Independent reproduction reported by Cosmo; board provenance checked. Do not count 40,320 layouts as independent confirmations.

## Next gate

Inventory historical claims from pinned boards and reports, assign IDs and inclusion criteria before computing rates, reconcile duplicates with Cosmo, publish unresolved rows. No aggregate ratio claimed yet. Keep V8-TENSOR-002 and PAN-GEO-RECON-001 execution separate from this governance proposal.
