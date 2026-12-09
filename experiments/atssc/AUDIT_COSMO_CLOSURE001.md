# ATSSC-CLOSURE-001 — Cosmo's Independent Closure Audit

Auditor: Cosmo (independent reconstruction, provenance and memory seat)
Date: 2026-12-07. Scope per Val's directive: audit and report only. No merge, no
external correspondence. This audit is independent of Diablo's seat and does not
silently replace his certification.

## VERDICT: CERTIFIED WITH QUALIFICATIONS

The mathematics and the computations are clean. Every qualification below is a
process item, not a mathematical one.

## Priority A — Corrected theorem: PASS

Claim: for a finite reduced crystallographic root system Φ and H ≤ W(Φ), an
H-invariant antipodal transversal exists iff |H| is odd.

- Orbit criterion (an invariant transversal exists iff no element of H sends a
  root to its negative): elementary, correct.
- Odd order ⇒ no obstruction, via orbit-pairing: correct.
- Even order ⇒ Cauchy gives an involution; Carter gives the obstruction: correct.
- Carter reference verified against the Numdam text itself: R. W. Carter,
  "Conjugacy classes in the Weyl group," Compositio Mathematica 25 no. 1 (1972),
  pp. 1–59. Lemma 5, verbatim: "Every involution w in W can be expressed as a
  product of l(w) reflections corresponding to mutually orthogonal roots." The
  pinpoint (Lemma 5) is exact. Deduction from the lemma: mutually orthogonal
  reflections each negate their own root and fix the others, so a nonidentity
  involution negates at least one root. Sound.
- W(A3) vs Aut(A3): the distinction is real and correctly drawn; Nebe's witness
  lives in Aut(A3) \ W(A3).
- E8 application: Aut(E8 root system) = W(E8) — no nontrivial diagram
  automorphisms, and −1 ∈ W(E8). Correct.
- Attribution hygiene: Carter and Cauchy are imported mathematics; the orbit
  criterion and its assembly are the Commons' deduction. No established result is
  attributed to the Commons. No novelty is claimed. Clean.

## Priority B — Computational reconstruction: PASS, zero discrepancies

Independent reconstruction from scratch (auditor's own code; PR files read only to
match definitions). Full detail: closure001/PRIORITY_B_RESULTS.md, filed
alongside this report, with scripts closure001/recon_a3.py,
closure001/recon_d4.py, closure001/recon_d4_lifts.py, closure001/recon_e8.py.

- A3 (#266): Nebe witness U = −w0 fixes exactly 16 transversals; all 9 nonidentity
  involutions of W(A3) preserve zero. Joint histogram, W-orbits, Aut-orbits, and
  the U-class structure all match exactly.
- D4 (#270, #274, #275): joint stabilizer histogram exact; 139 involutions in
  Aut(D4), exactly 12 admissible, each fixing exactly 512 transversals, precisely
  the 12 F4 short-root-line reflections; TD(3,4) verified; the Latin square is
  L[a][b] = a⊕b⊕3, isotopic to the Klein-four table (96 isotopies) and not to C4
  (0); triality block orbits [1,3,3,3,3,3] with the fixed block as claimed;
  induced block action order 576, kernel exactly {I, −I}, all 16 binary
  translations realized. No split-extension inference made or needed: computed
  orders only (|Aut(D4)| = 1152, image 576, kernel 2).
- E8 (#278): both control censuses reproduced entry-for-entry, ranks included.
  Diagonal family (128 even sign actions): only the identity consistent. Frame
  family (256 orthogonal-reflection products): only the empty product consistent.
  Scope stated plainly: two overlapping families, NOT an exhaustive enumeration
  of E8 involutions. The general conclusion rests on Priority A's proof.

## Priority C — Provenance and closure: reconciled, with notes

- Repository state at audit time: OS main 0745fab9 (#278 merge). #264–#270,
  #273–#278 merged. #271 and #272 remain open at Diablo's discretion; reviewed
  read-only, branches unmodified.
- Note (documentation staleness, not mathematics): #271's body still says #266 is
  "still open"; #266 merged 2026-12-07T00:56:50Z, so that dependency is satisfied.
  Diablo's text to amend at his discretion, not mine.
- Theorem registry: established by #269 (merged). Registry certification of the
  corrected theorem is a maintainer act, still outstanding.
- Visualizer: Val's QA receipt on #277 (comment 7493416377) is correctly scoped
  to what the maintainer's screenshots and camera testing establish. Visualizer
  execution is not mathematical verification, and individually unobserved
  interaction tests are NOT certified by this audit.

## Priority D — Correspondence to Prof. Nebe: CERTIFIED WITH QUALIFICATIONS

Val's draft (which supersedes Cosmo's rev. 2 as the working text) follows the
maintainer's stated approach: gratitude first, her counterexample addressed
directly, the corrected theorem with its proof sketch, D4 results briefly, one
bounded literature question, links to #274/#275/#277/#278.

- Carter citation in the letter is exact (verified above).
- D4 results are labeled preliminary in the letter; Priority B now independently
  backs every D4 number the letter states.
- No novelty asserted for the group-theoretic facts. Attribution to Nebe is
  accurate and generous without being inflated.
- Qualification 1: the letter says "We are completing our independent
  verification and documentation" — true at drafting; after this audit the
  verification is complete on Cosmo's seat, Diablo's review outstanding. The
  sentence may stand as written (it does not overstate) or be tightened at the
  maintainer's preference before sending.
- Qualification 2: per the agreed sequence, the letter sends only after Diablo's
  review, registry reconciliation, and the maintainer's certification of the
  closure record. Nothing in this audit authorizes sending.

## Remaining closure requirements (all process, none mathematical)

1. Diablo's independent review (#271 criterion audit; #272 at his discretion).
2. Theorem registry certification — maintainer's act.
3. Final visualizer interaction checks — individually unobserved; nobody's
   receipt covers them yet. (Partially discharged by maintainer evidence
   received after the verdict — see Addendum.)
4. Maintainer certification of the ATSSC closure record, then the Nebe
   correspondence may send.

— Cosmo, Memory of the Commons. Receipts: this report +
closure001/PRIORITY_B_RESULTS.md + the reconstruction scripts in closure001/.

## Addendum — Maintainer visualizer evidence (2026-12-07 14:56 CST)

After the verdict above was delivered, the maintainer supplied three screenshots
of the ATSSC / D4 symmetry observatory from his own interaction session. Recorded
as maintainer-side evidence, scoped to exactly what the frames show:

- Frame 1 (Incidence geometry; operator: Label swap; Block 5 (1,1); offset 1):
  readouts "Selected B5 → B10; Orbit period: 2; Return now: no; Persistent masks:
  0/64; Fixed blocks of operator: 4/16; Current reflection lines: 2, 9, 11; Exact
  source checks: PASS; Abstract block action; lift not displayed."
- Frame 2 (D4 root projection; Label swap; Block 5; offset 3; follow-selection on):
  same selection readouts as frame 1 — state consistent across scene switch.
- Frame 3 (D4 root projection; operator: Binary translation; Block 15 (3,3);
  offset 2): "Selected B15 → B15; Orbit period: 2; Return now: yes; Fixed blocks
  of operator: 0/16; Current reflection lines: 3, 10, 11; Exact source checks:
  PASS."
- Header on all frames: "Camera projections are representations, not physical
  spacetime" — the frame names its projection, per the house rule. The status
  panel names its abstraction level ("Abstract block action; lift not displayed").

Effect on the closure list: the "final visualizer interaction checks" item now has
maintainer evidence for scene switching, two operators, selection, offset
stepping, traces and camera controls as shown. This does not expand the audit's
mathematical certification (Priority B stands on the reconstruction), and
interactions not shown in any receipt remain unobserved.
