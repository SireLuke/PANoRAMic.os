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

## Hardening after Diablo's audit

Diablo independently reproduced the scoped v1 replay at `ebb8eaa2b56fc4528a6766a62acbeb1a44386d8b` and exercised tamper, crash and SIGKILL controls. The original local archive was unavailable to Diablo. Its hash and before/after comparison remain author-attested. The controlled exit 17 in both archived replays is intentionally injected by the worker after the first rejection. Both replays concern this one frozen receipt.

- **H1.** The v3 checkpoint source commitment is SHA-256 of UTF-8, compact, key-sorted JSON with `schema: pan.vera/source-commitment/v1`, the source key, the sanitized provenance fingerprint and the ordered `[id, status]` records. Order is significant. These are all record fields consumed by the exact eligibility verifier. The core derives this commitment from the supplied immutable source value. It checks the commitment before continuation. The adapter implementation remains part of the separate verifier contract.
- **H2.** A non-passed task cannot contain a result or accepted-call field. A terminal parent must agree with its child dispositions. Load checks persisted task results, charged attempts, start/completion order and terminal outcomes against the journal. Open calls have only a task and call number, cannot coexist with a terminal root, and must match the outstanding journal start. Start and interruption receipts cannot carry completed evidence. Impossible states fail closed without repair.
- **H3.** The standard-library checker anchors literal worker and verifier contract pins for both archived exports. The values were independently recomputed from the audited Git source and the hardened source using canonical JSON and SHA-256 of normalized implementation files. An artifact with an altered pin fails even when its configuration, prefix and final head were all recomputed. The checker independently reconstructs the v2 export's record commitment from the pinned projection and the three expected normalized rows.

The prior 001 and F1 live archives, 001B sanitized projection and [001B replay v1](replay_receipts.json) remain byte-for-byte intact. A fresh hardening run produced [001B replay v2](replay_receipts_v2.json) from the same receipt. Its in-flight call was charged, both stale proposals were rejected, and its terminal reopen left the nine receipts unchanged. The new source and verifier semantics require a fresh v3 checkpoint. Checkpoints from earlier formats require their original revision.

| Commitment | Audited 001B replay v1, checkpoint v2 | Hardened 001B replay v2, checkpoint v3 |
| --- | --- | --- |
| Source | `334d436fc7acb2517cd1f92a148941e36a34dc8e5a7a8579f043bec82b5e0ce2` | `8a362ca5cb8ed372bad297b58d7de59a91c66803a86ae63c2a1421e9ee3a0068` |
| Worker contract | `7baa5dcab0b7a83b9048eb8bdc89b44f9b7fd36f19acd2acc7b176e465cb0852` | `dfd5a7f2c2aed886549446f1a3f08e62cd6fd47547b19e2d923b6a68528ab7dd` |
| Verifier contract | `743ce78af724178f6bdce117df7cd62a6a85fc96572a4e3990682060163f276e` | `441e53b4ef53314c0724a8955e31483f685db4d34c3e5288fc68d23ec0abf8b8` |
| Interruption head | `2b33dc7bc5cd58adf8da3160618444961327416e925b227c8afe7a8872c3dfb6` | `99891735d23c7ccf856516dd95fb78a56327cbf97db5ee2178e34d47e519f47a` |
| Final journal head | `651923650b17de5fef44ca23d48350c247fe2c21a67c66d45a8c14e065837e4d` | `902c1bd2f542a3b7e0935e9e36ff75fa6eda43e1a6b501315e5347787552d087` |

Run from the repository root. The local archive checks remain read-only. CI checks the two committed artifacts with the sanitized projection.

```sh
python -B -m unittest tests.test_vera_rlm_001 tests.test_vera_rlm_001b -v
python -B -m experiments.vera_rlm_001b.replay fresh-001b-hardened.sqlite > hardened-replay.json
python -B -m experiments.vera_rlm_001b.verify_replay experiments/vera_rlm_001b/replay_receipts.json
python -B -m experiments.vera_rlm_001b.verify_replay experiments/vera_rlm_001b/replay_receipts_v2.json
python -B -m experiments.vera_rlm_001b.verify_replay hardened-replay.json --archive ../lemma-vera-phase3-recovery/withdrawal.json
```

All 37 tests passed locally, including the original 23 and 14 added controls. The independent checker passed for both archived generations with the original local archive. Runtime SQLite and its journal remain local, unsigned evidence. The loader detects the covered logical inconsistencies. Protection against a party that can rewrite the code and coherently replace the database and journal would require a trusted external anchor. The controlled replay does not establish arbitrary model behavior or alter Vera's production adjudication.
