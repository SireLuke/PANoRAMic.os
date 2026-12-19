# VERA-RLM-001B · Archived Vera receipt replay

This single-case gate starts from the F1 head `5d598aab9a9c021180d32549c8601661cc81f8bb` of draft PR #340. It uses one existing receipt produced by Vera's Phase 3 recovery withdrawal simulator. The receipt is an actual archived output for a scripted case. Its evidence scope is the decision as of that receipt.

## Source and privacy

The read-only importer selects row index 16 (zero-based) from the local `lemma-vera-phase3-recovery/withdrawal.json` archive. The receipt records the attempt to reuse the revision-1 correction after a second dispute. The source logic requires a linked correction for the next revision. Here revision 1 was already current, revision 2 was required, and the exclusion remained disputed. Vera recorded `no_verified_change` and participation stayed withdrawn. Later corrections in the archive belong to later states outside this replay.

The importer authenticates the local bytes against a pinned SHA-256, verifies predecessor links and the saved source head, and exports [one allowlisted projection](sanitized_receipt.json). It retains only the archive and row hashes, predecessor, row index, controlled decision and state codes, dependency identifier, review and current revisions, and same-scope flag. It omits raw task names, reference strings, other rows, private records, and operator or model input. Only the sanitized file is present in CI. The original archive hash was `37c514f097e9b574c4d4c2efbcc796e800da942b15deac4766146dad69ca29a6` both before and after local verification.

The existing VERA-RLM-001 scheduler, lease, retry logic, and exact verifier are reused. The fixture's source remains the default. This replay supplies a bounded typed source with three scoped records, including the stale review. The source pin identifies the sanitized receipt. The adapter implementation is pinned with the verifier contract. The worker receives just the one stale record in the selected leaf. The run uses a deterministic fault worker, no model server, and no write path to the source or to Vera.

## Observed sequence

| Stage | Observation |
| --- | --- |
| Before interruption | The exact verifier rejected a proposal to use `exclusion-review-r1`. |
| Abrupt exit | The second charged attempt terminated the worker process with exit 17. The durable checkpoint still had call 2 in flight. |
| Fresh process | Resume closed call 2 as `interrupted`. Call 3 submitted the same stale reference, was rejected, and exhausted the controlled retry budget. |
| Terminal replay | A further fresh process left the failed root, call count, and all nine receipts unchanged. No proposal was accepted. |

[Replay receipts](replay_receipts.json) include the interruption prefix, configuration pins, final checkpoint, and chained journal head `651923650b17de5fef44ca23d48350c247fe2c21a67c66d45a8c14e065837e4d`.

The independent checker uses only the standard library. It imports neither the adapter nor the harness. With the original archive available, it separately checks all predecessor hashes and the pinned head, verifies the selected row against its precursor, and applies the linked-next-revision rule. It reconstructs the replay journal chain, checks both stale proposals and the charged interruption, and rejects a terminal result that would promote the stale reference. Local verification used the original archive. Hosted verification uses the pinned sanitized projection and replay journal. The head is a reproducibility check. The original Vera approval and revocation logic is unchanged.

## Reproduce

From the repository root, use a fresh SQLite filename. The first check exercises fresh real processes and reproduces the archived evidence exactly. The five gate tests cover the positive replay and negative controls for a rehashed acceptance, an uncharged interruption, a missing receipt, and a changed projection. The original 18 tests remain part of the same workflow.

```sh
python -B -m unittest tests.test_vera_rlm_001 tests.test_vera_rlm_001b -v
python -B -m experiments.vera_rlm_001b.replay fresh-001b.sqlite > replay.json
python -B -m experiments.vera_rlm_001b.verify_replay replay.json
```

On a host with the original local archive, the following read-only commands reproduce and verify the projection. Use a separate output file if retaining the projection from the first command.

```sh
python -B -m experiments.vera_rlm_001b.receipt ../lemma-vera-phase3-recovery/withdrawal.json
python -B -m experiments.vera_rlm_001b.verify_replay replay.json --archive ../lemma-vera-phase3-recovery/withdrawal.json
```

Local result: 23/23 tests passed and the independent checker passed with the original archive. The 001 and F1 live receipt files remain historical, byte-for-byte unchanged. The extended harness has a new verifier implementation fingerprint. A paused run from the F1 code must be opened with that revision or started afresh under the new implementation.
