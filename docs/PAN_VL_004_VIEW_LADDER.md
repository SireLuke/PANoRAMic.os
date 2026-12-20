# PAN-VL-004 · Read-only View Ladder root snapshots

## Baseline and selected consumer

The branch starts at `00aed87443053dbcc17a4fefc00de139a37a831a`, the current `main` after Lucas merged PAN-VL-003 in #338. The geometry modules, v1 contract, root ordering, projection adapter and exact tests at this baseline matched the reviewed #338 head. Before edits, 41 Python tests, three Deno checks and the four-snapshot Chromium smoke test passed.

The selected consumer is the View Ladder root projection canvas introduced in PAN-VL-003. At baseline it was accessible through a browser smoke fixture. This milestone promotes the same canvas path to a user-facing [read-only root view](../integrations/pan/view-ladder/rootGeometry.html) and runs Chromium against that page. The existing Sierpiński View Ladder layer keeps its current interface.

## File export and reload

Run from the repository root. Replace `e8` in the export command with `a3`, `d4`, or `f4` to choose another registered geometry.

```sh
python -c "from pathlib import Path; from core.geometry.registry import GEOMETRY_REGISTRY; Path('root-snapshot.json').write_text(GEOMETRY_REGISTRY['e8']().serialize(), encoding='utf-8')"
python -m http.server 8000 --bind 127.0.0.1 --directory integrations/pan/view-ladder
```

Open [the root view](http://127.0.0.1:8000/rootGeometry.html) and choose the exported JSON file. Reload the page and choose the same file to reopen it. The page reads a user-selected file locally with a 65,536-byte limit. It does not upload the file or write it back. The parsed source is frozen. The initial weighted projection uses `i+1` and `(i+1)^2` as axis weights, with zero-based coordinate index `i`. The second view displays the first two coordinates. Both draw one marker per source root, and the root selector retains source order even when markers overlap.

## Identity and verification boundary

The wire format stays at `pan.root-geometry/v1`. A retained root reference includes the schema, geometry key and root ID, for example `["pan.root-geometry/v1","e8","e8:17"]`. The string `e8:17` alone is version-scoped. It cannot identify a root across future schemas. The root selector retains the full tuple when switching projections.

The page rejects unsupported schemas, wrong dimensions, missing or reordered IDs, duplicate IDs, and malformed or numerically unsafe coordinates. A rejected load clears the prior rendering and root references. The shape checks do not compare a valid-shaped snapshot against its registry recipe. For example, replacing the first A₃ coordinate with `1/2` can render, and exact registry deserialization rejects that same edit. The page reports a rendered projection and directs exact validation elsewhere.

The browser test exports all four registry geometries to temporary files, selects them through the page's normal file picker, and reloads the page and those same files. It checks all 324 ordered identity tuples before and after reload, unchanged source bytes, and identical canvas pixels. It also checks that `e8:4` and `e8:5` stay independently inspectable when both project to `(-1, 0)`. The controls cover finite deterministic projection, frozen input, invalid axes, and eleven rejected files including a v2 payload that reuses v1 IDs.

## Reproduction and observed performance

The [geometry assurance workflow](../.github/workflows/pan-view-ladder-geometry.yml) keeps exact geometry and Chromium jobs separate. Its existing path filters are sufficient. The exact job includes a registry test for the coordinate edit. The runtime job runs the existing Sierpiński, Gosset, and View Ladder regressions and loads the actual page in Chromium. See [PAN-VL-003 reproduction](PAN_VL_003_GEOMETRY.md#reproduction-and-measured-evidence) for dependency setup and the complete commands. With Chromium installed, run `python -B -m tests.geometry_runtime_smoke` from the repository root.

The following single-run observations are from local Windows Chromium 161.0.8219.4. Load measures the local file read, parse includes freezing the snapshot, and render includes the canvas draws and root selector update. The timed render stage measures synchronous work, not compositor latency. Values below the browser timer resolution can report zero. The full browser test took 1.637 seconds and includes browser startup, reload, and rejection tests. No timing threshold is enforced.

| Geometry | Roots | JSON bytes | Load ms | Parse ms | Projection ms | Render ms |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A₃ | 12 | 876 | 1.7 | 0.2 | 0.3 | 2.3 |
| D₄ | 24 | 1,449 | 4.5 | 0.0 | 0.1 | 0.2 |
| E₈ | 240 | 18,287 | 7.5 | 0.3 | 0.6 | 0.8 |
| F₄ | 48 | 2,759 | 3.3 | 0.1 | 0.2 | 0.3 |

The [PAN-VL-003 Chromium job](https://github.com/SireLuke/PANoRAMic.os/actions/runs/50435380354/job/155618618074) resolved the workflow's existing action tags to these commits. The workflow still uses major-version tags. Pinning them can be handled as a scoped maintenance change.

| Action tag | Observed commit |
| --- | --- |
| `actions/checkout@v4` | `11d5960a326750d5838078e36cf38b85af677262` |
| `actions/setup-python@v5` | `a26af69be951a213d495a4c3e4e4022e16d87065` |
| `denoland/setup-deno@v2` | `22d081ff2d3a40755e97629de92e3bcbfa7cf2ed` |
