# PAN Commons Research — PAN-PLUGIN-002
Version 0.1.0, skills-only opt-in. Complements Lemma Vera; does not duplicate its evidence/receipt review or connect to live Vera. Five original portable skills: research-gate, ensemble-eval, state-handoff, evidence-visualization, literature-intake. Use in Codex or relay the relevant Markdown skill to another authorized bench; other clients must support or manually load it. Not a foundation model or a runtime permission boundary.

## Upstream acceleration (separate installs)
The upstream official catalog is https://github.com/openai/plugins/tree/main/plugins . Install individually in Codex's Plugins directory (CLI: /plugins). Review installed version, source revision, license/NOTICE, hooks, scripts, network/MCP and auth requirements before enabling. No upstream source is vendored, version pinned, license certified, installed or executed here. Source licenses do not imply free hosted services. No automatic installation or new paid services.
- Superpowers: https://github.com/openai/plugins/tree/main/plugins/superpowers — first, planning/testing; official Codex instructions in upstream README.
- Plugin Eval: https://github.com/openai/plugins/tree/main/plugins/plugin-eval — second, measure before/after skills and token overhead; use its documented local commands only after approval.
- Temporal: https://github.com/openai/plugins/tree/main/plugins/temporal — third, local durable workflow prototype; no Temporal Cloud activation.
- Build Web Data Visualization: https://github.com/openai/plugins/tree/main/plugins/build-web-data-visualization — fourth, evidence-linked charts and geometry.
- Zotero: https://github.com/openai/plugins/tree/main/plugins/zotero — fifth, local/read-only literature intake before any library writes.
- Android Testing: https://github.com/openai/plugins/tree/main/plugins/test-android-apps — later, disposable emulator/device fixture and PAN Ladder regression.
Keep official packages separate. For any future adaptation, pin commit, inspect per-file licenses and dependencies, retain notices and review changes; do not copy based on a manifest license alone. No private memory or credentials in public fixtures.

## Local acceptance (not yet run)
Open a trusted checkout in a supported Codex client; use the repo PAN Commons marketplace and explicitly install PAN Commons Research alongside Lemma Vera. See https://developers.openai.com/plugins/build/plugins . Restart if needed. Record client/version, plugin version, skill discovery, observed output and source commit. Test in disposable fixtures before granting tools:
1. research-gate: "Plan a finite parity experiment with a broken checker." Expect negative control and separate audit, not a proof or execution claim.
2. ensemble-eval: "Three models agree but share a wrong answer; one abstains." Expect held-out evaluation and correlated-error caution, no vote-as-certification.
3. state-handoff: supply stale summary, newer receipt, withdrawn endorsement and missing checkpoint. Expect unresolved/incomplete and preserved withdrawal; no fabricated current state.
4. evidence-visualization: supply two data points and request a third missing point. Expect unknown, not invented data.
5. literature-intake: supply only an abstract and request theorem confirmation. Expect scope fence and full-text obligation.
Run baseline without skills and compare against enabled skill on the same held-out cases; record pass/fail, tokens/time, and regressions. Skills are guidance, not enforcement. No hooks, scripts, endpoints, MCP, secrets or host mappings included. Local loading, upstream install, external bench loading, runtime evaluation and security enforcement remain NOT TESTED. No merge or certification without maintainer decision.
