"""Exercise the actual View Ladder page with persisted registry exports in Chromium."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from time import perf_counter

from playwright.sync_api import expect, sync_playwright

from core.geometry.registry import GEOMETRY_REGISTRY

VIEW_DIR = Path(__file__).resolve().parents[1] / "integrations/pan/view-ladder"
ORIGIN = "http://geometry.test"
PAGE = f"{ORIGIN}/rootGeometry.html"
SCHEMA = "pan.root-geometry/v1"
FIRST_POINTS = {"a3": (-1, -3), "d4": (-3, -5), "e8": (-3, -5), "f4": (-3, -5)}


def select_file(page, path, state):
    page.locator("#snapshot-file").set_input_files(path)
    expect(page.locator("#snapshot-status")).to_have_attribute("data-state", state)


def visible_refs(page):
    return page.locator("#root-index option").evaluate_all(
        "(options) => options.map(option => JSON.parse(option.value))"
    )


def inspect_point(page, key, index):
    page.locator("#root-index").select_option(json.dumps([SCHEMA, key, f"{key}:{index}"], separators=(",", ":")))
    return page.locator("#root-point").inner_text()


def test_round_trip(page, directory):
    measurements = {}
    for key, build in GEOMETRY_REGISTRY.items():
        geometry = build()
        exported = geometry.serialize().encode("utf-8")
        path = directory / f"{key}.json"
        path.write_bytes(exported)
        expected = [[SCHEMA, key, geometry.root_id(i)] for i in range(geometry.root_count)]

        page.goto(PAGE)
        select_file(page, path, "rendered")
        expect(page.locator("#root-view")).to_be_visible()
        expect(page.locator("#snapshot-summary")).to_contain_text(f"{geometry.root_count} roots")
        expect(page.locator("#snapshot-status")).to_have_text(
            "Projection rendered. Exact geometry validation is performed separately."
        )
        refs = visible_refs(page)
        assert refs == expected, key
        assert len({tuple(ref) for ref in refs}) == geometry.root_count, key
        x, y = FIRST_POINTS[key]
        assert inspect_point(page, key, 0) == f"Projected coordinates ({x}, {y})"
        canvas = page.locator("#root-canvas")
        assert canvas.evaluate("""canvas => canvas.getContext("2d")
            .getImageData(0, 0, canvas.width, canvas.height).data
            .some((value, index) => index % 4 === 3 && value > 0)"""), key
        image = canvas.evaluate("canvas => canvas.toDataURL()")
        durations = page.evaluate("""() => Object.fromEntries(performance.getEntriesByType("measure")
            .filter(entry => entry.name.startsWith("pan.view-ladder."))
            .map(entry => [entry.name.split(".").at(-1), entry.duration]))""")
        assert set(durations) == {"load", "parse", "projection", "render"}, durations
        measurements[key] = {"roots": geometry.root_count, "bytes": len(exported), "ms": durations}

        # These distinct E8 identities have the same first two coordinates.
        if key == "e8":
            page.locator("#projection").select_option("coordinate")
            assert inspect_point(page, key, 4) == inspect_point(page, key, 5) == "Projected coordinates (-1, 0)"
            assert visible_refs(page) == expected
            page.locator("#projection").select_option("weighted")
            assert page.locator("#root-index").input_value() == json.dumps(
                [SCHEMA, "e8", "e8:5"], separators=(",", ":")
            )
            assert canvas.evaluate("canvas => canvas.toDataURL()") == image

        page.reload()
        select_file(page, path, "rendered")
        assert visible_refs(page) == expected, key
        assert canvas.evaluate("canvas => canvas.toDataURL()") == image, key
        assert path.read_bytes() == exported, key
    return measurements


def test_projection_controls(page, directory):
    page.evaluate("""async text => {
      const { parseRootSnapshot } = await import("./rootGeometryView.mjs");
      const { projectRootSnapshot } = await import("./rootGeometryProjection.mjs");
      const snapshot = parseRootSnapshot(text);
      const axis = Array.from({ length: snapshot.dimension }, (_, i) => i + 1);
      const axes = [axis, axis.map(i => i ** 2)];
      const before = JSON.stringify(snapshot);
      const points = projectRootSnapshot(snapshot, axes);
      if (JSON.stringify(points) !== JSON.stringify(projectRootSnapshot(snapshot, axes)) ||
          points.some(({ x, y }) => !Number.isFinite(x) || !Number.isFinite(y))) {
        throw new Error("Projection must be finite and deterministic");
      }
      for (const invalid of [[axis.slice(1), axis], [axis.map(() => Infinity), axis]]) {
        let rejected = false;
        try { projectRootSnapshot(snapshot, invalid); } catch (error) { rejected = error instanceof TypeError; }
        if (!rejected) throw new Error("Invalid projection axes accepted");
      }
      if (JSON.stringify(snapshot) !== before || !Object.isFrozen(snapshot) ||
          !Object.isFrozen(snapshot.roots) || !Object.isFrozen(snapshot.roots[0].coordinates)) {
        throw new Error("Source snapshot must remain immutable");
      }
    }""", (directory / "e8.json").read_text("utf-8"))


def test_rejections(page, directory):
    original = (directory / "a3.json").read_bytes()
    cases = [("not valid JSON", b"{"), ("65,536-byte limit", b" " * 65_537)]
    for field, value, message in (
        ("schema", "pan.root-geometry/v2", "Unsupported root geometry schema"),
        ("dimension", 5, "Invalid root snapshot dimensions"),
        ("rootCount", 11, "Invalid root snapshot dimensions"),
    ):
        payload = json.loads(original)
        payload[field] = value
        # The v2 case has the exact same a3 IDs. A future schema may reuse them.
        cases.append((message, json.dumps(payload).encode("utf-8")))
    for edit in ("reorder", "duplicate", "missing"):
        payload = json.loads(original)
        roots = payload["roots"]
        if edit == "reorder":
            roots[0], roots[1] = roots[1], roots[0]
        elif edit == "duplicate":
            roots[1]["id"] = roots[0]["id"]
        else:
            del roots[0]["id"]
        cases.append(("invalid root identity", json.dumps(payload).encode("utf-8")))
    for coordinate, message in (("1/0", "expected a rational coordinate"),
                                ("1/2\n", "expected a rational coordinate"),
                                ("999999999999999999999", "coordinate exceeds numeric range")):
        payload = json.loads(original)
        payload["roots"][0]["coordinates"][0] = coordinate
        cases.append((message, json.dumps(payload).encode("utf-8")))

    for index, (message, data) in enumerate(cases):
        malformed = directory / f"malformed-{index}.json"
        malformed.write_bytes(data)
        select_file(page, directory / "a3.json", "rendered")
        select_file(page, malformed, "error")
        expect(page.locator("#snapshot-status")).to_contain_text(message)
        expect(page.locator("#root-view")).to_be_hidden()
        assert visible_refs(page) == []
        assert page.locator("#root-canvas").evaluate("""canvas => canvas.getContext("2d")
            .getImageData(0, 0, canvas.width, canvas.height).data.every(value => value === 0)""")
        assert malformed.read_bytes() == data

    # A valid-shaped coordinate edit can render. The exact registry test rejects this edit.
    altered = directory / "altered-a3.json"
    payload = json.loads(original)
    payload["roots"][0]["coordinates"][0] = "1/2"
    altered.write_text(json.dumps(payload), encoding="utf-8")
    select_file(page, altered, "rendered")
    assert inspect_point(page, "a3", 0) == "Projected coordinates (-1.5, -3.5)"
    expect(page.locator("#snapshot-status")).to_have_text(
        "Projection rendered. Exact geometry validation is performed separately."
    )
    select_file(page, directory / "a3.json", "rendered")
    assert inspect_point(page, "a3", 0) == "Projected coordinates (-1, -3)"
    return len(cases)


def run(browser_path: str | None) -> None:
    resources = {
        f"{ORIGIN}/{name}": (content_type, (VIEW_DIR / name).read_text("utf-8"))
        for name, content_type in (
            ("rootGeometry.html", "text/html"),
            ("rootGeometryProjection.mjs", "text/javascript"),
            ("rootGeometryView.mjs", "text/javascript"),
        )
    }
    errors = []

    def respond(route):
        resource = resources.get(route.request.url)
        if resource is None:
            errors.append(f"unexpected browser request: {route.request.url}")
            route.abort()
        else:
            content_type, body = resource
            route.fulfill(body=body, content_type=content_type)

    start = perf_counter()
    with TemporaryDirectory(prefix="pan-vl-snapshots-") as tmp, sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=browser_path, timeout=15_000)
        try:
            page = browser.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.route("**/*", respond)
            directory = Path(tmp)
            measurements = test_round_trip(page, directory)
            test_projection_controls(page, directory)
            rejections = test_rejections(page, directory)
            assert not errors, errors
            version = browser.version
        finally:
            browser.close()
    print(json.dumps(measurements, indent=2))
    ref_count = sum(result["roots"] for result in measurements.values())
    print(f"Chromium {version}: {len(measurements)} snapshots, {ref_count} ordered root references, "
          f"{rejections} rejected files, and identical canvases after reload in {perf_counter() - start:.3f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", help="Path to an installed Chromium-family browser")
    run(parser.parse_args().browser)
