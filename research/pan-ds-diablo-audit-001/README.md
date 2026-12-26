# PAN-DS-DIABLO-AUDIT-001: independent adversarial audit

**PROPOSED. DO NOT MERGE without Lucas's authorization.** No merge, publication or certification is authorized by this filing.

Audited: PR #354 at frozen head `63add203324976248036a65ba1a17fd1dcbcbc79`. That branch is not modified; no Codex file is rewritten here.
Issues: #351, #352, #353. Upstream: gbdl/ds-frontier `17e778f1a80e3e3f0ec495c77283360f00e2feb4`.

## Verdicts

| Question | Verdict |
| --- | --- |
| Replay: numbers | **PASS** |
| Replay: independence and evidence provenance | **PARTIAL** |
| Kinetic derivation | **PARTIAL** |
| Fixed-shear restriction in the metric-only ten-field model | **FAIL** |
| Physical consistency of the compactification | **BLOCKED** |

PAN-DS-001 remains **PARTIAL**. Matched physical integration remains **BLOCKED**.

The original raw energy FAIL (five cases) stands as recorded. The compensated PASS does not replace it.

## Contents

| Path | What it is |
| --- | --- |
| `PAN-DS-Diablo-audit.md` | Full report (provenance limitations in 4.3, counterexample in 7, deviations and stalled runs in 9) |
| `PAN-DS-Diablo-audit-receipts.zip` | The delivered package, byte for byte. SHA-256 `d3fbd987d6ab6d94e8d5f70d80d6de90f761348852ea7f202b06e67ee34bfce3` |
| `receipts/` | The same ZIP, extracted for review |
| `supplementary/` | Replay arrays and rerun outputs left out of the ZIP, with their own SHA256SUMS. **Not part of the ZIP that Val verified.** |

Val reported 48/48 main and 11/11 freeze entries matching on the ZIP (relayed by Lucas; not re-witnessed here).

## Notes on the record
- The report says nothing was pushed or commented. That was true when it was written; this filing came afterwards on Lucas's request.
- `receipts/out/07a_attempt2_stalled.log` is empty: that run stalled before printing anything. `07a_attempt1_stalled.log` holds the earlier warning output.
