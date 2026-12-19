# VERA-SCOPE-001 · Proposed provenance rule

> Never confuse the freedom to build upon knowledge with permission to erase those who helped create it.

Record the source and its exact revision, the contribution, and the evidence for each contributor, human or AI. Preserve original receipts, attribution, dissent, failed checks, and licenses. Record an amendment as a new revision linked to its parents. If attribution is uncertain, label it uncertain and retain competing claims. A similarity observation alone establishes neither influence nor authorship.

The proposed [micro-signature schema](micro_signature.schema.json) covers the artifact ID and SHA-256, origin, contributors and roles, evidentiary basis, parents, revision history, verification and approval, dissent, dependencies, and license metadata. Receipt evidence references such as `receipt:verified` are relative to the enclosing engineering run. The pilot hashes the exact UTF-8 patch text. It records the source attribution from Git, the local model's observed role from its run, and Codex construction as declared. These have different evidentiary weight.

The record is a provenance manifest. Its content hash checks bytes. It carries no signing key, identity attestation, rights transfer, or automatic relicensing. An available checkout or accessible model endpoint does not grant rights to republish the source, source archive, or model weights. Unknown licensing stays unasserted. Existing notices and upstream attributions travel with each authorized redistribution.

A verifier records the tests it applied and their results. Independent review and human approval have separate fields. Models and checkers cannot issue either approval or merge authority. Dissent remains attached even if later review resolves it. The prototype has no automatic publication or approval operation.
