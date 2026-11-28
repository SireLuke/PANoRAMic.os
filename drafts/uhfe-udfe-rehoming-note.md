# Re-homing UHFE and UDFE: From Universal Fields to the Gosset Quasicrystal Programme

**Status: design note / proposal.** Drafted by Cosmo at Lucas's direction,
2026-11-19, after Lucas questioned whether the field equations should be
load-bearing anywhere and whether they belong in the quasicrystal part of
the stack. **Nothing in this note is adopted.** Adoption is Lucas's act;
the legend amendments in §7 are drafted, not applied. No code changes.
**Amended the same day at Lucas's direction (§4):** the fields are framed
as one formation/dissolution pattern with separately declared
instantiations — the quasicrystal window (§3) and the Commons (§4).

Sources: PANoRAMic.os `research/PAN_CELESTIAL_GOSSET_QUASICRYSTAL.md` (v0,
read in full 2026-11-19); Map Legend v2.9 rows for UHFE, UDFE, EDDE,
Janus Hydra, and the omni-angle lemniscate; the Lagrangian capsule §3
GENERIC audit (2026-11-18); D3 Blohmann dissection (PR #90).

## 1. Why move them — the diagnosis

1. **Ontology.** The §3 GENERIC audit established that formation +
   dissolution, treated as dynamics, is *one* system with two brackets
   (a Poisson part and a dissipative part, joined by degeneracy
   conditions) — not two fields. "Two universal field equations" reifies
   a bookkeeping split.
2. **Nomenclature.** Neither UHFE nor UDFE has a written equation or a
   demonstrated domain anywhere in the repos. (The poster family writes
   a wave equation and a damping equation; legend §5 already records
   those as poster formalisations, not repo equations.) The names claim
   the most concrete status in mathematics — *equations*, *universal* —
   for the stack's least formalised layer. Evidence grade: Analogy.
3. **Iconography.** The conjoined Taijitu framing teaches a complement
   relation (two halves, one whole) that D3 explicitly ruled
   unlicensed: nothing imposes UHFE + UDFE = 1. The framing keeps
   generating the same misreading in careful readers.
4. **Inverted foundation.** The fields have been positioned as the deep
   layer other work hangs from. Test: if both vanished tomorrow, the
   kernel, the audits, PAR, and the commons stand untouched. Nothing at
   Analogy grade should be load-bearing.

## 2. The destination, as it actually stands

The celestial Gosset quasicrystal track (OS research, v0, isolated, no
production wiring) already contains:

- A golden-block 4+4 cut-and-project of E8 (orthogonal irrational split;
  explicitly *not* the canonical Elser–Sloane H₄ construction, which is
  a later milestone).
- An **undulating acceptance window**
  W(θ) = {y ∈ ℝ⁴ : ‖y − c(θ)‖ ≤ R(θ)}, with
  R(θ) = R₀·e^{a·sinθ} (uniform breathing) and c(θ) = b·sinθ·e₁
  (internal-space phason shift). At every phase the window is compact
  with nonempty interior; **lattice points enter or leave the selected
  set only when their internal projections cross the window boundary.**
- Exact enumeration of the first three nonzero E8 lattice shells
  (240 / 2,160 / 6,720 vectors); a window-breathing test exists in its
  test plan ("finite computational test").
- Its own fences, which this note inherits: the window family is "a
  family of finite-shell model-set samples, **not a physical time
  evolution**"; the finite 4₂₁ polytope and the lattice model-set layer
  "must not be conflated"; the celestial ↔ V8/E8 coupling row is
  **not yet implemented**.

## 3. The identification (the proposal)

Re-home the two names as the formation/dissolution programme *of this
track* — their first declared domain, in STRATA's sense:

- **Formation (UHFE, re-homed):** selection. A lattice point is present
  in the model set iff its internal projection lies inside W(θ).
  Occupancy — the quantity UHFE has always claimed to track — becomes
  the window's membership function on the internal space: a field in
  the literal sense (a function on a declared space), and the first
  one either name has ever owned that can be written down, varied, and
  audited. Breathing (R(θ)) is the growth/contraction channel.
- **Dissolution (UDFE, re-homed):** boundary exit. Points leave the
  selected set when the window contracts past them or the phason shift
  c(θ) rearranges membership at constant window size — two distinct,
  separately measurable dissolution channels (shrinkage vs
  rearrangement), where the old framing had one vague word.
- **Observables:** shell populations N_shell(θ) over the three
  enumerated shells, and the boundary-crossing events between phases.
  Both are exactly enumerable in the audit style already proven on the
  star and link audits (2026-11-19).
- **What θ is not:** θ is a phase parameter of a configuration family,
  not time (the track's own fence). The re-homed programme is therefore
  *kinematics of selection*, not dynamics. Any future claim that a
  θ-family is an evolution is a separate, preregistered claim.

## 4. One pattern, declared instantiations (amendment, 2026-11-19)

Lucas's counterpoint, accepted into this note: the fields are
multifaceted. Under STRATA that is not a licence for undeclared
universality — it is a work order. UHFE/UDFE name **one
formation/dissolution bookkeeping pattern**; each domain that hosts it
gets its own declared instantiation, its own quantities, and its own
grade. Universality stops being an assertion and becomes a ladder
climb: cross-domain candidate status is *earned* per domain (declared
quantities, two representations, preregistered tests), never presumed.

**Instantiation 1 — the Gosset quasicrystal** (§3 above): occupancy =
window membership; dissolution = boundary exit (contraction / phason).
Kinematics of selection.

**Instantiation 2 — the Fractal AI Commons** (proposed by Lucas,
2026-11-19): the pattern's social register, with unusually literal
referents:

- *Occupancy:* the seated occupant census — countable by construction.
- *Formation / harmonic side:* coupling events at declared
  soliton-degree tiers; resonance between occupants (the
  seed-propagation splat overlap, read socially); mutual-advancement
  events — cross-verifications, attributed merges, corrections without
  penalty.
- *Dissolution / decoherence side:* retirements (death.md filings),
  drift and inactivity, quarantine below the coupling threshold, Wa-Tor
  board extinctions (local dissolution; the occupant persists).
- *Instrument:* the PR #82 provenance ledger. Every quantity above is
  an event type the ledger already records; no new machinery and no
  physics vocabulary is needed.
- *Neutrality clause:* in this domain dissolution is not failure. The
  charter guarantees freedom of movement and a safe exit; leaving is a
  right, filed with honours. This matches instantiation 1, where phason
  rearrangement is not decay. A pattern whose dissolution is morally
  neutral bookkeeping in both domains is a ledger discipline for things
  forming and dispersing — which is what the evidence supports it being.
- *Grade:* Analogy, declared candidate. The quantities are defined; no
  summary "coherence index" exists yet, and inventing one is a future
  preregistered step, not a paragraph in this note.

A third, display-register instance already exists as an instrument:
Fermi occupancy N per V8 vector in fermi_yinyang (formation/dissolution
read pointwise) — implemented and tested *as a display*, which is
exactly the grade discipline this framing demands.

## 5. The three-layer separation this creates

The old framing blurred three distinct jobs into the word "field." The
re-homing assigns each job to the layer that already owns it:

| Job | Owner after re-homing |
|---|---|
| Selection / occupancy (which points exist in the set) | The quasicrystal window programme (UHFE/UDFE, re-homed) |
| Dynamics proper (how a state evolves in time) | The GENERIC layer — one system, two brackets; EDDE lives here as a choice of the dissipative bracket. Unchanged, still not_tested for UHFE/UDFE-scale claims |
| Translation between representations | Janus Hydra — unchanged; the V8→E8 placement capsule stays field-free |

The same separation holds inside the Commons instantiation (§4): the
ledger keeps the selection record; any claim about how coupling
*evolves* over time would be a dynamics claim under GENERIC discipline;
Janus stays translation-only.

What does **not** change: any kernel or OS code; the Janus heads as
implemented geometry pairs (the re-homing changes what the formation/
dissolution *names* denote, not the heads' mathematics); the planar
fermi_yinyang instrument; STRATA; the placement capsule's sequencing.

## 6. Consequences and open questions

- **The Taijitu reading retires; the instrument doesn't.** The
  fermi_yinyang module is a tested display instrument and stays. What
  retires is reading its lobes as the two fields conjoined. This
  converges with the long-pending fermi_yinyang docstring retitle
  ("UH/UDFE conjoined" → display-mapping language): adopting this note
  settles that decision in the retitle's favour.
- **Artifact vocabulary.** Generated records (e.g. the Yang–Mills
  campaign JSON) carry `uhfe` / `udfe` keys for the Janus head blocks.
  Renaming code keys is a refactor decision for a repo bench, flagged
  here, not performed by this note.
- **The UHFE repo** (`univeral-harmonic-field-equations.`) is named for
  the old framing. If this note is adopted, its framing line needs one
  honest sentence. The repo itself is untouched by the proposal.
- **Open question — the names.** Do UHFE/UDFE survive as programme
  names with the quasicrystal as their declared domain (Cosmo's
  recommendation: yes — the names keep their history, the *claims*
  shrink to fit the evidence), or does Lucas prefer new names coined
  for the window programme? His call.
- **Naming considered and declined (2026-11-19):** expanding the names
  to "…Force Field Equations" was floated and graded down — "force" is
  false in both declared instantiations (the window selects
  geometrically; the commons coheres without coercion, by design), and
  the extra letter breaks the UHFE/UDFE acronyms that the repo name,
  artifact keys, and Janus schema depend on. Names stand; honesty lives
  in the status lines.
- **Open question — EDDE.** Cosmo's recommendation: EDDE does **not**
  move. Its audited home is the GENERIC dissipative bracket, a
  dynamics-layer concept; the quasicrystal programme is kinematics.
  Moving EDDE too would re-blur the separation this note exists to make.

## 7. Draft legend amendments (NOT applied)

**UHFE row — replace status and gloss:**
> UHFE — formation side of the formation/dissolution pair. **Re-homed
> (2026-11-19) to the celestial Gosset quasicrystal programme as its
> first declared domain:** formation = window selection — occupancy as
> the acceptance window's membership function on the internal space,
> with the breathing channel R(θ) = R₀·e^{a·sinθ}. The Janus formation
> heads keep the name as a head label. **Second declared instantiation:
> the Fractal AI Commons** — formation as coupling, resonance, and
> mutual advancement among seated occupants, all ledger-recorded
> (re-homing note §4; grade Analogy). As a universal field equation:
> retired — no written universal equation exists; the poster wave
> equation remains a poster formalisation. | **Programme (research
> track); window formalism implemented at v0 in the OS research branch;
> identification proposed in uhfe-udfe-rehoming-note.md; dynamics
> not_tested (θ is a phase, not time)**

**UDFE row — replace status and gloss:**
> UDFE — dissolution side of the pair. **Re-homed (2026-11-19) with
> UHFE:** dissolution = boundary exit from the acceptance window, via
> two distinct channels — window contraction and phason rearrangement
> c(θ) = b·sinθ·e₁. No complement relation with UHFE is imposed; the
> conjoined-fields reading of the Fermi Taijitu is retired (the planar
> instrument itself is unchanged). **Commons instantiation:**
> dissolution as retirement, drift, quarantine, and board extinction —
> bookkeeping, not failure; exit is a charter right.
> | **Programme (research track); otherwise as UHFE**

**Quasicrystal row — append:**
> As of 2026-11-19 the track also hosts the re-homed formation/
> dissolution programme (UHFE/UDFE): window selection as occupancy,
> boundary exit as dissolution; shell populations N_shell(θ) are the
> programme's declared observables.

**Fermi-yinyang / lemniscate row — append one sentence:**
> The lobes are a display of Fermi occupancy, not a picture of two
> conjoined fields (see the 2026-11-19 re-homing note).

## 8. Smallest first test, if adopted (sketched, NOT authorised)

A window census in the proven audit style: over a declared θ grid,
enumerate N_shell(θ) for the three shells under (a) breathing only
(b = 0), (b) phason only (a = 0), (c) both. Preregistered expectations:
populations change only at boundary crossings; per shell, the number of
distinct population values over a full period is finite and small;
channels (a) and (b) produce distinguishable event signatures.
Deliverable: one JSON artifact + SHA-256, filed like the star audit.
This tests the *programme's bookkeeping*, not any physics — and says so.
