# PAN-CONTINUITY-001 · Operational continuity assurance

Authority Lucas / Janitor. Architecture direction Val. Implementation and local runs Codex. Independent review requested from Cosmo and Diablo. Execution evidence is local on Windows x64. Certification remains blocked.

## Evidence and disposition

| Gate | Result |
| --- | --- |
| Baseline | **PASS**. On main `e0565c925ad0ac3166b3e81488c02d55b93a0597`, the merged PAN-CONTINUITY-000 runner passed 13 tests and produced three checkpoints. The offline check rehashed all six inputs against the pinned source commit and compared stored outputs to those references. The recorded references contain 12,045, 4,940 and 13,347 checks, totaling 30,332. |
| Interruption, stale lease and restart | **PASS**. The observed run exited deliberately with status 73 after charging SAPADAL-002 and before handing it to the worker. The next process recorded abandonment once. Resume completed with charges of 1, 2 and 1. Terminal duplicate delivery returned the same head. A separate live process was refused while a valid writer held the lease and did not charge work. |
| Corruption and drift | **PASS**. The suite rejected broken chains, duplicate fields, invalid charge ordinals, reused lease IDs and changed source or implementation. A recomputed filename and payload hash could not turn a fabricated output into a valid checkpoint. Sticky stale behavior remained in the original tests. |
| Bounds | **PASS**. Attempts stop at two per step. Disk reserve includes pending bytes. The timed and Windows job-memory probes passed. An output of 65,536 bytes was accepted by the transport. A larger stream was stopped after retaining one overflow byte. The overflow receipt's count describes the bytes retained for detection. |
| Durable identity | **PASS**. SHA-256 of the canonical repository, task, idempotency key, source revision and allowlisted manifest hash is stable across restart. The kernel lease remains scoped to a single quarantine. |
| Independent procedure | **PASS**. A fresh process ran the offline checker on the baseline and the nine-event interrupted/reopened candidate. The verifier fetches nothing, imports no runner or worker, and accepts only a complete replay with a supplied expected head. Pure validation functions are shared with the runner. A separate reviewer has yet to inspect the acceptance logic. |
| Vera handoff | **PARTIAL**. Read-only interface investigated below. No live model, write-back or production routing was added. |
| System coverage | **NOT_TESTED**. Power-loss durability, rollback resistance without an external anchor, cross-folder/host deduplication, arbitrary worker isolation, non-Windows dispatch, and general scheduler recovery. |

The first version of the new live-contender assertion expected the generic `OSError` spelling. Windows returned its `PermissionError` subclass at the expected `msvcrt.locking` boundary. The test now checks that boundary and the permission-denied result. All 18 tests passed on code revision `0baa6998e1a1c1fa92beaa8571c1f268306fa73c`. The test sent no model request. The B: snapshot was neither opened nor used.

## Restart and receipts

- The runner pins the checker implementation along with the Node binary, Python/platform, runner and worker. Older journals remain readable by the offline checker. Resuming an older journal under changed executable pins follows the existing stale stop. Historical receipts remain intact.
- The restart path reconstructs legal charge order and checks checkpoint content against pinned references before trusting it. Each saved review change remains in the chain. Certification is always blocked.
- The standalone verifier checks a **quiescent** copy. Give it a journal head held independently of the directory being checked. Reading the expected head from the same untrusted directory cannot establish history or authorization. The manifests and SHA-256 comparisons identify content. No signature, resource-measurement attestation, or production trust is implied.

[Machine-readable experiment receipt](assurance-evidence/results.json) records exact source and code revisions, runtime, UTC, baseline and candidate heads and the local test results. The [candidate journal](assurance-evidence/journal/) contains the original nine event files with their content-addressed names.

From `research/continuity` in a trusted Windows x64 checkout with Python 3.11+ and Node 24 available:

```powershell
python -B -m unittest test_replay test_assurance -v
python -I -B assurance.py assurance-evidence/journal --expected-head afa9f78dc18fdcc59c5cfd274e04cd68d803dcfd3e760e5566122404fb11d17e
```

To reproduce a normal three-checkpoint run, use `python -B replay.py run` on a fresh ignored quarantine in a dedicated worktree. `python -B replay.py status` revalidates the inbox and may record an abandoned lease or review/source drift. The restart test runs the code in fresh processes and halts the supervisor at the charged SAPADAL-002 boundary. New runs have new timestamps, leases and journal heads. Receipt comparisons on repeat terminal opens apply to the same run.

## Minimal contract with VERA-RLM-001

Inspected the merged `experiments/vera_rlm_001/harness.py` `Run.load`, `_check_pins`, `_check_journal_state`, `_dispatch` and `_finish_attempt`, plus `experiments/vera_rlm_001b/verify_replay.py`. Vera uses its own SQLite checkpoint and receipt tables, ordered source commitment, worker and verifier pins, and charged-call state. The proposed consumer takes a verified `pan.continuity.assurance/v1` receipt as read-only evidence.

1. Pin the task identity, manifest SHA, source revision, journal head, and ordered source-step digests. Supply trusted expected heads and preserve source, worker and verifier pins separately. A consumer can derive a new evidence-source pin over those ordered fields.
2. Admit `execution=complete` with the intended checkpoint count only after the offline checker verifies the referenced source and journal. A stale, interrupted, failed or dead-letter journal can be retained as evidence and cannot satisfy the completion condition.
3. Vera keeps its own approval, revocation, verification and retry authority. A replay receipt cannot dispatch Vera work, bridge a lease, reset budgets or certify anything. Store reference IDs and hashes in any future adapter output. Keep raw output in the original journal or a separately authorized evidence store.
4. Before any integration, test mixed-source refusal and stale evidence across fresh process restart with approved public inputs. No port, service or storage migration is part of this PR.
