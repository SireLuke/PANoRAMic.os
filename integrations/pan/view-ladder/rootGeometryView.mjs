import { projectRootSnapshot, ROOT_GEOMETRY_SCHEMA } from "./rootGeometryProjection.mjs";

const MAX_FILE_BYTES = 65_536;

export function parseRootSnapshot(text) {
  let snapshot;
  try {
    snapshot = JSON.parse(text);
  } catch {
    throw new TypeError("The snapshot is not valid JSON.");
  }
  if (!snapshot || typeof snapshot !== "object" || Array.isArray(snapshot)) {
    throw new TypeError("Expected a root snapshot object.");
  }
  if (snapshot.schema !== ROOT_GEOMETRY_SCHEMA) {
    throw new TypeError("Unsupported root geometry schema. Choose a pan.root-geometry/v1 snapshot.");
  }
  const { geometry, rank, dimension, rootCount, roots } = snapshot;
  if (typeof geometry !== "string" || !geometry ||
      !Number.isSafeInteger(rank) || !Number.isSafeInteger(dimension) ||
      rank < 1 || dimension < 2 || rank > dimension ||
      !Array.isArray(roots) || !roots.length || rootCount !== roots.length ||
      roots.some(root => !Array.isArray(root?.coordinates) || root.coordinates.length !== dimension)) {
    throw new TypeError("Invalid root snapshot dimensions, metadata, or root count.");
  }

  // A parsed JSON file is acyclic. Freeze it iteratively so input nesting cannot grow the call stack.
  const pending = [snapshot];
  while (pending.length) {
    const value = pending.pop();
    for (const child of Object.values(value)) {
      if (child !== null && typeof child === "object") pending.push(child);
    }
    Object.freeze(value);
  }
  return snapshot;
}

export function mountRootGeometryView(document) {
  const input = document.querySelector("#snapshot-file");
  const status = document.querySelector("#snapshot-status");
  const view = document.querySelector("#root-view");
  const summary = document.querySelector("#snapshot-summary");
  const projection = document.querySelector("#projection");
  const canvas = document.querySelector("#root-canvas");
  const context = canvas.getContext("2d");
  const roots = document.querySelector("#root-index");
  const rootPoint = document.querySelector("#root-point");

  let snapshot;
  let points = [];
  let loadNumber = 0;

  function setStatus(state, message) {
    status.dataset.state = state;
    status.textContent = message;
  }

  function inspectRoot() {
    const point = points[roots.selectedIndex];
    rootPoint.textContent = point ? `Projected coordinates (${point.x}, ${point.y})` : "";
  }

  function reproject() {
    const start = performance.now();
    const axis = Array.from({ length: snapshot.dimension }, (_, i) => i + 1);
    const axes = projection.value === "coordinate"
      ? [axis.map(i => Number(i === 1)), axis.map(i => Number(i === 2))]
      : [axis, axis.map(i => i ** 2)];
    points = projectRootSnapshot(snapshot, axes);
    measure("projection", start);

    const renderStart = performance.now();
    const extent = points.reduce((max, { x, y }) => Math.max(max, Math.abs(x), Math.abs(y)), 1);
    const halfWidth = canvas.width / 2;
    const halfHeight = canvas.height / 2;
    const scale = Math.min(halfWidth, halfHeight) - 12;
    context.clearRect(0, 0, canvas.width, canvas.height);
    context.fillStyle = "#9cdcf5";
    for (const { x, y } of points) {
      context.fillRect(Math.round(halfWidth + (x / extent) * scale) - 2,
        Math.round(halfHeight - (y / extent) * scale) - 2, 5, 5);
    }

    const selected = roots.value;
    roots.replaceChildren(...points.map(({ id }) => {
      const option = document.createElement("option");
      option.value = JSON.stringify([snapshot.schema, snapshot.geometry, id]);
      option.textContent = id;
      return option;
    }));
    if (selected) roots.value = selected;
    inspectRoot();
    summary.textContent =
      `${snapshot.geometry} · ${points.length} roots · rank ${snapshot.rank} in ${snapshot.dimension}D · ${snapshot.schema}`;
    view.hidden = false;
    setStatus("rendered", "Projection rendered. Exact geometry validation is performed separately.");
    measure("render", renderStart);
  }

  function reportError(error) {
    snapshot = undefined;
    points = [];
    roots.replaceChildren();
    rootPoint.textContent = "";
    summary.textContent = "";
    context.clearRect(0, 0, canvas.width, canvas.height);
    view.hidden = true;
    setStatus("error", error.message);
  }

  input.addEventListener("change", async () => {
    const load = ++loadNumber;
    const file = input.files[0];
    snapshot = undefined;
    points = [];
    roots.replaceChildren();
    view.hidden = true;
    if (!file) {
      setStatus("idle", "Choose an exported v1 snapshot.");
      return;
    }
    setStatus("loading", "Loading snapshot…");
    try {
      if (file.size > MAX_FILE_BYTES) throw new RangeError("Snapshot exceeds the 65,536-byte limit.");
      const start = performance.now();
      const text = await file.text();
      if (load !== loadNumber) return;
      measure("load", start);

      const parseStart = performance.now();
      snapshot = parseRootSnapshot(text);
      measure("parse", parseStart);
      reproject();
    } catch (error) {
      if (load === loadNumber) reportError(error);
    }
  });

  projection.addEventListener("change", () => {
    if (!snapshot) return;
    try {
      reproject();
    } catch (error) {
      reportError(error);
    }
  });
  roots.addEventListener("change", inspectRoot);
}

function measure(stage, start) {
  const name = `pan.view-ladder.${stage}`;
  performance.clearMeasures(name);
  performance.measure(name, { start, end: performance.now() });
}
