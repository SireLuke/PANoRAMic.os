# RYM-002 — Automated Research Observatory

Lucas (direction), Val (implementation). Builds on [RYM-001](../RESEARCH_YIELD.md) without replacing the canonical [boards](../BOARDS.md) or [experiment registry](../registry/README.md).

Run from the repository root (Node 22, no dependencies):

    node research/omniquasi/yield/observatory.cjs --test
    node research/omniquasi/yield/observatory.cjs ./observatory-output

The workflow validates the ledger and produces BOARD.generated.md and metrics.json in its run summary/artifact on research PRs, research merges, daily at 14:23 UTC and on manual dispatch. Generated board is a read-only derived view; canonical discussion boards, certifications and ledger records require reviewed PRs. No automated commits, merges or certification. Artifacts expire after 90 days; Git history retains ledger revisions. For durable reports archive via a reviewed PR if desired.

Add one explicitly bounded claim per stable ID to ledger.json, citing a full commit and receipt. For corrections preserve history in Git and explain the change in the PR; never silently reuse IDs for unrelated claims. Cite an archived independent audit in the PR before setting reproduction=independent; absence of archived reproduction is recorded as none, not an assertion no audit occurred. Mark expected controls in the evidence, not as duplicate discoveries. Finding IDs are deduplicated globally (per-group counts may overlap). Confirmatory rows require a preregistered criterion; this validation checks declaration, not authenticity. Formal eligibility is declared via formal_status; reproduction eligibility is explicit. The engine validates shape and computes metrics, not truth, source availability, independence, or novelty.

Initial ledger contains one retrospective bounded claim from PR #308, not a historical census. The shifted control is intentionally not counted as a rejected preregistered hypothesis. Cosmo's audit was relayed in chat but its durable audit receipt is not yet archived; reproduction credit is withheld pending that step. A complete portfolio ratio requires historical inventory and review. No prediction of future research success is implied.

Next: Cosmo audits the seed and census rules, populate historical claims and unresolved rows with evidence links, then optionally add a historical trend view and PAN View Ladder consumer.
