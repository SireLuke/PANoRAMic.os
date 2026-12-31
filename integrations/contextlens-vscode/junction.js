(function (root, factory) {
  if (typeof module !== "undefined" && module.exports) module.exports = factory(require("./core"), require("./policy"), require("./visual-data.json"));
  else root.ContextLensJunction = factory(root.ContextLensCore, root.ContextLensPolicy, root.ContextLensVisualData);
})(globalThis, function (core, policy, visuals) {
  "use strict";

  const provider = { id: "contextlens.local-junction", version: "0.1.0", runtime: "local-adapter" };
  const ledgerSchema = "pan.contextlens.evidence/v1";
  if (!core.D.e8) core.D.e8 = {
    name: "E₈ lattice", aliases: ["e₈ lattice", "e8 lattice", "e₈", "e8"],
    p: ["The even unimodular lattice of rank eight.",
      "Its 240 norm-two roots form the E₈ root system.",
      "The local registry generates integral pairs and even-parity half-sign vectors.",
      "Use the View Ladder projection to compare the registered roots.",
      "The projection is a view of exact roots. Coordinates can overlap in two dimensions."],
    rel: [], source: null
  };
  const macro = new Map(Object.entries({
    Theta: "Θ", Lambda: "Λ", Delta: "Δ", lambda: "λ", pi: "π",
    forall: "∀", exists: "∃", in: "∈", notin: "∉", le: "≤", leq: "≤",
    ge: "≥", geq: "≥", neq: "≠", implies: "⇒", cdot: "·", times: "×"
  }));
  const subs = "₀₁₂₃₄₅₆₇₈₉";
  const supers = "⁰¹²³⁴⁵⁶⁷⁸⁹";
  const greek = new Set(["Θ", "Λ", "Δ", "λ", "π"]);
  const domains = new Set(["ℕ", "ℤ", "ℚ", "ℝ", "ℂ"]);
  const relation = new Map(Object.entries({ "=": "=", "≠": "≠", "!=": "≠", "<": "<", ">": ">",
    "≤": "≤", "≥": "≥", "<=": "≤", ">=": "≥", "∈": "∈", "∉": "∉" }));
  const arithmetic = new Map(Object.entries({ "+": ["+", 10], "-": ["−", 10], "−": ["−", 10],
    "*": ["×", 20], "×": ["×", 20], "·": ["×", 20], "/": ["/", 20], "÷": ["/", 20] }));

  function tokenize(raw) {
    const pattern = /\s+|\\mathbb\s*\{[NZQRC]\}|\\[A-Za-z]+|\d+(?:\.\d+)?|[A-Za-z][A-Za-z0-9]*|[₀-₉]+|[⁰¹²³⁴⁵⁶⁷⁸⁹]+|<=|>=|!=|=>|[ΘΛΔλπℕℤℚℝℂ∀∃∈∉⇒≤≥≠+−×·÷*/^_=<>(){},:;\-]/uy;
    const tokens = [];
    const mathbb = { N: "ℕ", Z: "ℤ", Q: "ℚ", R: "ℝ", C: "ℂ" };
    while (pattern.lastIndex < raw.length) {
      const token = pattern.exec(raw)?.[0];
      if (!token) throw Error("Unsupported token");
      if (!token.trim()) continue;
      if (tokens.length >= 120) throw Error("Token limit");
      if (token.startsWith("\\mathbb")) tokens.push(mathbb[token.at(-2)]);
      else if (token.startsWith("\\")) {
        const value = macro.get(token.slice(1));
        if (!value) throw Error("Unsupported LaTeX command");
        tokens.push(value);
      } else if (/^[₀-₉]/u.test(token) || /^[⁰¹²³⁴⁵⁶⁷⁸⁹]/u.test(token)) {
        const alphabet = subs.includes(token[0]) ? subs : supers;
        tokens.push(alphabet === subs ? "_" : "^", [...token].map(c => alphabet.indexOf(c)).join(""));
      } else if (token === "Θ") {
        if (raw[pattern.lastIndex] === "Λ") { tokens.push("Θ", "_", "Λ"); pattern.lastIndex++; }
        else tokens.push(token);
      } else tokens.push(token);
    }
    return tokens;
  }

  function parse(raw) {
    if (typeof raw !== "string" || !raw.trim() || raw.length > 500) return { status: "unsupported", reason: "Input limit" };
    try {
      const tokens = tokenize(raw);
      let offset = 0;
      let depth = 0;
      const peek = () => tokens[offset];
      const take = () => tokens[offset++];
      function expect(value) { if (take() !== value) throw Error("Expected " + value); }
      const isName = value => typeof value === "string" && (/^[A-Za-z][A-Za-z0-9]*$/.test(value) || greek.has(value) || domains.has(value));
      const isNumber = value => typeof value === "string" && /^\d+(?:\.\d+)?$/.test(value);
      function atom() {
        const token = take();
        if (isNumber(token)) return { type: "constant", value: token };
        if (isName(token)) return { type: domains.has(token) ? "domain" : token === "π" ? "constant" : "variable", value: token };
        if (token === "(" || token === "{") {
          const inner = expression(0);
          expect(token === "(" ? ")" : "}");
          return token === "{" ? inner : { type: "group", expression: inner };
        }
        if (token === "+" || token === "-" || token === "−") return { type: "unary", operator: token === "+" ? "+" : "−", argument: expression(24) };
        if (token === "∀" || token === "∃") {
          const variable = take();
          if (!isName(variable) || domains.has(variable) || variable === "π") throw Error("Invalid bound variable");
          expect("∈");
          const domain = atom();
          if (domain.type !== "domain") throw Error("Unsupported quantifier domain");
          if (![",", ":"].includes(take())) throw Error("Missing quantifier separator");
          return { type: "quantifier", operator: token, variable, domain, predicate: expression(0) };
        }
        throw Error("Expected expression");
      }
      function expression(min) {
        if (++depth > 24) throw Error("Nesting limit");
        let left = atom();
        while (offset < tokens.length) {
          const token = peek();
          if (token === "_" && min <= 40) {
            take();
            left = { type: "index", base: left, index: atom() };
          } else if (token === "(" && min <= 35 && ["variable", "index", "call"].includes(left.type)) {
            take();
            const args = [expression(0)];
            while (peek() === ",") { take(); args.push(expression(0)); }
            expect(")");
            left = { type: "call", callee: left, args };
          } else if (token === "^" && min <= 30) {
            take();
            left = { type: "power", base: left, exponent: expression(30) };
          } else if (relation.has(token) && min <= 5) {
            if (left.type === "relation") throw Error("Group chained relations explicitly");
            take();
            left = { type: "relation", operator: relation.get(token), left, right: expression(6) };
          } else if ((token === "⇒" || token === "=>") && min <= 3) {
            take();
            left = { type: "relation", operator: "⇒", left, right: expression(3) };
          } else {
            const implicit = ["constant", "group"].includes(left.type) && (isName(token) || token === "(");
            const op = implicit ? ["×", 20] : arithmetic.get(token);
            if (!op || min > op[1]) break;
            if (!implicit) take();
            left = { type: "operator", operator: op[0], left, right: expression(op[1] + 1) };
          }
        }
        depth--;
        return left;
      }
      let tree = expression(0);
      if (peek() === ";") {
        const assumptions = [];
        while (peek() === ";") {
          take();
          assumptions.push(expression(0));
        }
        tree = { type: "statement", expression: tree, assumptions };
      }
      if (offset !== tokens.length) throw Error("Unconsumed tokens");
      return { status: "structured", tree };
    } catch (error) { return { status: "unsupported", reason: error.message }; }
  }

  function inspect(request) {
    if (request?.trigger !== "explicit" || typeof request.text !== "string" ||
        request.text.length > 500 || !request.text.trim()) {
      return { conceptId: null, classification: policy.classes.unresolved, alternatives: [],
        structure: null, abstention: "Explicit bounded selection required." };
    }
    const text = request.text.trim();
    const context = typeof request.context === "string" ? request.context.slice(0, 1200) : "";
    const structure = /[=≠≤≥<>∀∃∈∉⇒+−×÷^₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹\\()]/u.test(text) && !/^e[8₈] lattice$/i.test(text) ? parse(text) : null;
    let resolved = policy.classify(text, context);
    // A registered term may include a symbol or index. A structured unknown stays unknown.
    if (structure?.status === "structured" && !core.matchLeechIdentity(text) && resolved.id !== "formula" &&
        !core.D[resolved.id]?.aliases.some(alias => alias.normalize("NFKC").toLowerCase() === text.normalize("NFKC").toLowerCase())) {
      resolved = { id: null, classification: policy.classes.unresolved, alternatives: [] };
    }
    const node = resolved.id ? core.D[resolved.id] : null;
    return { conceptId: resolved.id, classification: resolved.classification, alternatives: resolved.alternatives,
      interpretation: node ? node.p[0] : null, structure,
      source: node ? (resolved.id === "e8"
        ? { id: "contextlens:junction-catalog/1:e8", revision: "junction-catalog/1" }
        : { id: "contextlens:0.2.1:" + resolved.id, revision: "0.2.1" }) : null,
      visualization: visuals[resolved.id] ?? null,
      abstention: resolved.id ? null : "No supported interpretation established." };
  }

  function indexEvidence(item) {
    if (!item || typeof item.id !== "string" || typeof item.statement !== "string") return null;
    return { id: item.id, revision: item.version ?? null,
      classification: policy.classes.retrieved, verification: "unverified-index",
      statement: item.statement, limitation: "Index claims are data. Verification requires an independent receipt." };
  }

  function canonical(value) {
    if (Array.isArray(value)) return "[" + value.map(canonical).join(",") + "]";
    if (value && typeof value === "object") return "{" + Object.keys(value).sort()
      .map(key => JSON.stringify(key) + ":" + canonical(value[key])).join(",") + "}";
    return JSON.stringify(value);
  }
  async function sha256(value) {
    const hash = new Uint8Array(await globalThis.crypto.subtle.digest("SHA-256", new TextEncoder().encode(canonical(value))));
    return Array.from(hash, byte => byte.toString(16).padStart(2, "0")).join("");
  }
  async function record(request, result, relations = {}) {
    const included = request?.trigger === "explicit" && request.privacy === "include" &&
      typeof request.text === "string" && request.text.length <= 500;
    const ids = value => Array.isArray(value) ? [...new Set(value.filter(id => Object.hasOwn(core.D, id)))].slice(0, 3) : [];
    const payload = {
      schema: ledgerSchema, provider, conceptId: result.conceptId,
      privacy: included ? "included" : "redacted",
      original: included ? request.text : null,
      normalized: included ? result.structure?.tree ?? result.conceptId : result.conceptId,
      interpretation: result.interpretation ?? null,
      assumptions: result.conceptId === "formula" ? ["Standard E₄ and Δ normalizations", "q = exp(2πiτ)"] :
        included && result.structure?.tree?.type === "quantifier" ? [result.structure.tree.variable + " ∈ " + result.structure.tree.domain.value] :
          included && result.structure?.tree?.type === "statement" ? result.structure.tree.assumptions.map(canonical) : [],
      source: result.source ?? null, classification: result.classification,
      verification: { method: "catalog-resolution", status: "unverified" },
      uncertainty: { abstention: result.abstention, alternatives: result.alternatives },
      limitations: ["Bounded syntax and catalog association. No theorem execution."],
      relationships: { parent: Object.hasOwn(core.D, relations.parent) ? relations.parent : null, children: ids(relations.children) }
    };
    return { ...payload, receiptHash: await sha256(payload) };
  }
  async function verifyReceipt(record) {
    const { receiptHash, ...payload } = record;
    return record.schema === ledgerSchema && receiptHash === await sha256(payload);
  }
  return { inspect, parse, indexEvidence, record, verifyReceipt, provider };
});
