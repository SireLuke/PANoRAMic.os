"use strict";

const vscode = acquireVsCodeApi();
const panel = document.querySelector("#panel");
const el = (tag, value, className) => {
  const element = document.createElement(tag);
  if (value !== undefined) element.textContent = value;
  if (className) element.className = className;
  return element;
};
function button(title, message) {
  const element = el("button", title);
  element.type = "button";
  element.addEventListener("click", () => vscode.postMessage(message));
  return element;
}
function controls(title, items, type, className) {
  const container = el("section");
  container.setAttribute("aria-label", title);
  const row = el("div", undefined, className);
  for (const item of items) {
    const action = button(item.name, { type, id: item.id });
    action.disabled = item.disabled === true;
    row.append(action);
  }
  container.append(el("h2", title), row);
  return container;
}
function showEvidence(provider, item) {
  const article = el("section", undefined, "evidence");
  article.append(el("h2", item.title ?? provider));
  if (item.status !== "found") {
    const labels = { unavailable: "Local index unavailable.", missing: "No exact match in the local index.", restricted: "Disabled in Restricted Mode." };
    article.append(el("p", labels[item.status]));
    return article;
  }
  article.append(el("p", item.classification, "classification"), el("pre", item.statement),
    el("p", [item.id, item.version, item.module, item.truncated ? "Excerpt" : null].filter(Boolean).join(" · "), "source"));
  if (item.scope) article.append(el("p", item.scope));
  if (item.axioms) article.append(el("p", item.axioms.length ? "Reported axioms: " + item.axioms.join(", ") : "No reported axiom dependencies."));
  return article;
}
window.addEventListener("message", event => {
  const state = event.data.model;
  if (!state) return;
  panel.style.setProperty("--opacity", String(state.opacity / 100));
  panel.replaceChildren();
  if (state.root.length) panel.append(controls("Pinned blades", state.root, "blade", "rail"));
  const node = state.active;
  if (!node) {
    panel.append(el("p", "Select text in the editor, then choose Explain Selection.", "activation"));
    vscode.postMessage({ type: "rendered", empty: true });
    return;
  }
  if (state.trail.length) panel.append(controls("Breadcrumb", state.trail, "blade", "trail"));
  panel.append(el("h1", node.name), el("p", node.classification, "classification"));
  if (node.selection) panel.append(el("pre", node.selection));
  if (node.sourceId) panel.append(el("p", node.sourceId, "source"));
  const pins = el("section", undefined, "depth");
  pins.setAttribute("aria-label", "Context depth");
  for (const [i, label] of state.labels.entries()) {
    const action = button(label, { type: "depth", depth: i + 1 });
    action.prepend(el("i", String(i + 1)));
    action.setAttribute("aria-pressed", String(node.depth === i + 1));
    pins.append(action);
  }
  panel.append(pins, el("p", node.p[node.depth - 1]));
  if (state.canPin) { const section = el("section"); section.append(button("Pin context", { type: "pin" })); panel.append(section); }
  if (state.alternatives.length) panel.append(controls("Possible interpretations", state.alternatives, "alternative", "relations"));
  if (state.relations.length) panel.append(controls("Related concepts", state.relations, "branch", "relations"));
  if (state.trail.length) panel.append(controls("Child blades (" + state.children.length + "/3)", state.children, "blade", "rail"));
  if (node.providers) panel.append(showEvidence("Kiwix", node.providers.kiwix), showEvidence("Lean / Mathlib", node.providers.lean));
  if (node.definitions?.length) {
    const section = el("section");
    section.append(el("h2", "Language-service definitions"));
    for (const definition of node.definitions) section.append(el("p", definition.title + " · line " + definition.line));
    panel.append(section);
  }
  if (state.junction) ContextLensJunctionView.render(panel, state.junction, null);
  if (state.receipt) {
    const ledger = el("details");
    ledger.append(el("summary", "Redacted evidence receipt"), el("pre", JSON.stringify(state.receipt, null, 2)));
    panel.append(ledger);
  }
  vscode.postMessage({ type: "rendered", concept: state.junction?.conceptId, classification: state.junction?.classification, depthCount: pins.children.length, opacity: getComputedStyle(panel).getPropertyValue("--opacity").trim(),
    ascending: getComputedStyle(pins).flexDirection === "column-reverse", activeDepth: node.depth });
});
vscode.postMessage({ type: "ready" });
