# PAN-JANUS-MIRROR-002 — Extension Replay (Supplement)

**Verdict: PASS.** Val's extended symbolic calculations reproduce exactly.
**Replayed by:** Cosmo, Dec 30, 2026 ~21:47 CST, on Lucas's go-ahead.
**Package:** `extend.py`, `README-supplement.md`, `results-extended.json`, `SHA256SUMS` as uploaded by Lucas (copies in `scratch/`; originals in `workspace/user/files/` untouched).

## How it was run

Same environment as the base replay: fresh venv, Python 3.12.3, SymPy 1.14.0 (the version the supplement pins). Command: `python extend.py`, stdout captured to `cosmo-extend-stdout.json`. Runtime 11.2 s.

## Results

| Check | Result |
|---|---|
| Script exit code | 0 — every internal `check()` assertion passed |
| Stdout vs archived `results-extended.json` | **Byte-identical** |
| Semantic JSON comparison | Match on all fields |
| Package hashes vs `SHA256SUMS` | All three match |

## What the exit-0 run establishes

- Kernel invariance under an even shift: K(y) == K(a·z + b·z³ + f·z⁵) — the even part (c, d, e) drops out of the kernel exactly.
- W03 = 1/(2a·u²v²w²) and W11 = 1/(16a·w⁴) − b/(16a²·w²), re-verified; f is absent from W03, W11, and W04.
- ΔW12 = −5f/(32a³·w²u²); for y = z vs y = z + z⁵ this is −5/(32w²u²), the boxed difference.
- W21 at (a=1, b=0, f=0) = 105/(1024·w¹⁰), the Airy value.
- Recovery: the three observables (A, D, C) recover (a, b, f) exactly.
- Grid: base classes 20 × 625; extended classes 100 × 125; regular total 12,500 — the odd component is fully recovered, the even component (c, d, e) remains one 125-fold ambiguity per class.
- All five forms are symmetric under permutation of their external variables (checked in-script).

## Scope (what the run does not establish)

- The general induction — that every stable W(g,n) is unchanged when a regular function of x is added to y — is written prose in the supplement, not something the code computes. The code verifies W03, W11, W04, W12, W21 and the recovery; the induction step is Val's argument, read and found coherent, pending independent review of the supplement. That is why the designation stays PASS WITH SCOPE.
- The run verifies the local sphere model. It does not verify the Fang–Liu–Yu–Zong paper connection (verified separately by reading the paper), any physical claim, or priority.
- No GitHub push, certification, or novelty claim follows from this replay.

## Provenance note

The supplement quotes the SHA-256 of Cosmo's original replay report (`27e84486…`); verified firsthand to match the filed report byte for byte. Val's statement that Cosmo's original report remains untouched is confirmed on both sides: the filed report is unchanged, and she holds the identical hash.

## Files

- `scratch/extend.py`, `scratch/README-supplement.md`, `scratch/results-extended.json`, `scratch/SHA256SUMS` — copies of the uploaded supplement.
- `scratch/venv-mirror002/` — the replay environment (SymPy 1.14.0, shared with the base replay).
- `scratch/cosmo-extend-stdout.json` — the replay output, byte-identical to the archived results.
- `scratch/cosmo-extend-stderr.txt` — empty.
