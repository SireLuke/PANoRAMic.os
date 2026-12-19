"""Exercise Python snapshot export and the View Ladder canvas path in Chromium."""
import argparse
from pathlib import Path
from time import perf_counter

from playwright.sync_api import sync_playwright

from core.geometry.registry import GEOMETRY_REGISTRY

REPO = Path(__file__).resolve().parents[1]
ORIGIN = "http://geometry.test"


def run(browser_path: str | None) -> None:
    resources = {
        "/": ("text/html", (REPO / "tests/fractalKernel/rootGeometrySmoke.html").read_text("utf-8")),
        "/rootGeometryProjection.mjs": (
            "text/javascript",
            (REPO / "integrations/pan/view-ladder/rootGeometryProjection.mjs").read_text("utf-8"),
        ),
    }
    resources.update({f"/snapshots/{key}": ("application/json", build().serialize())
                      for key, build in GEOMETRY_REGISTRY.items()})

    errors = []

    def respond(route):
        path = route.request.url.removeprefix(ORIGIN)
        if path in resources:
            content_type, body = resources[path]
            route.fulfill(body=body, content_type=content_type)
        else:
            errors.append(f"unexpected browser request: {route.request.url}")
            route.abort()

    start = perf_counter()
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=browser_path, timeout=15_000)
        try:
            page = browser.new_page()
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.route("**/*", respond)
            page.goto(ORIGIN, timeout=10_000)
            try:
                page.locator('main[data-smoke="passed"]').wait_for(timeout=10_000)
            except Exception as exc:
                raise AssertionError(f"Chromium smoke page failed: {errors}") from exc
            assert not errors, errors
            assert page.locator("canvas").count() == len(GEOMETRY_REGISTRY)
            version = browser.version
        finally:
            browser.close()
    elapsed = perf_counter() - start
    print(f"Chromium {version}: rendered all four snapshots with deterministic projections in {elapsed:.3f}s")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--browser", help="Path to an installed Chromium-family browser")
    run(parser.parse_args().browser)
