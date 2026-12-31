"use strict";

const vscode = require("vscode");
const { randomBytes } = require("node:crypto");
const { performance } = require("node:perf_hooks");
const { core, classes, classify, evidence } = require("./semantic");

const key = "contextlens.workspace.v1";
const junction = require("./junction");
const languages = ["python", "rust", "markdown", "lean", "lean4", "plaintext"];
const config = () => vscode.workspace.getConfiguration("panContextLens");
const limit = 120;

async function activate(context) {
  const started = performance.now();
  const storage = context.storageUri;
  const file = storage && vscode.Uri.joinPath(storage, "blades.json");
  let ws = context.workspaceState.get(key, core.makeWorkspace());
  if (file) {
    try {
      if ((await vscode.workspace.fs.stat(file)).size < 262144) {
        const saved = JSON.parse(Buffer.from(await vscode.workspace.fs.readFile(file)).toString("utf8"));
        if (saved?.version === 1 && Array.isArray(saved.roots) && saved.blades) ws = saved;
      }
    } catch { /* A workspace starts without a persisted graph. */ }
  }
  let preview = null;
  let generation = 0;
  let view;
  let pending = Promise.resolve();
  let beforeRead;
  let uiReceipt;

  const current = () => preview ?? (ws.blades[ws.active] ? {
    ...ws.blades[ws.active].node, depth: ws.blades[ws.active].depth, pinned: true
  } : null);
  function model() {
    const node = current();
    const blade = node?.pinned ? ws.blades[ws.active] : null;
    const packet = node && (node.junction ?? junction.inspect({ trigger: "explicit", text: node.name }));
    return { junction: packet, receipt: node?.receipt, labels: core.labels, opacity: core.opacity(config().get("opacity")), active: node,
      canPin: !!node?.id && !blade && Object.keys(ws.blades).length < limit,
      root: ws.roots.filter(id => ws.blades[id]).map(id => ({ id, name: ws.blades[id].node.name })),
      trail: blade ? core.path(ws, blade.id).map(id => ({ id, name: ws.blades[id].node.name })) : [],
      children: blade?.children.map(id => ({ id, name: ws.blades[id].node.name })) ?? [],
      relations: (node?.rel ?? []).map(id => ({ id, name: core.D[id].name,
        disabled: !!blade && (blade.children.length >= 3 || Object.keys(ws.blades).length >= limit)
          && !blade.children.some(child => ws.blades[child].node.id === id) })),
      alternatives: (node?.alternatives ?? []).filter(id => id !== node?.id && core.D[id]).map(id => ({ id, name: core.D[id].name })),
      trusted: vscode.workspace.isTrusted };
  }
  function publish() { if (view) void view.webview.postMessage({ model: model() }); }
  function catalog(id, classification) {
    const { name, p, rel } = core.D[id];
    return { id, name, p, rel, classification: classification ?? (id === "riemann" ? classes.conjecture : classes.curated),
      sourceId: id === "e8" ? "contextlens:junction-catalog/1:e8" : "contextlens:0.2.1:" + id,
      sourceVersion: id === "e8" ? "junction-catalog/1" : "0.2.1" };
  }
  async function save() {
    const serialized = JSON.stringify(ws);
    if (!file) {
      await context.workspaceState.update(key, JSON.parse(serialized));
      return;
    }
    await vscode.workspace.fs.createDirectory(storage);
    const temporary = vscode.Uri.joinPath(storage, "blades-" + randomBytes(8).toString("hex") + ".tmp");
    await vscode.workspace.fs.writeFile(temporary, Buffer.from(serialized));
    try { await vscode.workspace.fs.rename(temporary, file, { overwrite: true }); }
    catch (error) {
      await vscode.workspace.fs.delete(temporary).catch(() => {});
      throw error;
    }
  }
  async function dispatch(message) {
    const node = current();
    if (message?.type === "ready") { publish(); return; }
    if (!node) return;
    const blade = node.pinned ? ws.blades[ws.active] : null;
    switch (message.type) {
      case "depth":
        if (!Number.isInteger(message.depth) || message.depth < 1 || message.depth > 5) return;
        if (blade) { blade.depth = message.depth; await save(); }
        else preview.depth = message.depth;
        break;
      case "pin":
        if (!node.id || blade || Object.keys(ws.blades).length >= limit) return;
        // Keep only public catalog references and presentation state on disk.
        core.addBlade(ws, catalog(node.id, node.classification));
        ws.blades[ws.active].depth = node.depth;
        preview = null;
        await save();
        break;
      case "blade":
        if (!Object.hasOwn(ws.blades, message.id)) return;
        ws.active = message.id;
        preview = null;
        await save();
        break;
      case "alternative":
        if (!preview?.alternatives?.includes(message.id) || !Object.hasOwn(core.D, message.id)) return;
        preview = { ...catalog(message.id, classes.inferred), depth: 1 };
        break;
      case "branch": {
        if (!node.rel.includes(message.id) || !Object.hasOwn(core.D, message.id)) return;
        if (blade) {
          const existing = blade.children.find(id => ws.blades[id].node.id === message.id);
          if (existing) ws.active = existing;
          else if (Object.keys(ws.blades).length >= limit || !core.addBlade(ws, catalog(message.id), blade.id)) return;
          await save();
        } else preview = { ...catalog(message.id), depth: 1 };
        break;
      }
      default: return;
    }
    publish();
  }
  function invalidate(clear = false) {
    generation++;
    if (clear && preview) { preview = null; publish(); }
  }
  function open() {
    if (view) { view.show(true); return; }
    return vscode.commands.executeCommand("panContextLens.blades.focus");
  }
  async function explain() {
    const editor = vscode.window.activeTextEditor;
    if (!editor || editor.selections.length !== 1 || editor.selection.isEmpty) return "empty";
    const { document, selection } = editor;
    const version = document.version;
    const request = ++generation;
    const raw = selection.end.line - selection.start.line > 12 ? "" : document.getText(selection).trim();
    if (!raw || raw.length > 500) {
      void vscode.window.showInformationMessage("Select at most 500 characters in up to 13 lines.");
      return "oversize";
    }
    const line = document.lineAt(selection.start.line).text.slice(0, 1200);
    const trusted = vscode.workspace.isTrusted;
    const settings = config();
    const semanticRequest = { trigger: "explicit", text: raw, context: line };
    const packet = junction.inspect(semanticRequest);
    const receipt = await junction.record(semanticRequest, packet);
    const resolved = { id: packet.conceptId, alternatives: packet.alternatives, classification: packet.classification };
    const [providers, definitions] = await Promise.all([
      evidence(raw, { kiwix: settings.get("kiwixIndex"), lean: settings.get("leanIndex") }, trusted),
      trusted && settings.get("symbolDefinitions") && /^[\p{L}_][\p{L}\p{N}_.:]*$/u.test(raw)
        ? definitionEvidence(document.uri, selection.start) : []
    ]);
    if (beforeRead) await beforeRead();
    if (request !== generation || vscode.window.activeTextEditor !== editor || document.isClosed ||
      editor.document !== document || document.version !== version || !editor.selection.isEqual(selection)) return "stale";
    preview = { ...(resolved.id ? catalog(resolved.id, resolved.classification) : core.node(null, "Unresolved expression", "")),
      classification: resolved.classification, alternatives: resolved.alternatives, depth: 1,
      selection: raw, providers, definitions, junction: packet, receipt };
    publish();
    await open();
    return "shown";
  }

  context.subscriptions.push(
    vscode.commands.registerCommand("panContextLens.explain", explain),
    vscode.commands.registerCommand("panContextLens.open", open),
    vscode.window.onDidChangeActiveTextEditor(() => invalidate(true)),
    vscode.workspace.onDidChangeTextDocument(event => { if (event.document === vscode.window.activeTextEditor?.document) invalidate(true); }),
    vscode.window.onDidChangeTextEditorSelection(() => invalidate()),
    vscode.workspace.onDidChangeWorkspaceFolders(() => invalidate(true)),
    vscode.workspace.onDidGrantWorkspaceTrust(() => invalidate(true)),
    vscode.workspace.onDidChangeConfiguration(event => { if (event.affectsConfiguration("panContextLens")) { invalidate(true); publish(); } }),
    vscode.languages.registerHoverProvider(languages.map(language => ({ language })), {
      provideHover(document, position, token) {
        if (!config().get("hover") || token.isCancellationRequested) return;
        const range = document.getWordRangeAtPosition(position, /[A-Za-z0-9_Α-ω₀-₉]+/);
        if (!range || range.end.character - range.start.character > 80) return;
        const result = classify(document.getText(range), document.lineAt(position).text.slice(0, 1200));
        if (!result.id) return;
        const node = catalog(result.id, result.classification);
        const content = new vscode.MarkdownString();
        content.appendText(node.name + " • " + node.classification + "\n\n" + node.p[0]);
        return new vscode.Hover(content, range);
      }
    }),
    vscode.window.registerWebviewViewProvider("panContextLens.blades", {
      resolveWebviewView(panel) {
        view = panel;
        const media = vscode.Uri.joinPath(context.extensionUri, "media");
        const { webview } = panel;
        webview.options = { enableScripts: true, localResourceRoots: [media] };
        const nonce = randomBytes(18).toString("base64");
        const uri = filename => webview.asWebviewUri(vscode.Uri.joinPath(media, filename));
        const messages = webview.onDidReceiveMessage(message => {
          if (context.extensionMode === vscode.ExtensionMode.Test && message?.type === "rendered") uiReceipt = message;
          pending = pending.then(() => dispatch(message)).catch(() => void vscode.window.showErrorMessage("ContextLens could not update its workspace state."));
        });
        panel.onDidDispose(() => { if (view === panel) view = undefined; messages.dispose(); });
        webview.html = `<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src ${webview.cspSource}; script-src 'nonce-${nonce}'">
<link rel="stylesheet" href="${uri("panel.css")}"><main id="panel" aria-label="ContextLens blades"></main>
<script nonce="${nonce}" src="${uri("junction-view.js")}"></script>
<script nonce="${nonce}" src="${uri("panel.js")}"></script></html>`;
      }
    })
  );
  if (context.extensionMode === vscode.ExtensionMode.Test) {
    return { model, dispatch, activationMs: performance.now() - started,
      setBarrier: value => { beforeRead = value; }, getUiReceipt: () => uiReceipt };
  }
}

async function definitionEvidence(uri, position) {
  let timeout;
  try {
    const locations = await Promise.race([
      vscode.commands.executeCommand("vscode.executeDefinitionProvider", uri, position),
      new Promise(resolve => { timeout = setTimeout(() => resolve([]), 800); })
    ]);
    return (Array.isArray(locations) ? locations : []).slice(0, 4).flatMap(item => {
      const target = item.targetUri ?? item.uri;
      const range = item.targetSelectionRange ?? item.range;
      return target?.scheme === "file" && vscode.workspace.getWorkspaceFolder(target) && range ?
        [{ title: target.path.split("/").at(-1), line: range.start.line + 1, classification: "Language-service definition" }] : [];
    });
  } catch { return []; }
  finally { clearTimeout(timeout); }
}

module.exports = { activate };
