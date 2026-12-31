"use strict";
const assert = require("node:assert/strict");
const { classify, classes, archiveEvidence, leanEvidence } = require("../semantic");
const cases = [
  ["Unicode identity", "ΘΛ(q) = E₄³ − 720Δ(q)", "formula"],
  ["Unicode plus sign", "ΘΛ(q) = E₄³ + 720Δ(q)", null],
  ["ASCII identity", "Theta_Lambda(q)=E4^3-720Delta(q)", "formula"],
  ["LaTeX identity", "\\Theta_{\\Lambda}(q)=E_{4}^{3}-720\\Delta(q)", "formula"],
  ["LaTeX plus sign", "\\Theta_{\\Lambda}(q)=E_{4}^{3}+720\\Delta(q)", null],
  ["Wrong coefficient", "ΘΛ(q) = E₄³ − 721Δ(q)", null],
  ["Wrong domain", "∀ q ∈ ℝ, ΘΛ(q) = E₄³ − 720Δ(q)", null],
  ["Known term in unknown expression", "Leech lattice ^ 4", null],
  ["Standalone ambiguity", "λ", null],
];
for (const [label, text, expected] of cases) {
  assert.equal(classify(text).id, expected, label);
  console.log("PASS " + label);
}
assert.equal(classify("λ", "eigenvalue of matrix").classification, classes.inferred);
assert.equal(classify("Grand Riemann Hypothesis").classification, classes.conjecture);
assert.equal(archiveEvidence(null, "Leech lattice").status, "unavailable");
const sample = { leanVersion: "4.35.0", mathlibCommit: "a".repeat(40),
  declarations: [{ name: "Nat.add_comm", statement: "n + m = m + n", module: "Mathlib.Data.Nat.Basic", axioms: [] }] };
assert.equal(leanEvidence(sample, "Nat.add_comm").classification, classes.retrieved);
assert.equal(leanEvidence(sample, "nat.add_comm").status, "missing");
assert.equal(leanEvidence(sample, "n + m = m + n").status, "missing");
console.log("PASS classifications, unavailable archive, and exact declaration boundary");
