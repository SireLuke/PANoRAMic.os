"use strict";

const fs = require("node:fs/promises");
const path = require("node:path");
const core = require("./core");
const junction = require("./junction");
const { classes } = require("./policy");
function classify(text, context = "") {
  const packet = junction.inspect({trigger: "explicit", text, context});
  return {id: packet.conceptId, alternatives: packet.alternatives, classification: packet.classification};
}

async function readIndex(file, schema) {
  if (typeof file !== "string" || !/^[a-z]:[\\/]/i.test(file) && !file.startsWith("/")) return null;
  if (!path.isAbsolute(file) || file.startsWith("//") || file.startsWith("\\\\")) return null;
  let handle;
  try {
    const canonical = await fs.realpath(file);
    if (canonical.startsWith("\\\\") || canonical.startsWith("//")) return null;
    handle = await fs.open(canonical, "r");
    const stat = await handle.stat();
    if (!stat.isFile() || stat.size > 32768) return null;
    const bytes = Buffer.alloc(32769);
    const { bytesRead } = await handle.read(bytes, 0, bytes.length, 0);
    if (bytesRead > 32768) return null;
    const value = JSON.parse(bytes.subarray(0, bytesRead).toString("utf8").replace(/^\uFEFF/, ""));
    return value?.schema === schema ? value : null;
  } catch { return null; }
  finally { await handle?.close(); }
}

const bounded = (value, limit) => typeof value === "string" && value.length > 0 && value.length <= limit;

function archiveEvidence(index, query) {
  if (!bounded(index?.archiveVersion, 250) || !Array.isArray(index.queries) || !Array.isArray(index.articles)) return { status: "unavailable" };
  const ids = index.queries.find(row => row && typeof row.query === "string" && row.query.toLowerCase() === query.toLowerCase())?.ids;
  const first = Array.isArray(ids) && ids.slice(0, 5).find(id => bounded(id, 500) && id.startsWith("kiwix:"));
  const article = first && index.articles.find(row => row?.id === first && bounded(row.title, 350) && bounded(row.text, 8000));
  return article ? { status: "found", classification: classes.retrieved, provider: "Kiwix",
    id: article.id, version: index.archiveVersion, title: article.title, statement: article.text, truncated: article.truncated === true } : { status: "missing" };
}

function leanEvidence(index, query) {
  if (!bounded(index?.leanVersion, 100) || !/^[0-9a-f]{40}$/i.test(index.mathlibCommit) || !Array.isArray(index.declarations)) return { status: "unavailable" };
  const item = index.declarations.find(row => row?.name === query && bounded(row.statement, 4000) &&
    bounded(row.module, 250) && Array.isArray(row.axioms) && row.axioms.every(axiom => bounded(axiom, 250)));
  return item ? { status: "found", classification: classes.retrieved, provider: "Lean index",
    id: "lean:" + index.mathlibCommit + ":" + item.name, version: index.leanVersion, mathlibCommit: index.mathlibCommit,
    title: item.name, statement: item.statement, module: item.module, axioms: item.axioms,
    scope: "Exact entry from an unverified index. The index alone does not verify this declaration." } : { status: "missing" };
}

async function evidence(query, config, trusted) {
  if (!trusted) return { kiwix: { status: "restricted" }, lean: { status: "restricted" } };
  const [archive, lean] = await Promise.all([readIndex(config.kiwix, "contextlens.kiwix/v1"), readIndex(config.lean, "contextlens.lean/v1")]);
  return { kiwix: archiveEvidence(archive, query), lean: leanEvidence(lean, query) };
}

module.exports = { core, classes, classify, evidence, archiveEvidence, leanEvidence };
