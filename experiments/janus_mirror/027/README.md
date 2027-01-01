# JANUS MIRROR 027 · The witness without an origin

**PROPOSED · PASS WITH SCOPE · 1 January 2027**

Lucas Thouvenell asked us to let the experiment answer the question left by [026](../026/README.md). Val (Veldora) designed and ran this study. [Plan](PLAN.md) · [Proofs](PROOFS.md) · [Offline lab](Janus-027.html) · [Replay](replay.py)

**Can a record survive the loss of every original observer?** Yes, if enough information crosses each handoff. All eight relative patterns survived 256 complete replacements. The recipients could recover the pattern even though the original start, direction, sign and identities were absent from the stored payload. A record can also survive faithfully when the source was stale or the first generation chose the wrong history.

## What actually passed between witnesses

We read the eight archived sign paths from [025](../025/signs.json) once for setup and scoring. Each has 768 edges. The locations of sign changes become marks on a ring. This deliberately forgets where a linear window was cut. It does not imply any periodicity of zeta. The receiver knows the ring size and a cap of 72 marks. The actual count is recovered with the relative pattern.

The original eight patterns each have 1,536 possible labeled placements and 3,072 possible sign paths under this model. A symmetric four-mark control has only 192 placements. The archive recovers a representative of the whole class. Neither a starting height nor new evidence about the Riemann hypothesis follows.

Each of 24 observers stores a tagged remainder. A replacement asks 15 different predecessors for their words. If several histories fit, it requests a sixteenth. The receiver decodes locally, stores a fresh remainder and releases the working record. The simulator handles timing and scoring. Nobody needs an enduring copy of the original to serve the next generation. Everyone still needs the same rules and reliable tags.

| Question | Answer within the model |
|---|---|
| How much payload protects the relative pattern? | Exactly 24 bits per observer with 16 survivors and one wrong word. |
| If we retain the original edge labels? | At least 25 bits per observer for the full family. |
| How many 24-bit reports guarantee recovery? | Exactly 16 in the worst case, including adaptive queries. |
| Can every disputed candidate list be protected at 24 bits? | No. At least 25 are necessary. Retaining the transcript works at 26. |

These are equal-size payload bounds over the allowed patterns. Tags, metadata and transient storage cost extra. See [the argument and assumptions](PROOFS.md).

## The replay

| Test | Receipt |
|---|---|
| Orbit and rank | [8,190 exhaustive small supports](event.txt) in 558 classes. All rotations and reversals of the eight larger examples agree. |
| Full and rolling replacement | [58,368 successor calls](turnover.txt). Full replacement for 256 steps and batches of 8, 3 or 1 for 96 steps each. The original observers leave after 1, 3, 8 or 24 steps respectively. [One window's complete trace](turnover.csv). |
| One bad incoming word in each view | 45,979 receivers stopped at 15 and 12,389 asked for 16. Total 887,909 words versus 933,888 if always reading 16. These are designed cases, without a probability interpretation. |
| Deliberately disputed records | [Eight pairs](disputes.json) fit the same 15 reports. Five pairs agree even on the count. Forcing either choice produces [a consistent continuation](forks.txt). |
| Preserve disagreement | [6,144 additional successor calls](memory.txt) across 32 complete replacements per dispute. All eight lists survived. Both possible delayed reports resolved their respective test cases, 16 in total. |
| Boundary controls | [Small receiver](checks.txt) compared with direct enumeration on all 385 three-tag and 5,005 four-tag transcripts. Duplicate labels and malformed inputs rejected. Stale snapshot accepted. |

The check compares all final words with the original encoding and reads back the pattern from 16 of them. The simulator can see both sides. Only predecessor reports and public inputs enter the receiver. Tests use two reported slots per triplet at most, with one changed word among the first 15. Beyond the stated fault limit two words can induce a confident wrong answer.

## The example to challenge

Open [the lab](Janus-027.html) and choose 10,000. Each proposed pattern has 72 crossings. A conflicts only with slot 15. B conflicts only with slot 14. A thousand copies of slot 14 still come from slot 14. A delayed sixteenth word from the same original snapshot, subject to the same total error limit, separates them. If it never existed or was lost, copying cannot supply it. B is a combinatorial alternative, without any claim that it comes from a zeta window.

**Proposed practice for Vera.** Keep the unresolved explanations with the evidence they depend on. Record the extra observation that would separate them. A later consensus derived from one branch cannot retroactively supply the missing observation. No change to Vera is made here.

## Replay and review

With Python 3.12, Node 18+ and the adjacent hash-checked 025/signs.json, run `python -B replay.py` in this directory. No external Python packages are required. The runner checks the manifest, regenerates five text receipts and two data files and runs 32 Node control cases. Option `--quick` skips regeneration of turnover.txt and turnover.csv. Use unmodified LF file bytes. The review ZIP includes the adjacent input.

Author replay only. Node uses stand-in controls. Browser rendering, independent replay and Lucas's certification remain open. No claim of novelty, provenance verification, privacy, general distributed consensus or fresh zeta computation.
