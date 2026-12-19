# PAN-CONTINUITY-000 · one deterministic replay

Compute continues. Questions queue. Certification gates stay closed.

[Inspection](INVENTORY.md) · [obstruction census](obstructions.json) · [pinned request](task.json) · [AI board](../omniquasi/boards/AI_SYSTEMS.md)

This is a Windows x64 pilot for one task in a trusted checkout. It has no daemon, user-supplied command, queue service, model, board listener, network client or approval path. Keep the three original SAPADAL verifiers and their CI workflows. An operator with permission for this task can resume the fixed sequence locally without a cloud bench.

## Local reproduction

From research/continuity on Windows x64 with Python 3.11+ and a trusted Node 24 executable on PATH, use the following commands. Tests use temporary fixtures. The replay writes only to the ignored quarantine folder.

```powershell
python -B test_replay.py -v
python -B replay.py run
python -B replay.py status
```

Only run dispatches. Status revalidates inputs and records observed abandonment, review changes or staleness. Exit zero means all comparisons finished. Certification is always blocked. A busy writer or invalid manifest fails closed. Keep the same directory to resume. Do not clear it to bypass a stop.

### Execution contract

- The reviewed runner embeds one allowed task.json SHA-256, 020b9791c6792651a5ae8bc1a88f182ac227b17d0d0f5d9612984051d79dbcba. The relay authorizes this bounded replay. The hash fixes its scope. A manifest cannot grant itself authority. Trust the reviewed code and machine separately. This is no signature scheme.
- The source commit identifies the six upstream files. code and reference in each step pin verify.cjs and results.json respectively, normalizing CRLF to LF only. Hash the exact buffers before use. Recheck the full snapshot at entry and after each worker. The Node executable digest identifies the runtime. Python version, platform and adapter hashes bind the environment. No seed or model is used.
- One writer per local quarantine. A Windows byte-range lock lives with the writer handle. No timer can steal a live lease. A new owner records an unmatched start as interrupted and charges that attempt. No heartbeat or distributed lease is needed here. A hung supervisor can delay progress and requires operator intervention.
- Checkpoints store the raw output, its hash, measured time, Windows job peak counter and exit state in a hash-linked event. UTC starts and ends are separate events. Each new event is flushed and renamed on the same volume. A .pending file has no checkpoint authority and counts toward the disk budget. Earlier records stay intact. Repeated delivery skips committed steps. A crash after computation but before commit can repeat a pure calculation.
- Three steps in order, two starts per step across restarts. On failure stop and report. A subsequent authorized invocation can spend the remaining attempt. Exhaustion dead-letters the task. No successor tasks. The sequence has at most six worker starts and 90 seconds of worker budgets. Each worker has 15 seconds including startup charged against the deadline, a 256 MiB Windows job commit limit, one active process and kill-on-close. The parent assigns the job before sending the program via stdin. Missing enforcement fails closed. Node runs the pinned code with permissions restricted and no inherited preload options. The approved programs use no network or file I/O.
- A 1 MiB maximum applies to logical event-store bytes including partial writes. Reserve 512 KiB before each step. Evidence includes up to 64 KiB of raw text and a full digest. Oversize results fail. These bounds cover the workload and its store. They do not cap the Python supervisor, OS startup, physical disk allocation or an untrusted arbitrary program. This tool must never accept arbitrary scripts.
- Any observed change to a verifier, reference, adapter or runtime invalidates the entire chain conservatively. A stale event is terminal even after restoration. A rejected task manifest or bad journal blocks use. Consult current status before relying on any prior result. No continuous watcher, revocation broadcast, malicious rollback protection or power-loss durability claim. Compare the head against a separately held receipt. Never treat an isolated checkpoint as current authority.

### Review and objections

The census records execution separately from certification. Its review queue is advisory. Pending, unavailable and recused are explicit bench states. Record recusal scope and objections there. The runner retains previous snapshots on observed changes. No replay, duplicate vote or alternate process can endorse, appoint a replacement, resolve an objection or certify. This models a review hold only. If a new objection or authority decision suspends computation itself, withhold dispatch externally. No open-ended task authorization, live governance synchronization or blind submissions are in scope.

## Construction receipt · 2026-12-18 CST

Windows x64, CPython 3.14.7, Node v24.21.0. Node binary SHA-256 ba4e6d110e8c1592a1ecd390f6b05f3da124b13871a5be62b341a07a853c6c32. Node 22 is used in SAPADAL CI. No cross-runtime equivalence assumed.

| Existing replay | Reported checks | Worker seconds | Job peak bytes | Output |
|---|---:|---:|---:|---|
| SAPADAL-001 | 12,045 | 0.091 | 27,394,048 | Exact LF bytes |
| SAPADAL-002 | 4,940 | 0.116 | 29,237,248 | Exact LF bytes |
| SAPADAL-003 | 13,347 | 0.141 | 39,497,728 | Exact LF bytes |

All three normalized output hashes matched task.json references on this run. 001 requires exact bytes. 002/003 apply the ordered-structure, absolute 1e-10 numerical comparison from CI. Seven committed events, 46,793 logical bytes, no retry. The status check returned the same head, 386a912dc2b3c6246f95510cdfa4a8e7b4779cd03db41c6730433012c501e588. Run-specific timestamps and lease IDs make future heads different.

The first test run passed 12/13. The memory test originally expected the peak counter never to exceed the cap. It reported 190,328,832 bytes against 100,663,296. A paired allocation probe showed a RangeError at 96 MiB and successful allocation and access at 256 MiB for the same 160 MiB request. The final test requires both outcomes. No worker limit was raised. Treat the peak counter as an observation, not proof of successful allocation.

Final local tests passed 13/13. They cover abrupt exit during step two, abandoned lease recovery and resume, live-writer exclusion, duplicate delivery with an unavailable bench, scoped recusal with preserved objection, malformed and unauthorized requests, sticky stale references, adapter drift, disk exhaustion, timeout, paired memory control, poison retry limit, event corruption and comparison boundaries. The existing offline board fixture also passed via `node research/omniquasi/reactive/board.cjs --test` from the repository root.

## Stop here

No evidence yet supports a general scheduler or model fallback. The board does not measure blocked hours. Diablo should challenge the resource and restart controls. Cosmo can check the quarantined chain later. Val and Lucas should decide whether an external monotonic head, signed authority revocation or finer-grained dependencies are warranted before adding tasks. Lucas retains certification. No independent review claimed.
