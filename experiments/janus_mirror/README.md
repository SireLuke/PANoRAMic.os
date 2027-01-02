# PAN-JANUS-MIRROR · Observer experiments

**Research drafts · PASS WITH SCOPE · 31 December 2026**

| Study | Main question | Offline lab |
|---|---|---|
| [004](004/README.md) | Where does an uncertain measurement separate the most inputs? | [Placement](004/Janus-004.html) |
| [005](005/README.md) | When does a third observer resolve an ambiguity? | [Three witnesses](005/Janus-005.html) |
| [006](006/README.md) | Which features of a moving pulse survive a fold? | [One soliton](006/Janus-006.html) |
| [007](007/README.md) | Can a folded history identify an interaction? | [KdV and 2D flow](007/Janus-007.html) |
| [008](008/README.md) | Can an observer distinguish hidden energy from unresolved motion? | [Energy transfer](008/Janus-008.html) |
| [009](009/README.md) | When do time or three mirrors resolve a hidden flow? | [Temporal witness](009/Janus-009.html) |
| [010](010/README.md) | Which view should the observer take next? | [Three mirrors](010/Janus-010.html) |
| [011](011/README.md) | Can triplets recover a directional signal? | [The second look](011/Janus-011.html) |
| [012](012/README.md) | How far does a conclusion survive recursion? | [Depth and dissent](012/Janus-012.html) |
| [013](013/README.md) | Can two nonlinear fronts separate inside a horizon? | [Interior field](013/Janus-013.html) |
| [014](014/README.md) | How long does a falling shell stay localized? | [The falling breather](014/Janus-014.html) |
| [015](015/README.md) | When would a second receiver help? | [Two ticks](015/Janus-015.html) |
| [016](016/README.md) | Can silence distinguish delay from loss? | [The quantum hallway](016/Janus-016.html) |
| [017](017/README.md) | Can we recover order when clocks miss a tick? | [The missing tick](017/Janus-017.html) |
| [018](018/README.md) | Which timing relationships survive without a trusted clock? | [The observer’s anchor](018/Janus-018.html) |
| [019](019/README.md) | Which distinctions survive receiver drift? | [The vanishing difference](019/Janus-019.html) |
| [020](020/README.md) | Can clocks reject their own reference? | [The untrustworthy anchor](020/Janus-020.html) |
| [021](021/README.md) | What would distinguish a lone observation from a fault? | [The dissenting observer](021/Janus-021.html) |
| [022](022/README.md) | Can a mirror observe its own reversal and ask for another reading? | [The observing mirror](022/Janus-022.html) |
| [023](023/README.md) | Which disagreement should the mirror revisit? | [Choose the next reading](023/Janus-023.html) |
| [024](024/README.md) | How does observer spacing change which sign crossings survive? | [Explore the critical line](024/Janus-024.html) |
| [025](025/README.md) | When can a relative-sign observer certify a window is complete? | [Stop and recover the map](025/Janus-025.html) |
| [026](026/README.md) | Can a group recover a map that no member can determine alone? | [The distributed witness](026/Janus-026.html) |
| [027](027/README.md) | What survives when the last original witness disappears? | [The witness without an origin](027/Janus-027.html) |
| [028](028/README.md) | Can descendants correct a mistake everyone inherited? | [The inheritance of error](028/Janus-028.html) |
| [029](029/README.md) | Can an observer discover an omitted answer? | [Unknown²](029/Janus-029.html) |
| [030](030/README.md) | Can an observer learn a missing variable and redesign its sensor? | [Unknown³](030/Janus-030.html) |
| [031](031/README.md) | Can an observer measure the disturbance it causes? | [The untrustworthy mirror](031/Janus-031.html) |
| [032](032/README.md) | Can observers translate models learned in different languages? | [Two languages, one experiment](032/Janus-032.html) |
| [033](033/README.md) | What can observers of different systems share? | [The observer’s reality](033/Janus-033.html) |
| [034](034/README.md) | Can an observer measure its own blind spots? | [The observer’s blind spot](034/Janus-034.html) |
| [035](035/README.md) | Can observers recover a forgotten question from causal reports? | [The forgotten question](035/Janus-035.html) |
| [036](036/README.md) | What survives overlap and recursive observation? | [The fractured diamond](036/Janus-036.html) |
| [037](037/README.md) | Can observers detect a faulty anchor or shared drift? | [The lying anchor](037/Janus-037.html) |

[Conditional Certainty 001](006/CERTAINTY-001.md) records the agreed designation. Its identification criterion depends on the model, error bounds and question being asked.

[The Yearning Mirror](018/YEARNING-MIRROR.md) and its [Vera foundations companion](018/VERA-FOUNDATIONS.md) are filed as proposals. See the [crossover study](018/CROSSOVER.md) and [response to the 017 review](018/AUDIT-017.md).

### Replay the extensions

Use an isolated Python 3.12 environment with Node 18+ on PATH. From this directory run the following commands. The root replay covers 002 and 003 only. Open each downloaded HTML file locally for the interactive view.

```sh
python -m pip install -r 007/requirements.txt
python -B 004/replay.py
python -B 005/replay.py
python -B 006/replay.py
python -B 007/replay.py
python -B 008/replay.py
OPENBLAS_NUM_THREADS=1 python -B 009/replay.py | diff - 009/receipt.txt
node 009/test-demo.cjs
python -B 010/replay.py | diff - 010/receipt.txt
node 010/test-demo.cjs
python -B 018/replay.py
python -B 019/replay.py
python -B 020/replay.py
python -B 021/replay.py
python -B 022/replay.py
python -B 023/replay.py
python -B 024/replay.py
python -B 025/replay.py
python -B 026/replay.py
python -B 027/replay.py
python -B 028/replay.py
python -B 029/replay.py
python -B 030/replay.py
python -B 031/replay.py
python -B 032/replay.py
python -B 033/replay.py
python -B 034/replay.py
python -B 035/replay.py
python -B 036/replay.py
python -B 037/replay.py
```

The archived study files are unpacked unchanged. Each subdirectory includes its original SHA256SUMS. Stand-in JavaScript controls test logic only. No independent Commons review of these extensions, physical validation or certification is implied.

## PAN-JANUS-MIRROR-002 and 003

**Proposed · PASS WITH SCOPE · 30 December 2026**  
Lucas Thouvenell posed the Two-Face / Fold question. Val prepared the calculations, Cosmo replayed them, and Gobiru's bounded-error work informed the interpretation. Certification remains with Lucas. Related work is in [PR #357](https://github.com/SireLuke/PANoRAMic.os/pull/357).

## What can the observer recover?

Consider a polynomial of degree at most five with nonzero linear coefficient, in a fixed coordinate with x = z². Swapping z and −z preserves the even part and negates the odd part. On the test grid each coefficient takes one of five integer values from −2 to 2. There are 12,500 regular inputs.

| Observations | Distinct exact outputs on the grid | Evidence |
|---|---:|---|
| W03 and W11 | 20 | [002 base](002/base/README.md) |
| Include W12 | 100 | [002 supplement](002/supplement/README.md) |
| Also measure the branch average at t = 1/2 | 2,900 | [003](003/README.md) |
| Instead add the branch average at t = 1/5 to the odd readings | 12,500 | [003](003/README.md) |

W12 reveals the fifth-order odd coefficient. The branch average is an additional calibrated input. One mean at 1/5 works by base-five encoding on this grid. For unrestricted real coefficients the even quadratic requires three distinct point averages.

With exact probe positions, an absolute error strictly below 1/128 in each reported coordinate guarantees unique grid recovery for either specified design (one mean at 1/5 or three at 0, 1/2 and 1). At equality two curves can fit identical data. A fixed reading can remain unique beyond a worst-case limit. See the [witness and assumptions](003/README.md#a-sharp-grid-threshold).

## Replay

Use Python 3.10+ with SymPy 1.14.0 in an isolated environment and Node.js on PATH. From the repository root run

```sh
python -m pip install sympy==1.14.0
python experiments/janus_mirror/replay.py
```

The runner verifies 16 archived files, checks the two nested manifests, compares three Python outputs to their JSON records and runs the six presets and 303 slider checks. For 003 alone, the Python check uses only the standard library. Download [the standalone lab](003/Janus-003.html) and open it locally in a browser. Try **Blind spot**, **One mean**, **Noise limit** and **No fit**.

## Record and limits

The source packages are unpacked unchanged. The original [base replay](reviews/002-replay.md), [extension replay](reviews/002-supplement-replay.md) and [003 designation note](reviews/003-designation.md) describe the state at filing. Their file aliases and workspace paths refer to the reviewers' copies. The 003 designation contains the replay summary. Its separate referenced replay report was not supplied here. Statements about GitHub status in those records predate this submission.

The all-stable induction is written in the 002 supplement. The code evaluates five forms. The continuous recovery and sharpness arguments in 003 are written proofs. The JavaScript tests use stand-in controls. A subsequent user screenshot showed a mobile rendering at t = 0.41 with one candidate for the displayed readings. This is a single visual check. No formal verification, physical validation, priority claim or general solution to the Two-Face conjecture is asserted.

| Original archive | SHA-256 |
|---|---|
| PAN-JANUS-MIRROR-002.zip | `f1b1ef843dd79d33c0b2a71d8b3aeeaa51caed250610f18def5ad7719d3bce28` |
| PAN-JANUS-MIRROR-002-Supplement.zip | `dd5b7e6f03f4cb6113e71a2aa0e8847dd46b60de9610d26178a02928cdbca9a7` |
| PAN-JANUS-MIRROR-003.zip | `4ddf6a103e17241766ffe26d5f2e98b6e5607a6cacbcbb9c19053f8f2c663118` |
