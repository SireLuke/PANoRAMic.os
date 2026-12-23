# PAN-CONTINUITY-001R review handoff

Lucas / Janitor authorized local engineering. Architecture is attributed to Val. The independent findings and original probe are attributed to Diablo. Cosmo and Diablo retain independent review. PR #344 stays draft. PAN-CONTINUITY-002 and certification remain blocked.

Audited baseline `17052ef1f3664c95e82266f4fa1ad1b9589bd064`. The original detached checkout and the nine archived v1 events are retained. The archived v1 journal head is `afa9f78dc18fdcc59c5cfd274e04cd68d803dcfd3e760e5566122404fb11d17e`.

| Original Lucas-supplied attachment | SHA-256 |
| --- | --- |
| Diablo-relay-PAN-CONTINUITY-NOCA.md | `69bce305905f4ab9058e833e91ce830562264db1b56418f2a5c74e566f361a3b` |
| probe344.py | `b2ac867f3124a07fe60a174fd34c0835ea3a64c2298d38b0d0b4310dbb822642` |

The originals remain in the attachment store. Diablo's results retain their original scope, including validator reproductions, runner observations from inspection and the limits of the Linux-only bench run. The authorized follow-up uses defensive tests against bounded local fixtures. It does not replicate Diablo's original probe run. The NOCA recommendation and preserved dissent are outside this remediation.

| Finding | v2 behavior | Remaining review |
| --- | --- | --- |
| F1 | Reports journal consistency, pinned reference agreement and execution attestation as separate fields. Checks canonical UTC, event order, time bounds, job bytes, exit status and outcome fields. | Execution attestation is **unestablished**. A trusted supervisor would have to witness dispatch and completion, bind the run and exact attempt to the implementation/runtime pins and measured outcome, and deliver that claim through a channel outside the runner's write authority. No such witness, trust root or transport is provisioned. Independent output agreement establishes reference agreement. Vera retains its own re-derivation. |
| F2 | A pre-provisioned SQLite anchor outside quarantine advances by compare-and-set. Missing anchors do not initialize on open. Rollback and forks are refused when the anchor is held fixed. | Local same-host pilot. Anyone who can replace both stores, substitute the trusted inputs, or run with the publisher's operating-system privileges may defeat the local guarantee. No cross-host fencing, remote witness or power-loss guarantee. |
| F3 | Completed v2 entries are terminal and remain verifiable against pinned source blobs. Current execution eligibility is evaluated separately. | Historical checking still requires the pinned source objects and independently held expectations and head. |
| F4 | One v2 representation uses UTF-8, sorted keys, ASCII escaping, compact separators and no trailing newline. Raw event bytes must equal the re-encoded representation. v1 archives keep their existing reader. | The portable suite pins a golden encoding and digest. Non-Windows execution is a separate bench check. |
| F5 | Under the Windows writer lock, one matching unprepared temporary file may be retained under its content digest. Oversized stores, ambiguous recovery, unexpected names and special entries are refused. | At most 64 journal entries and 1 MiB total for the pinned task, including forensic bytes. Under exhaustion the runner refuses and leaves the evidence for review. |
| F6 | The operator supplies the expected Node, runtime, runner, worker, assurance and protocol commitments. The independent checker consumes externally held expectations and a finalized count and head. | The random lease ID identifies one attempt. The Windows byte-range lock excludes cooperating writers to one journal. The anchor's transaction arbitrates head advancement. Workers have no anchor API. This is not an OS sandbox against a process running with the publisher's filesystem rights. |

## Interruption and recovery

The publisher flushes the new event file, commits its digest as the sole prepared successor in SQLite, publishes the event filename and commits the advanced head. It dispatches a worker only after finalizing the start event. A crash before preparation leaves a bounded forensic entry and advances neither counter. A prepared event must be present as the exact matching temporary or published file. Recovery completes that transition or refuses. If the start was prepared but never dispatched, recovery still counts it and records abandonment before another attempt. A finalized head with a missing event is a refusal. SQLite and filesystem rename do not constitute a single power-loss-atomic transaction across the two stores.

## Review inputs

`continuity_v2.py` requires a canonical expectations packet with `run` and `environment`. Provision an anchor once for a new run under an independently controlled directory outside the journal, and supply the same anchor for each resume. The portable `verify` command accepts a quiescent journal export, the expectations packet and a separately held canonical `{count, head, run}` commitment. The anchor operator can export that packet with the `commitment` subcommand. A packet sourced only from the journal producer is insufficient evidence of independent custody. Windows tests generate synthetic expectations for their own fixtures. The v1 `assurance.py` CLI remains available for historical verification.

Retain the archived v1 tree byte for byte in review. Run `python -B -m unittest -v test_replay test_assurance test_continuity_v2` from `research/continuity` on Windows. The `OfflineTests` class requires Python, Git and pinned source objects. It does not use Windows dispatch, Node execution or network access.
