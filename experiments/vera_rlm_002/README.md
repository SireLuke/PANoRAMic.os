# VERA-RLM-002 · Local engineering pilot

## Baseline

Main was `fa314f6334ccec600948a3d0ee4f4f6143221634` when this isolated branch started. VERA-RLM-001 remained on open [draft PR #340](https://github.com/SireLuke/PANoRAMic.os/pull/340) at `1e4f67b701882cbdb5be600b9403190d1fa634f2`. I matched the local worktree to that head, reran the combined 37 tests, verified both archived replay chains, and checked the [hosted run](https://github.com/SireLuke/PANoRAMic.os/actions/runs/50526190302). All passed. The [independent-review request](https://github.com/SireLuke/PANoRAMic.os/pull/340#issuecomment-7875248235) is open for the post-Diablo hardening. This pilot branches from main and does not depend on merging #340. It carries over the separately verified evidence, single-run lease, charged interruption, and review gate patterns. It does not extend Vera's live authority.

## One authorized engineering task

The worker proposes five local Markdown links in one sentence of the existing PAN Commons README. The origin is pinned to the main revision, the input README fingerprint, and the exact five linked files. The fixed capability set permits reading those six local files. The input root is operator-selected, and file resolution must stay inside it. Only public labels and the relative target inventory go to the model.

The model returns a JSON mapping of skill names to paths. The runner accepts only the authorized mapping and compiles a single isolated patch. It uses SQLite receipts for inspect, plan, model attempt, patch, test, verification, and approval request. The model receives no execution or filesystem interface. The sole test invocation is a fixed Python command with an isolated interpreter and a ten-second timeout. The checker independently reconstructs the allowed diff, checks the Git-origin inputs, tests and receipt linkage, and checks that approval remains pending. The [candidate patch](evidence/commons-skill-links.patch) is a review artifact. The pilot leaves the original README untouched.

The ledger lives at an operator-selected SQLite path outside the approved checkout. It stores bounded receipts with predecessor hashes and takes a process-owned lease. A restarted runner closes an unfinished attempt as interrupted, charges it, and can retry within the two-attempt limit. Tests inject an interrupted call, two lost calls, an out-of-scope proposal, a changed model contract, and journal corruption. The runner accepts no caller-supplied test commands and contains no account, credential, network proxy, repository write-back, or merge operation. Loopback Ollama and the local operator remain trusted. Journal hashes can expose inconsistency and carry no external authenticity guarantee.

## Local compute and observed trials

Observed Windows inventory was Ryzen 5 5600X, Radeon RX 6600, 51,461,881,856 bytes of system RAM and Ollama 0.40.17. Ollama reported the installed 1.9 GB Qwen 2B and 2.5 GB Phi mini artifacts. The adapter uses these two local tags, a serialized one-worker schedule, 2,048 context tokens, up to 256 generated tokens, a 64 KiB response cap, and a 30-second socket inactivity timeout. GPU residency, peak memory, energy and model quality outside this fixture were unmeasured.

The first revision used an ordered path array. Both proposals failed closed and produced no patch. A diagnostic rerun observed Qwen omitting the `skills/` segment and Phi returning the paths in inventory order. The second revision used explicit label keys and an enum of approved relative paths. The target edit stayed fixed. Prompt, schema and response representation changed together, so the observations do not isolate the effect of named fields.

| Interface | Model | Outcome | Proposal wall time | Prompt / output tokens |
| --- | --- | --- | ---: | ---: |
| Ordered array | Qwen 2B | Proposal rejected | 10,068 ms | 140 / 54 |
| Ordered array | Phi mini | Proposal rejected | 16,595 ms | 131 / 71 |
| Named map | Qwen 2B | Verified patch, pending review | 6,784 ms | 148 / 76 |
| Named map | Phi mini | Verified patch, pending review | 13,250 ms | 139 / 99 |

These are one-shot observations per model and interface. Model order and warmup were uncontrolled. The runs establish successful proposals on this fixture. Benchmark or review a new task before widening responsibilities. Preserve the failed traces and treat interface improvements as explicit reviewed revisions.

- [Initial Qwen receipt](evidence/initial-qwen.json) · [Initial Phi receipt](evidence/initial-phi.json)
- [Verified Qwen receipt and micro-signature](evidence/qwen.json) · [Verified Phi receipt and micro-signature](evidence/phi.json)

Both successful runs produced patch SHA-256 `39c583850a3cf9367a8bfdcf924a1a316386fa886a526e401efe42035b0a8715`. The test subprocess checked the single allowed sentence and all five relative links. The independent checker reproduced both results without Ollama. Human approval and independent human review of this experiment remain pending.

## Reproduce

First run the offline suite and verify the two archived receipts from a checkout with the pinned Commons files. The archive includes tests and proposal receipts, so reproduction of the patch does not require resampling a model.

```sh
python -B -m unittest tests.test_vera_rlm_002 -v
python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/qwen.json
python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/phi.json
git apply --check --cached experiments/vera_rlm_002/evidence/commons-skill-links.patch
```

For a new live run, replace `PATH_OUTSIDE_CHECKOUT.sqlite` with a fresh ledger path outside the approved repo. The two model tags must already be available on local Ollama. Use the same tag and ledger to resume.

```sh
python -B -m experiments.vera_rlm_002 --repo . --ledger PATH_OUTSIDE_CHECKOUT.sqlite --model qwen3.5:2b-q4_K_M > live-receipt.json
python -I -B experiments/vera_rlm_002/checker.py --repo . --verify live-receipt.json
```

[VERA-SCOPE-001 proposed governance](VERA_SCOPE_001.md) · [Proposed micro-signature schema](micro_signature.schema.json) · [Deferred PAN-PCE-001 and PAN-CEA-001 backlog](RESEARCH_BACKLOG.md)

See [VERA-RLM-003 audit closure](AUDIT_CLOSURE.md) for the new redacted receipt format, reconciliation of #340, and cache inventory.
