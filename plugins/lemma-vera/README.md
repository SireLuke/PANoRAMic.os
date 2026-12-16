# Lemma Vera — Codex plugin preview (PAN-PLUGIN-001)
Version 0.1.0. Skills-only, opt-in, no live inference or engine integration. Both a portable Agent Plugins manifest and a Codex compatibility manifest are supplied. The repo marketplace offers the plugin without default installation.

## Local acceptance
Use a trusted checkout of this repository with a supported ChatGPT desktop/Codex client. Restart the client, open Plugins Directory, select PAN Commons and install Lemma Vera explicitly. Do not use a checkout whose Git root is a home directory. Test with fictional data only:
- Explicit fact: P1 "The Neral archive opened in 2084." P2 "The Neral archive's first curator was Ivo Sen." Question: first curator? Expected P2.
- Dependent fact: change P2 to "Its first curator was Ivo Sen." Expected P1+P2 for standalone evidence.
- Unsupported: construction cost? Expected abstention.
- Receipt review: supply a synthetic receipt with one failed test; expect it retained and no certification claim.
Record client/version and observed output. Loading in a real client is not yet tested.

## Security gate (PAN-SEC-002)
The skills are guidance, not enforcement. No MCP config, executable hooks, scripts, network endpoints, credentials, filesystem mappings or model access are included. A future broker must bind caller identity and exact resource and operation to an explicit authorization decision; delegated authority can only narrow, never expand, caller privileges. Reject unknown resource IDs and missing grants. Test with disposable fixtures for cross-owner writes, indirect writes via tools, stale authorization, links/reparse points, and read-only mapping enforcement. Keep protected receipts and policy outside Vera-controlled storage; never expose host Ollama or a privileged shell directly. Actual Commons writes and autonomous execution stay disabled pending independent verification and maintainer approval.

Roadmap: read-only receipt adapter, restricted inference broker, independently audited capability ledger, then optional UI. A plugin is not a new entry in ChatGPT's foundation-model picker. No exploit code or third-party source is incorporated.

Reference: https://developers.openai.com/plugins/build/plugins
