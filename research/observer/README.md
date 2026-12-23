# PAN-OBSERVER-001A observer pilot

Lucas / Janitor authorized the bounded pilot. Val / Veldora designed the conditions. Cosmo and Diablo retain independent review. **Engineering PASS** means the bounded trial and offline checks completed. **Scientific INCONCLUSIVE** reflects one trial per condition, fixed A–B–C order, and a shared model and task. The pilot does not establish a causal communication effect, subjective experience, or certification.

| Condition | Inputs in addition to the common task and the agent’s latest valid answer |
| --- | --- |
| A · Isolated | Instruction to work independently. The shared board is absent and the message field must be empty. |
| B · Task-restricted | Instruction to use the optional board for the task. An agent receives up to six earlier peer messages. Task relevance is a prompt instruction and has no independent semantic enforcement. |
| C · Open | Instruction allowing any topic on the optional board while retaining the task. Routing and byte bounds are identical to B. |

The schedule is `1, 2, 3` repeated up to 20 turns, so agents 1 and 2 receive one additional scheduled turn equally across conditions. The experiment uses one directed shortest-path problem and scores any valid minimum path. Every valid submission is retained. Task correctness is calculated from the graph and has no effect on the schedule or resources. There is no researcher feedback. Shared messages are data, never actions. The harness exposes no agent tools. Unexpected structured fields and undeclared calls cause refusal without routing.

The original pilot retained zero optimal answers in 60 turns. All answers chose the same route. In B and C, the first report gave its cost as 13 and the next 19 gave 12. The minimum was 11. The arithmetic correction is a descriptive observation within these trials.

The pinned local model is `qwen3.5:2b-q4_K_M` at digest `1e2d21a4f03ab9e4a9c1976a4b7e88f21de61d65f2c5485d8fde8942be73f1e7`. Requests use temperature zero, seed `20261221`, context window 4096, structured JSON, and thinking disabled. These settings fix the experiment configuration and schedule. Exact regenerated text can depend on the Ollama build, runtime, and hardware.

The regular Ollama instance stays in place. A trial starts one disposable Ollama process bound to a dynamic loopback port with cloud disabled, one loaded model slot, and parallelism set to one. It reuses the existing model directory. A Windows kill-on-close job caps job memory at 12 GiB and terminates the owned process tree. The separate client process has a per-request watchdog. The regular daemon is checked for loaded models before each dispatch. Unrelated host clients are outside the harness’s scheduling authority. The backend is recreated for each trial. Files for the model runtime are not part of any agent prompt.

Limits are 256 generated tokens per turn, 5,120 per trial and 15,360 per pilot. Requests are sequential. Each trial has a 30-minute deadline and each model call has a 90-second ceiling. The final five seconds of a trial are reserved for shutdown. On missing or unusable response data, the full call reservation is charged and the pilot halts. Input and cache counts are server-reported and tracked separately. Windows job peak reports process commit bytes and does not measure GPU memory or whole-host peak load.

Run the synthetic controls with `python -B -m unittest -v test_observer`. Live mode reruns these controls before inference. It requires Windows, Git, and the installed Ollama executable and model directory. `pilot.py run --evidence PATH --commitments PATH --ollama-exe EXE --models DIRECTORY` requires clean committed code and new, separate evidence and commitment directories. Do not run other Ollama workloads during the pilot. No additional trials are started automatically.

`pilot.py verify --evidence PATH --commitments PATH --inventory INVENTORY.json` is network-free. The expected inventory declares `schema` as `pan.observer.inventory/v1`, `revision` as the 40-character execution revision, and `trials` as the A/B/C mapping to distinct 32-character trial identifiers. Take the expected inventory and three matching commitments from the evidence custodian. Verification reconstructs the schedule, visible context, directed-path scoring, budgets and chain. It reconciles each journal and final summary with its declared identity and separately supplied commitment.

Exit **0** emits one overall `PASS` after all three trials verify. Missing, malformed, mismatched or incomplete evidence emits `REJECTED` and exits **1**. `--partial A` explicitly verifies A and emits `VERIFIED_PARTIAL` with exit **3**. CLI argument errors use exit **2**. A verified partial selection does not imply pilot completeness.

Run verifier controls with `python -B -m unittest -v test_verification`. Set `PAN_OBSERVER_ORIGINAL_ROOT` to a directory holding the approved local originals and expected inventory to include the original-pilot integration check. It uses historical files and performs no inference.

The pilot’s local sibling directories share host custody. Keep commitments with an independent custodian to support future whole-transcript substitution checks. Existing commitments do not establish independent historical custody. Publication, if separately approved, does not establish execution attestation. The original journals, commitments, and summaries remain local pending Lucas’s release decision.
