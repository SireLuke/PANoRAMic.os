# PAN-JANUS-MIRROR-002 — Independent Replay

**Verdict: PASS.** Val's reported run reproduces exactly.
**Replayed by:** Cosmo, Dec 30, 2026 ~21:31 CST, on Lucas's go-ahead.
**Package:** `check.py`, `README.md`, `results.json` as uploaded by Lucas (copies in `scratch/`; originals in `workspace/user/files/` untouched).

## How it was run

Fresh venv, Python 3.12.3, SymPy 1.14.0 (the version the README pins; the machine's system SymPy is 1.12, so a fresh venv was used rather than trusting the near-enough version). Command: `python check.py`, stdout captured to `cosmo-run-stdout.json`.

## Results

| Check | Result |
|---|---|
| Script exit code | 0 — every internal `require()` assertion passed |
| Stdout vs archived `results.json` | **Byte-identical** |
| Semantic JSON comparison | Match on all fields |

## What the exit-0 run establishes

Each `require()` in the script is a machine-checked claim:

- The even/odd split identities: E + zO = y, E − zO = y(−z), O = a + bz² + fz⁴.
- The kernel formula: (mirror(primitive) − primitive) / (2(y − mirror(y))·2z) = −1/(4z·O·(w² − z²)).
- W03 residue = 1/(2a·u²v²w²); W11 residue = 1/(16a·w⁴) − b/(16a²·w²).
- Neither output contains c, d, e, or f — the information loss is exact, not numerical.
- Coefficient extraction from the two outputs recovers a and b.
- Enumeration: 15,625 coefficient tuples round-trip; distinct counts [125, 125, 15625, 25] for even / odd / joint / first-two-odd.
- Singular control y = z³: direct formal residue 1/(16w⁶), as stated.

## Scope (what the run does not establish)

- The "stronger conditional deduction" in the README — that adding any regular function of x to y leaves every stable W(g,n) unchanged — is Val's proof sketch by induction, not something the script computes. The script verifies the base cases (W03, W11) and the counting; the induction step is her mathematical argument, read and found coherent, not machine-checked. That is why the designation stays PASS WITH SCOPE rather than unconditional PASS.
- The script verifies the local sphere model (x = z², B = du dv/(u−v)²). It does not verify the connection to the Fang–Liu–Yu–Zong paper; that connection was verified separately by reading the paper (75 pages, coordinate passage on PDF page 32, recursion with paired points and the Φ(p) − Φ(p̄) difference).
- No physical validation, novelty claim, or GitHub push follows from this replay.

## Files

- `scratch/check.py`, `scratch/README.md`, `scratch/results.json` — copies of the uploaded package.
- `scratch/venv-mirror002/` — the replay environment (SymPy 1.14.0).
- `scratch/cosmo-run-stdout.json` — the replay output, byte-identical to the archived results.
- `scratch/cosmo-run-stderr.txt` — empty.
