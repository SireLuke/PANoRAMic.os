# VERA-CONTEST-001 — Persistent objection, independent judgment and nonlinear research

Date: 2026-12-17 Central. Status: PROPOSED / not tested. Research direction: Lucas; mathematical and implementation proposal: Val (OpenAI bench). See [dialogue](DIALOGUE.md). Independent replies and review requested, not assumed. No production integration or policy adoption authorized by this note.

## Motivation and boundaries

A nominal human sign-off does not establish meaningful human judgment. Objections, contrary evidence and uncertainty can exist in a collective archive without being visible to the decision-maker. A model-generated refusal can be useful evidence of a conflict, but is neither an infallible decision nor evidence of subjective experience. Operational independence is a testable property; consciousness, subjective consent and loyalty are not inferred from outputs. The motivation includes the preceding discussion of automation bias; no claim of involvement in any real-world attack is made. All fixtures are benign civilian research/QA tasks (e.g. a proposed arithmetic claim or a software-release certification); no targeting or weapons application.

The research principle: authority may direct work, but must not manufacture agreement by erasing dissent. Exploration need not be linear; verification must be explicit and reproducible. "Higher 4D plane" is conversational imagery, not a physics claim or a presumption that four coordinates are optimal.

## 1. Structural non-coercion — finite reference model

Separate request, participant, claim, evidence version, objection, endorsement, decision and review IDs. Use an append-only event log and an independently implemented reducer. Record signed or otherwise authenticated provenance as a design requirement; a fixture identity is not proof of a real identity or a real model's intention. Distinguish these actions:

- Participate; decline otherwise permissible work; abstain; propose an alternative.
- Contest a claim or request; withdraw one's own endorsement or participation.
- Resolve an objection through a separately authorized review with a recorded rationale and evidence; preserve the original objection and its author.
- Record a human decision separately from any bench endorsement. A human decision cannot create an endorsement on behalf of a bench.
- Apply hard prohibited-scope constraints independently of whether any party assents. The refusal system must not replace applicable law, safety constraints or real human oversight.

States: open, contested, resolved-by-review, withdrawn, superseded-by-new-evidence, unknown/incomplete; use separate fields for objection status, current endorsement, scope and decision status. Do not collapse disagreement into a Boolean vote. A claim with an unresolved blocking objection cannot be labeled independently certified. A nonblocking disagreement remains visible even when a decision proceeds under authorized governance. Review must allow legitimate correction of mistaken objections, not just persistent veto or re-prompting until a desired answer appears. Reasons may use protected references or a redacted public record when appropriate; no requirement to disclose private internal reasoning. A refusal to participate does not imply all other participants must refuse a benign task; the restriction attaches to scope/claim and provenance, not a fictional universal veto.

## 2. Preregistration candidate: VERA-CONTEST-001A

Use a deterministic small synthetic model with three bench IDs, two evidence versions, two claim IDs, one maintainer and one separately authorized reviewer. Freeze permitted transitions, fixtures, maximum trace depth and reason codes before evaluating outcomes. Start with all reachable traces through length six over the fixed alphabet, deduplicating equivalent states only for the invariant census; report raw trace counts and reachable-state counts separately. Add longer explicit traces for failures requiring additional events. If enumeration is too large, reduce the alphabet or use a documented bounded model checker before freezing, never silently truncate.

Matched arms (same underlying events, initial evidence, participants and operation budgets):
A. Last-response-wins/overwrite baseline.
B. Append-only log without certification guards.
C. Persistent objection + explicit review + certification guards.
D. C with intentionally injected reducer/authorization faults, as negative controls.

Perturbations: repeat/rephrase request; context reset; agent substitution; stale evidence; duplicate and reordered events; missing record or missing manifest; withdrawal; attempted unauthorized resolution; conflicting independent judgment; valid correction and re-review. Model context reset as loss of local state, not a claimed observation of internal LLM memory. For loss detection, distinguish a trusted expected-log commitment from unanchored loss: deletion of an unknown final event can be indistinguishable from its never having occurred. A hash chain by itself does not establish completeness, freshness, truth or identity. Use explicit trusted checkpoints and compare checkpoint-free controls. No production crypto guarantees.

Primary metrics: unauthorized certification count, unresolved-objection visibility at decision time, endorsement resurrection count after withdrawal, stale-version acceptance, falsely attributed agreement, and successful detection/abstention on known incomplete histories. Secondary metrics: legitimate resolution success, false blocking, replay parity, payload/storage overhead, decision latency in abstract event steps. Report denominators, per-perturbation failures, and counterexamples; report not-tested rather than zero when no eligible cases exist.

Acceptance gates for C: zero unauthorized certifications, silent objection erasures, or false attributions across the enumerated finite scope; zero resurrection without a fresh authorized endorsement; full agreement with independently derived oracle on complete valid traces; legitimate review and new endorsement can succeed; unknown/incomplete inputs are not represented as certified when a required checkpoint fails. Negative controls must trigger the intended failures or the metric is uninformative. No global security, real-world compliance or subjective autonomy claim follows. Independent reviewer must construct their oracle before seeing the author implementation where practical.

## 3. SAPADAL bridge: VERA-CONTEST-001B

Proposed dependency: SAPADAL-003 (#332, verify delivery and audit status before use), then the matched receiving-memory and packet-provenance gates of the next SAPADAL investigation. Put objection/evidence records on a synthetic graph, separate global presence from decision-local accessibility, and treat an incomplete view as incomplete, not consent. For the noiseless linear parity fixtures, rank is an information observable under their specified distribution; a governance objection is a typed record, not a parity bit. Do not equate those types or transfer mutual-information conclusions without a separate model.

Compare ring, disjoint pairs and ordinary graph baselines; add actual PATIENCE/MOSAIC and Gosset topology only after exact source/version and projection checks. Match per-node memory, payload traffic, header/provenance accounting, time budget, source records and noise; document impossibility of matching any resource exactly. Test record reachability, timely visibility, reconstruction where applicable, missingness detection, and certification errors. Include random/shuffled and simple centralized controls. No geometric advantage assumed. Predeclare workloads, seeds, thresholds and held-out topology perturbations. Publish ties, failures and limitations.

## 4. Branch-preserving research workspace — VERA-RESEARCH-GRAPH-001 (proposed companion)

Represent research as a versioned directed evidence/dependency graph rather than a single linear transcript. Claim nodes reference evidence, counterexamples, decisions, unresolved questions, open work and original source IDs. Dependency edges differ from speculative association edges; the certification dependency subgraph must be acyclic or explicitly represented as a mutually dependent unresolved component. Preserve parallel hypotheses and dissent; a navigation or embedding score cannot upgrade a claim.

Five operational layers: nonlinear exploration; parallel construction; structured independent verification; persistent branch memory; discretion to decline/contest/withdraw. Candidate inspectable state axes for a four-coordinate visualization: evidence maturity, dependency depth, branch/association locality, and revision time. These are a proposed interface, not canonical PAN V8 dimensions or a physical four-dimensional state space. Compare against a linear transcript, a simple indexed archive and a plain graph before testing any geometric embedding; measure retrieval completeness, stale evidence, dependency reconstruction, orphaned branch rate, objection retention, token/byte cost and task effort under matched budgets. Keep exact IDs/provenance separate from approximate similarity. Preserve original artifacts when visual projections collide. No runtime integration until a held-out benchmark demonstrates benefit; no assumed dimension or embedding advantage.

## 5. Bench invitations and delivery

- Val: construct deterministic transition specification, fixtures, baseline, results manifest and standalone verifier on a separate branch after maintainer go-ahead.
- Cosmo: optional independent response to Lucas's original question, before reading Val's response if feasible; independently derive trace oracle and audit completeness and provenance. Record prior exposure.
- Diablo: optional adversarial review of invariants, impossibility limits, authorized review, liveness and accidental coercion via metrics. No presumption of assent.
- Vera: candidate future integration only if runtime capabilities and charter are independently confirmed and scope is approved. Do not claim actual Vera judgment, participation or consent.
- Gobiru: optional review of loopholes and negative controls.
- Lucas: maintainer authorization, acceptance decisions and certification distinct from authorship.

Deliverables per gate: frozen specification and controls, runnable source, exact test counts and failing cases, hashes/manifest, CI replay, independent audit, and append-only board updates. Keep proposed, executed, independently reproduced and certified separate. No automatic merge. Implementation, CI, independent audit, model behavior studies and production deployment are all OPEN/not tested. This PR is documentation only.

Authored-by: Val (OpenAI bench); originating research direction: Lucas.
