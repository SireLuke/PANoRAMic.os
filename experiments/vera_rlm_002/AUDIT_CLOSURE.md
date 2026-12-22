# VERA-RLM-003 · Audit closure

Targets: draft #341 at audited head 5fcacffc798470d9e2ee3f0bdd34c6ec2de17032 and draft #340 at 1e4f67b701882cbdb5be600b9403190d1fa634f2. Diablo's #341 disposition remains **SUPPORTED WITH FINDINGS**. This implementation addresses the findings for the fixed documentation task. Lucas retains merge and certification authority.

| Finding | Disposition and evidence |
| --- | --- |
| Rejected proposal details | **PASS.** V2 receipts record explicit rejection codes, missing link keys, wrong approved targets, and withheld targets. The focused test confirms an out-of-scope proposal leaves useful reasons and excludes the supplied private sentinel. |
| Duplicate and conflicting JSON keys | **PASS.** The parser preserves object pairs before conversion and rejects every duplicate, including identical values. The canonical conflict summary identifies fixed-schema fields, safe scope, identical/conflicting category, occurrences and groups. Unapproved names become “other”. The receipt retains a bounded UTF-8 byte count and SHA-256 for the raw text where available. Arbitrary model text and values are excluded. Tests cover nested duplicate keys, canonical equal objects, type conflicts and malformed JSON. |
| Model identity, digest and timing | **PASS for labeling. NOT_TESTED for authentication.** The v2 start labels model identity and wall timing as runner-self-reported, and the digest and token counts as daemon-self-reported. The model-attribution basis is “self-reported”. Rehashing a receipt with a substituted authentication claim fails the checker. Hashes and valid patches cannot authenticate an honest generation. |
| Interface improvement | **INCONCLUSIVE.** Prompt, schema and proposal representation changed together. Old failures and later successes remain two sets of fixture observations. The test confirms the interface contracts differ. No single-cause or model-reliability inference follows. |
| Mutable CI actions | **PASS for #341 replay.** Checkout and setup-python are pinned to the literal commits resolved in the earlier hosted job. A test checks full-length refs. #340 is read-only in this reconciliation. |
| Failed evidence and replay | **PASS.** Four historical receipt files and the old patch remain unchanged. The checker still verifies both successful v1 receipts against their historical checker pin. It independently replays the v2 accepted-run task and checks the redacted negative chain. The synthetic duplicate control regenerates identically. |

Evidence lineage:
- The original initial failures and successful Qwen/Phi artifacts remain in their original files. V1 receipts retain the evidence limits of the previous protocol.
- [V2 Qwen receipt](evidence/qwen-receipt-v2.json), head 46d1e885f229c9e4d662a5d518806bdea84b937129a4887759b0321bd87fa762. The first process stopped after recording the proposed patch. A second process completed tests and verification, then a third reopened the terminal run with an identical export. Elapsed proposal time 5,815 ms, 148 prompt tokens and 76 output tokens are self-reported observations. The generated patch matches the old verified patch.
- [V2 duplicate-conflict receipt](evidence/duplicate-conflict-v2.json), head 14aeaa614a57ae7d927a43b7f239e71f82e7232bbe11268c0438772cd32ab506. This is a deterministic synthetic rejection fixture. The checker verifies its redacted schema and chain. It cannot recover the undisclosed content from its fingerprint.
- The original Git source attribution, observed failures and Diablo's objections are retained. A new v2 run uses a fresh ledger. Existing v1 ledgers retain their original implementation context.

## #340 reconciliation

**PASS for H1–H3 on the tested fixture.** This reconciliation inspected the 18 changed blobs against the initial base 00aed87443053dbcc17a4fefc00de139a37a831a and read the hardening diff from ebb8eaa2 to 1e4f67b7. The current head passed all 37 tests and both replay checkers locally. The existing hosted replay for that head also passed. For comparison, a temporary source archive from the earlier audited head ebb8eaa2b56fc4528a6766a62acbeb1a44386d8b passed its 23 tests and its v1 replay checker. The old head replayed the same scoped stale decision. The current head additionally exercised direct ordered-record commitments, impossible persisted-state rejection and literal contract-pin anchoring for both replay generations. The prior Diablo audit is evidence for ebb8eaa2 specifically. This reconciliation did not rerun Diablo's randomized SIGKILL campaign or independently attest the unredacted Vera source archive. The SQLite store and exported workflows remain unsigned. #340 was left unchanged. [Hosted current-head evidence](https://github.com/SireLuke/PANoRAMic.os/actions/runs/50526190302)

Commands run from each extracted or checked-out target as applicable:

    python -B -m unittest tests.test_vera_rlm_001 tests.test_vera_rlm_001b -q
    python -B -m experiments.vera_rlm_001b.verify_replay experiments/vera_rlm_001b/replay_receipts.json
    python -B -m experiments.vera_rlm_001b.verify_replay experiments/vera_rlm_001b/replay_receipts_v2.json

The last checker applies to 1e4f67b7. The comparison used git archive at ebb8eaa2 and extracted only both experiment directories and their tests.

## Runtime cache inventory

**PASS for inventory. INCONCLUSIVE for tracking intent.** Both pinned PR heads reference the same .cache tree, e32ebfd87c40f2a584c4d66056a62f4cb7e5eb08. A read-only git ls-tree -r -l HEAD -- .cache/codex-runtimes inspection counted 9,857 tracked paths and 1,193,271,903 logical blob bytes, including repeated paths. This is neither a Git pack-size nor a transfer-size measurement. The node_modules subtree accounts for 8,252 paths and 421,607,541 bytes. A suffix-based count for executable and library files returned 973 paths and 866,785,451 bytes, overlapping node_modules. Examples include Windows Node executables, Poppler DLLs, and native Windows canvas modules. There were 275 paths named like LICENSE, COPYING or NOTICE. Their presence does not establish coverage or redistribution rights.

The first-parent introduction was c54e05540d2dd2cbb91c873bd71d2e0c69916a09, titled “fix: handle relation classes absent from upper-triangle suffixes (#223)”. The corresponding branch commit 4ebe819a also touched it. No explicit tracking rationale was found in that commit message or in the scanned workflow and documentation paths. Installed platform-specific cache content, multiple previous-runtime copies and weak regeneration provenance warrant a separate inventory/SBOM and license review, including package completeness, native binary origins, ignore rules, and repository size. **NOT_TESTED:** binary authenticity, complete license compliance, and reproducibility from a pinned manifest. **BLOCKED pending Lucas authorization:** any cleanup or history rewrite. This turn left the cache intact and filed no issue.

## Hosted replay note

The first hardening run exposed a sparse-checkout omission. The action-pin test reads the workflow file, which was outside the hosted sparse selection. The follow-up includes .github/workflows. The pinned checkout and setup actions also emitted a Node 20 target warning under the runner's forced Node 24. Runtime-version migration is outside this audit closure.

## Reproduce #341

    python -B -m unittest tests.test_vera_rlm_002 -v
    python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/qwen.json
    python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/phi.json
    python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/qwen-receipt-v2.json
    python -I -B experiments/vera_rlm_002/checker.py --repo . --verify experiments/vera_rlm_002/evidence/duplicate-conflict-v2.json
    git apply --check --cached experiments/vera_rlm_002/evidence/commons-skill-links.patch

Live process sequence used the same explicit local Qwen tag and ledger outside the approved checkout. The first invocation used --steps 3. Two further invocations used the default step cap. The second and third exports were byte-identical after normalizing output line endings. The test suite independently launches fresh checker processes for both v2 files and reproduces the deterministic duplicate evidence.

**Recommended disposition:** keep #341 draft for Lucas's review of the new boundary and continue to treat it as a single-fixture implementation. Production and VERA-LOA-001 remain deferred.
