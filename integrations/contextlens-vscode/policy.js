(function(root,factory){
  if(typeof module!=="undefined"&&module.exports)module.exports=factory(require("./core"));
  else root.ContextLensPolicy=factory(root.ContextLensCore);
})(globalThis,function(core){
const classes = {
  curated: "Curated reference",
  retrieved: "Retrieved knowledge",
  inferred: "Inferred interpretation",
  computational: "Computationally checked result",
  formal: "Formally checked declaration",
  conjecture: "Unverified conjecture",
  unresolved: "Unresolved expression",
};

function classify(text, context = "") {
  const raw = text.trim();
  if (!raw || raw.length > 500) return { id: null, alternatives: [], classification: classes.unresolved };
  // Translate this single supported LaTeX spelling through the existing matcher.
  // An unrecognized expression stays intact and never becomes a fuzzy term match.
  const latex = /^\\Theta\s*_\s*(?:\{\s*\\Lambda\s*\}|\\Lambda)\s*\(\s*q\s*\)\s*=\s*E\s*_\s*(?:\{\s*4\s*\}|4)(?:\s*\(\s*q\s*\))?\s*\^\s*(?:\{\s*3\s*\}|3)\s*([-−+])\s*720\s*\\Delta\s*\(\s*q\s*\)$/.exec(raw);
  const candidate = latex ? "ΘΛ(q)=E₄³" + latex[1] + "720Δ(q)" : raw;
  const identity = core.matchLeechIdentity(candidate);
  if (!identity && /[=≠≤≥<>∀∃∄∈∉⇒⇔\\{}+−×÷^∑∏∫⊂⊆]/u.test(raw)) {
    return { id: null, alternatives: [], classification: classes.unresolved };
  }
  const result = core.resolve(candidate, context);
  const normalize = value => value.normalize("NFKC").toLowerCase().trim();
  const literal = identity || (result.id && core.D[result.id].aliases.some(alias => normalize(alias) === normalize(raw))
    && core.resolve(raw).id === result.id);
  return { id: result.id, alternatives: result.alternatives,
    classification: !result.id ? classes.unresolved : result.id === "riemann" ? classes.conjecture : literal ? classes.curated : classes.inferred };
}

return {classes,classify};
});
