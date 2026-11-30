# PAN portfolio release-rights inventory — 2026-11-30

Status: preliminary evidence register under PAN-LIC-001 and PAN-IP-001. Not a license, legal opinion, certification, or release authorization.

## Repository-level snapshot

GitHub repository metadata and root listings inspected on 2026-11-30. Main revisions below are the observed heads. A missing recognized license is not a finding that every file is unlicensed; component grants and third-party notices require separate review.

| Repository (SireLuke) | Main revision | GitHub recognized license | Root license evidence |
|---|---|---|---|
| PANoRAMic.os | d30c6371de6b0e048fcedac3f476cf7a9650f9c1 | None reported | No root LICENSE in listing; proposed PAN-LIC-001 policy |
| pan-fractal-kernel | 526a236700352fbf79cb4c5ce0dff4133f38ee9d | Apache-2.0 | LICENSE and NOTICE; NOTICE identifies SireLuke, 2026 |
| fractal-geometric-harmonic-coordination-language | 5fee8a80ff89bb85448209a7509798f391b1925f | None reported | No root LICENSE in listing |
| RelayWorks | 0ccf070aba5f7903a0d78951db4491b24243b313 | None reported | No root LICENSE in listing |
| Pan-ladder--android | 4150c8bc98ef4d10213d238f97915736d6771c1e | None reported | No root LICENSE in listing |
| universal-harmonic-field-equations. | c225922d83df561621e7c8835dace5aa8af381ea | None reported | No root LICENSE in listing |

The trailing period in the final repository name is intentional. The proposed copyleft direction does not change the existing Apache grant or establish a grant for other repositories.

## Open provenance exception

[Kernel PR 99](https://github.com/SireLuke/pan-fractal-kernel/pull/99), head 440f1c364682dc53c02d215d5edf1f851afe1ec5, contains one commit in the inspected PR commit list. Its message contains AI co-author attribution but no Signed-off-by trailer. GitHub reports a verified commit signature; that is not a DCO certification. [Lattice-gauge run 46190752184](https://github.com/SireLuke/pan-fractal-kernel/actions/runs/46190752184) reports failure. The workflow at inspected main checks for a Signed-off-by trailer on every non-merge PR commit; trailer presence alone cannot establish rights or truthfulness.

Disposition: HOLD for maintainer review. Do not rewrite the contributor's commit, add a proxy signature, or disable the gate. Confirm the exact adopted DCO text and identify a human with actual authority and knowledge of the contribution. If no eligible person can certify, keep the contribution unmerged and resolve rights first. If eligible, the human should choose an authorized remediation consistent with the adopted policy and branch ownership, then rerun checks. A verified Git signature and AI attribution remain separate evidence.

## Release inventory work queue

For each repository/component, record source path and immutable revision, origin (original, imported, generated, unknown), actual rights holder or unresolved status, applicable grant and notice source, third-party dependencies and versions, modifications, human submission authority, evidence location, and review decision. Record AI assistance descriptively, not as a legal attestation. Keep confidential contracts and patent-sensitive evidence in restricted storage; only publish non-sensitive status here.

All six repositories: component-level authorship, contributor authority, transitive dependency licensing, asset/data rights, and patent/disclosure clearance remain UNREVIEWED in this snapshot. Do not infer clearance from public visibility, CI success, or root license metadata.

Priority: resolve PR 99 provenance exception; then inventory dependency lockfiles and package-level license declarations, reconcile imported code and assets, and obtain maintainer decisions for each release scope. No license changes or sign-offs are proposed by this register.
