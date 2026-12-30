(function (root) {
  "use strict";

  const element = (tag, text) => {
    const node = document.createElement(tag);
    if (text !== undefined) node.textContent = text;
    return node;
  };
  function plot(view, output) {
    const graph = element("canvas");
    graph.width = 310;
    graph.height = 168;
    graph.setAttribute("role", "img");
    graph.setAttribute("aria-label", view.title);
    const ctx = graph.getContext("2d");
    ctx.fillStyle = "#102c47";
    ctx.fillRect(0, 0, graph.width, graph.height);
    output.append(graph);
    if (view.kind === "pan.root-geometry/v1") {
      const root = element("select");
      root.setAttribute("aria-label", "Exact E8 root identity");
      for (const point of view.points) {
        const option = element("option", point.id);
        option.value = point.id;
        root.append(option);
      }
      const description = element("p");
      output.append(root, description);
      const radiusX = Math.max(...view.points.map(p => Math.abs(p.x)));
      const radiusY = Math.max(...view.points.map(p => Math.abs(p.y)));
      function draw() {
        ctx.fillStyle = "#102c47";
        ctx.fillRect(0, 0, graph.width, graph.height);
        for (const point of view.points) {
          ctx.beginPath();
          ctx.fillStyle = point.id === root.value ? "#b9fc76" : "#7bb7e5";
          ctx.arc(155 + point.x * 132 / radiusX, 84 - point.y * 68 / radiusY, point.id === root.value ? 5 : 2, 0, 2 * Math.PI);
          ctx.fill();
        }
        const selected = view.points.find(point => point.id === root.value);
        description.textContent = JSON.stringify([view.kind, view.geometry, selected.id]) +
          " · projected coordinates (" + selected.x + ", " + selected.y + ")";
      }
      root.addEventListener("change", draw);
      draw();
    } else {
      const list = element("ul");
      const max = Math.max(...view.bins.map(item => item[1]));
      for (const [i, [label, count]] of view.bins.entries()) {
        const row = Math.floor(144 / view.bins.length);
        ctx.fillStyle = "#82c3f2";
        ctx.fillRect(12, i * row + 10, Math.max(1, 280 * count / max), row - 6);
        list.append(element("li", label + " · " + count.toLocaleString("en-US")));
      }
      output.append(list);
    }
  }

  function render(parent, result, request) {
    const section = element("section");
    section.className = "junction-evidence";
    section.dataset.concept = result.conceptId ?? "";
    section.dataset.classification = result.classification;
    section.dataset.structure = result.structure?.status ?? "";
    section.append(element("p", result.classification + " · Local Junction adapter"));
    if (result.abstention) section.append(element("p", result.abstention));
    if (result.structure) {
      const structure = element("details");
      structure.append(element("summary", "Expression structure"), element("pre", JSON.stringify(result.structure, null, 2)));
      section.append(structure);
    }
    if (result.visualization) {
      const view = result.visualization;
      const details = element("details");
      details.append(element("summary", "Visualization · " + view.title), element("p", view.limitations));
      details.dataset.visualization = view.kind;
      details.addEventListener("toggle", () => {
        if (details.open && !details.querySelector("canvas")) plot(view, details);
      });
      details.append(element("p", "Computed from PAN " + view.provenance.revision.slice(0, 12) + " · " + view.provenance.path));
      details.append(element("p", "Check receipt SHA-256 · " + view.provenance.receiptSha256));
      section.append(details);
    }
    if (request && globalThis.ContextLensJunction) {
      const evidence = element("details");
      const document = element("pre");
      evidence.append(element("summary", "Redacted evidence receipt"), document);
      section.append(evidence);
      evidence.addEventListener("toggle", async () => {
        if (!evidence.open || document.textContent) return;
        try { document.textContent = JSON.stringify(await root.ContextLensJunction.record(request, result), null, 2); }
        catch { document.textContent = "Evidence hashing unavailable in this host."; }
      });
    }
    parent.append(section);
    return section;
  }

  root.ContextLensJunctionView = { render };
})(globalThis);
