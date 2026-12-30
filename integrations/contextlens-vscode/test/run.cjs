"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const vscode = require("vscode");
const { classify, classes } = require("../semantic");
const pause = ms => new Promise(resolve => setTimeout(resolve, ms));

async function until(fn, description) {
  for (let i = 0; i < 90; i++) {
    if (await fn()) return;
    await pause(70);
  }
  throw Error("Timed out: " + description);
}

exports.run = async function () {
  const phase = process.env.PAN_VSC_PHASE;
  const output = process.env.PAN_VSC_RECEIPT;
  const checks = [];
  const record = (name, fields = {}) => checks.push({ name, ...fields });
  const workspace = vscode.workspace.workspaceFolders[0].uri;
  const settings = vscode.workspace.getConfiguration("panContextLens");
  const update = (name, value) => settings.update(name, value, vscode.ConfigurationTarget.Global);
  const extension = vscode.extensions.getExtension("sireluke.pan-contextlens");
  let started, api, mem;
  async function select(file, text, expectedLanguage) {
    const document = await vscode.workspace.openTextDocument(vscode.Uri.joinPath(workspace, file));
    assert.equal(document.languageId, expectedLanguage);
    const editor = await vscode.window.showTextDocument(document, { preview: false });
    const offset = document.getText().indexOf(text);
    assert.ok(offset >= 0, text);
    editor.selection = new vscode.Selection(document.positionAt(offset), document.positionAt(offset + text.length));
    editor.revealRange(editor.selection);
    await pause(120);
    return editor;
  }
  async function explain(file, text, language) {
    await select(file, text, language);
    const begin = performance.now();
    assert.equal(await vscode.commands.executeCommand("panContextLens.explain"), "shown");
    return { active: api.model().active, elapsedMs: performance.now() - begin };
  }
  try {
    mem = process.memoryUsage();
    started = performance.now();
    api = await extension.activate();
    record("Extension Development Host", { phase, version: vscode.version, trusted: vscode.workspace.isTrusted, pid: process.pid,
      activateHookMs: api.activationMs, activationAwaitMs: performance.now() - started, memoryBeforeActivation: mem });
    if (phase === "primary") {
      assert.ok(vscode.workspace.isTrusted);
      await update("kiwixIndex", "");
      await update("leanIndex", "");
      await update("hover", false);
      const first = await explain("sample.py", "Leech lattice", "python");
      assert.equal(first.active.id, "leech");
      assert.equal(first.active.providers.kiwix.status, "unavailable");
      assert.equal(first.active.providers.lean.status, "unavailable");
      record("Python natural-language selection and offline fallback", { elapsedMs: first.elapsedMs });

      const unicode = await explain("sample.rs", "ΘΛ(q) = E₄³ − 720Δ(q)", "rust");
      assert.equal(unicode.active.id, "formula");
      const plus = await explain("sample.rs", "ΘΛ(q) = E₄³ + 720Δ(q)", "rust");
      assert.equal(plus.active.classification, classes.unresolved);
      const minusLatex = "\\Theta_{\\Lambda}(q) = E_{4}^{3} - 720\\Delta(q)";
      const latex = await explain("notes.md", minusLatex, "markdown");
      assert.equal(latex.active.id, "formula");
      assert.equal(latex.active.selection, minusLatex);
      assert.equal((await explain("notes.md", minusLatex.replace(" - ", " + "), "markdown")).active.classification, classes.unresolved);
      const unknown = await explain("notes.md", "∀ x ∈ ℝ, x > 0 ⇒ Ω(x) ≠ 0", "markdown");
      assert.equal(unknown.active.classification, classes.unresolved);
      const ambiguous = await explain("notes.md", "λ", "markdown");
      assert.equal(ambiguous.active.classification, classes.unresolved);
      assert.equal(ambiguous.active.alternatives.length, 3);
      assert.equal(classify("λ", "eigenvalue of matrix").classification, classes.inferred);
      record("Unicode, LaTeX sign mutations, quantifier/domain structure, unknown and ambiguous notation", { unicodeMs: unicode.elapsedMs, latexMs: latex.elapsedMs });

      await update("kiwixIndex", process.env.PAN_VSC_KIWIX);
      await update("leanIndex", process.env.PAN_VSC_LEAN);
      await pause(150);
      const archive = (await explain("sample.py", "Leech lattice", "python")).active.providers.kiwix;
      assert.equal(archive.status, "found"); assert.ok(archive.id.startsWith("kiwix:"));
      const leanExtension = vscode.extensions.getExtension("leanprover.lean4");
      assert.ok(leanExtension);
      await leanExtension.activate();
      const formal = (await explain("Sample.lean", "Nat.add_comm", "lean4")).active;
      assert.equal(formal.id, null);
      assert.equal(formal.providers.lean.status, "found");
      assert.match(formal.providers.lean.statement, /n \+ m = m \+ n/);
      const noEvidence = await explain("Sample.lean", "Nat.add_commx", "lean4");
      assert.equal(noEvidence.active.providers.lean.status, "missing");
      record("Kiwix and Lean exact evidence with installed Lean extension active", {
        archive: archive.id, revision: archive.version, lean: formal.providers.lean.id, leanExtension: leanExtension.packageJSON.version });

      await update("hover", true);
      assert.equal(vscode.workspace.getConfiguration("panContextLens").get("hover"), true);
      let editor = await select("notes.md", "theta", "markdown");
      const hovers = await vscode.commands.executeCommand("vscode.executeHoverProvider", editor.document.uri, editor.selection.start);
      const hoverText = items => items.flatMap(hover => hover.contents.map(content => typeof content === "string" ? content : content.value));
      const isContextLens = text => text.includes("Theta") && text.includes("Curated") && text.includes("generating");
      assert.ok(hoverText(hovers).some(isContextLens), JSON.stringify(hoverText(hovers)));
      await update("hover", false);
      const off = await vscode.commands.executeCommand("vscode.executeHoverProvider", editor.document.uri, editor.selection.start);
      assert.ok(!hoverText(off).some(isContextLens));
      record("Native hover is opt-in");

      const localDefinition = vscode.languages.registerDefinitionProvider({ language: "rust", scheme: "file" }, {
        provideDefinition(document) { return new vscode.Location(document.uri, new vscode.Position(2, 3)); }
      });
      try {
        await update("symbolDefinitions", true);
        const symbol = await explain("sample.rs", "main", "rust");
        assert.ok(symbol.active.definitions.some(location => location.title === "sample.rs" && location.line === 3));
        assert.equal(vscode.window.activeTextEditor.document.languageId, "rust");
        record("Explicit read-only VS Code definition provider");
      } finally {
        localDefinition.dispose();
        await update("symbolDefinitions", false);
      }

      editor = await select("sample.py", "Leech lattice", "python");
      for (const change of [
        async () => { await editor.edit(builder => builder.insert(editor.document.positionAt(editor.document.getText().length), "\n# edited")); },
        async () => { await select("sample.rs", "ΘΛ(q) = E₄³ − 720Δ(q)", "rust"); }
      ]) {
        let release;
        let entered = false;
        api.setBarrier(() => { entered = true; return new Promise(resolve => { release = resolve; }); });
        const pending = vscode.commands.executeCommand("panContextLens.explain");
        await until(() => entered, "selection request ready");
        await change();
        release();
        assert.equal(await pending, "stale");
        await select("sample.py", "Leech lattice", "python");
      }
      api.setBarrier(undefined);
      record("Stale requests rejected after version and active editor changes");

      await explain("sample.py", "Leech lattice", "python");
      for (let depth = 1; depth <= 5; depth++) {
        await api.dispatch({ type: "depth", depth });
        assert.equal(api.model().active.depth, depth);
      }
      await api.dispatch({ type: "pin" });
      const root = api.model().trail[0].id;
      for (const id of ["theta", "golay", "moonshine", "theta"]) {
        await api.dispatch({ type: "branch", id });
        assert.equal(api.model().trail.length, 2);
        await api.dispatch({ type: "blade", id: root });
      }
      assert.equal(api.model().children.length, 3);
      await api.dispatch({ type: "branch", id: "theta" });
      await api.dispatch({ type: "branch", id: "e4" });
      await api.dispatch({ type: "depth", depth: 5 });
      assert.deepEqual(api.model().trail.map(blade => blade.name), ["Leech lattice", "Theta series", "Eisenstein series E₄"]);
      await until(() => api.getUiReceipt()?.activeDepth === 5, "actual webview depth");
      assert.equal(api.getUiReceipt().depthCount, 5);
      assert.equal(api.getUiReceipt().ascending, true);
      assert.equal(api.getUiReceipt().opacity, "0.88");
      record("Five rendered pins, ascending order, opacity, recursive breadcrumbs and three-child cap", { ui: api.getUiReceipt() });
      await update("opacity", 61);
      await until(() => api.getUiReceipt()?.opacity === "0.61", "adjusted webview opacity");
      await update("opacity", 88);
      await until(() => api.getUiReceipt()?.opacity === "0.88", "restored default webview opacity");
      record("Webview opacity adjusts via native settings");
      const saved = api.model().trail.at(-1).id;
      const results = [];
      for (const item of require("./junction-cases.json")) {
        const selection = await explain("junction-" + item.id + ".md", item.text, "markdown");
        const p = api.model().junction;
        assert.equal(p.conceptId, item.conceptId, item.id);
        assert.equal(p.classification, item.classification, item.id);
        results.push({id:item.id,conceptId:p.conceptId,classification:p.classification,
          structure:p.structure?.status ?? "",visual:p.visualization?.kind ?? null});
        assert.equal(selection.active.receipt.original, null);
      }
      await api.dispatch({type:"blade",id:saved});
      record("Cross-platform Junction fixtures", {results});
    } else if (phase === "restart") {
      assert.equal(api.model().active.name, "Eisenstein series E₄");
      assert.equal(api.model().active.depth, 5);
      assert.equal(api.model().trail.length, 3);
      assert.equal(api.model().active.selection, undefined);
      await vscode.commands.executeCommand("panContextLens.open");
      await until(() => api.getUiReceipt()?.activeDepth === 5, "restored webview depth");
      record("Full process restart restored pinned blade, depth and breadcrumb", { trail: api.model().trail });
    } else {
      assert.equal(api.model().root.length, 0);
      if (phase === "restricted") {
        assert.equal(vscode.workspace.isTrusted, false);
        const result = (await explain("sample.py", "Leech lattice", "python")).active;
        assert.equal(result.id, "leech");
        assert.equal(result.providers.kiwix.status, "restricted");
        assert.equal(result.providers.lean.status, "restricted");
      } else assert.equal(api.model().active, null);
      record("Separate workspace isolation and Restricted Mode fallback", { restricted: phase === "restricted" });
    }
    const result = { status: "PASS", phase, pid: process.pid, checks, processMemory: process.memoryUsage() };
    await fs.writeFile(output, JSON.stringify(result, null, 2));
    if (phase === "primary" || phase === "restart") await pause(12500);
  } catch (error) {
    await fs.writeFile(output, JSON.stringify({ status: "FAIL", phase, checks, error: error.stack }, null, 2));
    throw error;
  }
};
