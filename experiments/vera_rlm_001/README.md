# VERA-RLM-001 · Recursive harness audit and local prototype

Baseline `00aed87443053dbcc17a4fefc00de139a37a831a` on PANoRAMic.os main. This is a standalone research fixture. It follows the PAN Commons handoff and research-gate contracts and does not alter the Lemma Vera plugin, the local research room, Phase 3A, or the Commons plugin.

## Architecture comparison

The INTELLECT-4 release describes a model trained for a recursive harness. Prime Agent is the interactive harness, nano-rlm is its training-oriented counterpart, verifiers supplies evaluation environments and graders, and prime-rl orchestrates training and evaluation. The release describes 284B total and 13B active parameters. This pilot has no INTELLECT-4 weights or training dependency. [Release](https://www.primeintellect.ai/blog/intellect-4) · [Technical report](https://www.primeintellect.ai/papers/intellect-4.pdf) · [Model card](https://huggingface.co/PrimeIntellect/INTELLECT-4)

| Concern | Upstream implementation inspected | Existing Vera and PAN Commons | Pilot decision |
| --- | --- | --- | --- |
| Persistent execution and recursive delegation | Prime Agent has daemon-owned sessions, a persistent Python kernel and subagents. Session persistence and repair code handle a different lifecycle from keeping a daemon alive across terminal detach. nano-rlm keeps a live kernel through repeated ACP prompts and explicitly omits process-death session loading. | The local Vera research-room README describes session-scoped state and a persisted greeting journal. Chat, disputes, pauses and its receipt chain stop at the session boundary. Commons state-handoff inventories version, gaps and objections. | Persist a typed task tree and bounded worker-call receipts across CLI processes. The trusted scheduler recursively bisects; each leaf gets an isolated evidence slice. |
| Compaction and memory | Prime Agent and nano-rlm have model-assisted context compaction. Prime Agent can carry editable prompts or memories. | Commons instructs the bench to derive summaries from receipts and retain withdrawals. The local room uses deterministic explanations with optional bounded local phrasing. | Derive a small prompt from the source pin, two records and the last verifier outcome. Keep state and receipts outside the worker. No model-generated summaries or persistent prompt edits. |
| Verifier-driven control | verifiers has separate tasks, harnesses, traces and graders. Its grading source stages evidence, supports isolated grading, and can grade a staged trace. | Vera evidence review distinguishes claims, dependencies, missing support and abstention. The local room's synthetic PAPA checks and dispute handling separate evidence and presentation. The public Phase 3A receipt preserves the failed G1 decision. | Exact fixture verifier gates leaves and aggregation. Rejected drafts remain in the receipts and cannot promote a task. The fixture excludes a supplied revoked item. Production revocation and approval remain owned by Vera. |
| Fault recovery and evaluation | Prime Agent has session log repair. verifiers has checkpoint and replay fixtures. prime-rl evaluation resumes from completed trace episodes and reruns owed work after comparing resolved configuration. | PAN already pins inputs and publishes reproducible, scoped receipts, including failed evaluations. The PAN Commons handoff records missing checkpoints. | Commit the attempt before inference and its result with the state transition. Recovery charges an interrupted call and only retries within the same pinned source, worker identity and limits. A deterministic worker and failure fixtures are the CI oracle. |
| Separation and provenance | Upstream separates model API, kernel, trace transport, renderer and grader. The operator-facing Prime Agent documentation says its kernel is not a security sandbox. | The [Lemma Vera plugin security gate](../../plugins/lemma-vera/README.md#security-gate-pan-sec-002) calls for scoped broker authorization, protected receipts and no direct host model or shell access from a plugin. [Commons handoff](../../plugins/pan-commons/skills/state-handoff/SKILL.md) prioritizes receipts. | No plugin or model-visible tool transport. A trusted CLI process alone mediates one loopback client operation. The worker produces a JSON proposal and cannot invoke tools, modify the journal, amend evidence, increase budgets or authorize a result. |

Additional PAN references include the [research gate](../../plugins/pan-commons/skills/research-gate/SKILL.md), [evidence review](../../plugins/lemma-vera/skills/evidence-review/SKILL.md), [receipt review](../../plugins/lemma-vera/skills/receipt-review/SKILL.md), and [Phase 3A G1 outcome](../../research/recovery/phase3a/G1.md). Room observations came from the local `lemma-vera-chat-bridge/README.md` architecture description. No private benchmark, transcript, archive or runtime state was used. Phase 3A G1 remains 12/30 with a required 24/30.

## Reuse and licensing decision

These Git revisions were inspected as source. No upstream code, prompts, weights, binaries, notices, or dependency locks are copied or bundled. Architectural ideas are credited below. MIT redistribution requires retaining its copyright and permission notice in copies or substantial portions. Apache-2.0 redistribution requires its license, applicable notices and attribution, identification of modified files, and applicable NOTICE handling. No installation or service account is needed for this audit.

| Component and source revision | License and material transitive issues | Decision |
| --- | --- | --- |
| [Prime Agent `6da6223c`](https://github.com/PrimeIntellect-ai/prime-agent/tree/6da6223c12b998916ad189aa66b4eb9e5ead7732) · [MIT license](https://github.com/PrimeIntellect-ai/prime-agent/blob/6da6223c12b998916ad189aa66b4eb9e5ead7732/LICENSE) | MIT, Prime Intellect Ltd. Rust workspace and Python execution have a larger runtime surface. The source has an [export assets NOTICE](https://github.com/PrimeIntellect-ai/prime-agent/blob/6da6223c12b998916ad189aa66b4eb9e5ead7732/crates/pa-core/assets/export-html/NOTICE.md) for marked (MIT) and highlight.js (BSD-3-Clause), plus a vendored crossterm license. | **Reference only.** Persistent sessions and separated execution roles. Reject executable kernels, daemons and mutable prompts for this pilot. |
| [nano-rlm `b0e934c3`](https://github.com/PrimeIntellect-ai/nano-rlm/tree/b0e934c3262c84682667293c31f4978d7bc4d51e) · [MIT license](https://github.com/PrimeIntellect-ai/nano-rlm/blob/b0e934c3262c84682667293c31f4978d7bc4d51e/LICENSE) | MIT, Prime Intellect. Runtime brings ACP, Jupyter/IPython, MCP, OpenAI SDK and scientific packages. [Runtime contract](https://github.com/PrimeIntellect-ai/nano-rlm/blob/b0e934c3262c84682667293c31f4978d7bc4d51e/docs/runtime-contract.md) describes limits, snapshot counters and process-lifetime kernel continuity. | **Adapt the pattern.** Use compact reconstruction and tree budgets. No ACP, kernel, provider credential or MCP import. |
| [verifiers `938983da`](https://github.com/PrimeIntellect-ai/verifiers/tree/938983daaeb21aa97fba48a74edc80b2c28c95bf) · [MIT license](https://github.com/PrimeIntellect-ai/verifiers/blob/938983daaeb21aa97fba48a74edc80b2c28c95bf/LICENSE) | MIT, Prime Intellect. Imports provider SDKs, sandbox/tunnel packages and multimodal renderers. The [grader implementation](https://github.com/PrimeIntellect-ai/verifiers/blob/938983daaeb21aa97fba48a74edc80b2c28c95bf/verifiers/v1/grading.py) and checkpoint tests informed the review. | **Adopt the separation.** PAN-authored fixture graders and replay receipts. No dependency. |
| [prime-rl `ae84c92d`](https://github.com/PrimeIntellect-ai/prime-rl/tree/ae84c92d64c4e56d08e7e2f25525583bda1df2ce) · [Apache-2.0 license](https://github.com/PrimeIntellect-ai/prime-rl/blob/ae84c92d64c4e56d08e7e2f25525583bda1df2ce/LICENSE) | Distributed training and inference dependencies include PyTorch and vLLM. Backend and accelerator requirements are outside this host target. No top-level NOTICE was present at this pin. [Evaluation resume implementation contract](https://github.com/PrimeIntellect-ai/prime-rl/blob/ae84c92d64c4e56d08e7e2f25525583bda1df2ce/docs/eval.md#resume) | **Reference only.** Preserve failed and interrupted attempts and match configuration on resume. Distributed training is outside scope. |
| [renderers `2e3f7a40`](https://github.com/PrimeIntellect-ai/renderers/tree/2e3f7a40ce76a8ed0a9a1665b075a611242d2ab9) · [Apache-2.0 license](https://github.com/PrimeIntellect-ai/renderers/blob/2e3f7a40ce76a8ed0a9a1665b075a611242d2ab9/LICENSE) | Token-level rendering expects a tokenizer. Optional Transformers and multimodal dependencies are unnecessary across the existing Ollama JSON boundary. No top-level NOTICE was present at this pin. | **Reject direct integration.** Keep the model server responsible for tokenization and chat templates. |

The optional worker calls an already installed Ollama 0.40.17 service and checked its installed model digest. This is an HTTP integration. No Ollama code or model distributions are included. [Ollama structured output API](https://docs.ollama.com/capabilities/structured-outputs)

## Local prototype

One root task spans eight synthetic records. Binary splits give four workers two records each. A worker returns a count and ordered evidence IDs. The harness checks membership, completeness, order and count against the pinned source. An accepted root records four eligible references: `item-01`, `item-04`, `item-06`, `item-07`.

```text
operator → SQLite checkpoint → bounded scheduler → worker proposal
                ↑                      ↓                 ↓
        append-only receipts ← state transition ← exact verifier
```

The run database stores the source ID and fingerprint, worker ID, limits, task spans, per-task attempts, and in-flight call. The journal stores operation name, logical call ID, prior verifier outcome, scoped inputs, proposal and acceptance or failure. It assigns deterministic sequence order. Resume checks the configuration, journal completeness, source identity and accepted evidence. A second process cannot take the same run lease while the first is active. Each lost call remains charged. An interrupted request may already have reached Ollama. The next permitted attempt has a new logical call ID.

Limits are two children per node, depth 2 by default (hard maximum 3), at most 15 task records, two attempts per leaf by default (maximum 3), eight calls per run by default (maximum 12), 55 receipts, and at most 64 scheduler steps per CLI invocation. All workers run serially. Worker proposals are capped at 2,048 JSON bytes. The Ollama client restricts model size to 5 GB by its local metadata, requests 2,048 context tokens and 96 generated tokens, caps HTTP replies at 256 KiB and uses a 30-second socket timeout. The timeout is per socket operation and does not guarantee server-side cancellation. The worker gets two synthetic rows and structured control fields over the fixed IPv4 loopback endpoint. These limits suit initial trials on the Ryzen 5 5600X, RX 6600 8 GB and 48 GB RAM. GPU placement and capacity were not measured.

## Replay contract pins (review finding F1, historical v2)

The current harness uses v3 checkpoints after the [001B hardening](../vera_rlm_001b/README.md#hardening-after-diablos-audit). The v1 and v2 live receipts below retain their original provenance.

The `pan.vera-rlm-001/v2` checkpoint separates four kinds of identity.

| Field | Meaning |
| --- | --- |
| `source`, `source_pin` | The fixture ID and SHA-256 of the ordered source records. The fingerprint is identical to v1. |
| `worker_identity` | The worker name and, for Ollama, the model tag and daemon-reported installed digest. |
| `worker_contract_pin` | SHA-256 of the canonical worker manifest. For Ollama this binds the exact system prompt, schema, decoding options, stream and think flags, loopback request, transport limits, explicit protocol version, and normalized `workers.py` implementation. The request and manifest share their chat settings. The fixture worker also has its own protocol and implementation pin. |
| `verifier_contract_pin` | SHA-256 of the replay protocol and the normalized implementation digests for the CLI, contract serialization, scheduler and exact verifier. The fixture contents are outside this digest. |

Pins use exact UTF-8 bytes of key-sorted compact JSON. Implementation files use UTF-8 with normalized line endings, independent of checkout location. A separate `config_pin` binds these fields, the checkpoint schema and saved limits as one configuration. The initialization receipt preserves the full configuration and each receipt carries its configuration pin. A verifier or saved-configuration mismatch blocks load. An active continuation also checks the current worker contract and identity before scheduling a step. A per-invocation step slice can still change. Depth, attempts and calls are set at initialization.

A v1 checkpoint lacks the required contract pins and cannot be opened by the v2 harness. Start a fresh run for new semantics. [The original v1 live receipts](live_receipts.json) are preserved byte-for-byte as historical evidence. The [v2 live receipts](live_receipts_v2.json) come from a separate run using the same source and installed model, with the new pins recorded at initialization.

## Reproduce

From the repository root with Python 3.11 or later. Use fresh local database filenames. The `.lease` sidecar belongs beside the run database. These files contain only the synthetic fixture for this pilot.

```sh
python -B -m unittest tests.test_vera_rlm_001 -v
python -B -m experiments.vera_rlm_001 init fixture.sqlite
python -B -m experiments.vera_rlm_001 run fixture.sqlite --steps 3
python -B -m experiments.vera_rlm_001 run fixture.sqlite
python -B -m experiments.vera_rlm_001 status fixture.sqlite
python -B -m experiments.vera_rlm_001 receipts fixture.sqlite
```

Supply the same already installed local model tag at initialization and continuation. The adapter asks the local daemon to identify the installed artifact before worker calls. Its digest is a pin of what the daemon reports, not independent attestation for each generation. The offline suite needs neither Ollama nor model weights.

```sh
python -B -m experiments.vera_rlm_001 init live.sqlite --model qwen3.5:2b-q4_K_M
python -B -m experiments.vera_rlm_001 run live.sqlite --model qwen3.5:2b-q4_K_M --steps 3
python -B -m experiments.vera_rlm_001 run live.sqlite --model qwen3.5:2b-q4_K_M
python -B -m experiments.vera_rlm_001 receipts live.sqlite
```

A custom worker implements `identity: str` and `propose(context)` in `harness.Worker`. It returns a proposal and does not change checkpoint or verifier state. Supply a stable `contract_pin` that changes with prompt, decoding or implementation semantics. Keep the worker identity tied to the model artifact.

## Observations and next gate

Windows/Python 3.14.7 passed all 18 deterministic tests. These cover recursion, compact scope, rejected and failed workers, retry exhaustion, wrong or oversized evidence, checkpoint/receipt corruption, graceful and abrupt interruption with resume, depth and call limits, the single-run lease, and mocked Ollama bounds. The first run exposed two Windows file-handle cleanup errors in the fault fixtures. Explicitly closing their mutation connections resolved both. The four F1 tests reopen a real checkpoint under changed contracts or configuration. They cover changed prompt, schema, decoding settings and protocol with the same Ollama identity, verifier drift before worker invocation, changed limits with a recalculated checkpoint fingerprint, and fail-closed handling of v1.

Ollama 0.40.17 completed a real local run with the installed `qwen3.5:2b-q4_K_M`, digest `1e2d21a4f03ab9e4a9c1976a4b7e88f21de61d65f2c5485d8fde8942be73f1e7`. The first CLI process stopped after one accepted leaf. A fresh process reopened the database and reached the expected root result after four total calls. All four leaf proposals passed on their first attempt. [Historical v1 synthetic receipts](live_receipts.json). A fresh v2 run on the same model again resumed after one call and passed after four total calls. Its 15 receipts carry the new configuration pin. [Observed v2 synthetic receipts](live_receipts_v2.json).

The fixture demonstrates orchestration and local inference on a small exact task. It does not measure open-ended research quality, prove model determinism, provide tamper-resistant signatures, or implement live Vera revocation. A trusted local operator owns the SQLite files. The next narrowly scoped gate is to project one sanitized existing Vera evidence receipt into this worker envelope using a read-only adapter, then independently test a stale or revoked dependency through interruption and replay before proposing any live connection.
