"""Bounded geometry construction baseline. Run with python -m."""
import json
import platform
from statistics import median
from time import perf_counter
import tracemalloc

from core.geometry.registry import GEOMETRY_REGISTRY

CONSTRUCTIONS = 25


def measure(build):
    first = build().serialize()
    durations = []
    for _ in range(CONSTRUCTIONS):
        start = perf_counter()
        geometry = build()
        durations.append(perf_counter() - start)
        if geometry.serialize() != first:
            raise AssertionError(f"{geometry.key} construction is nondeterministic")

    tracemalloc.start()
    try:
        geometry = build()
        retained, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return {
        "rootCount": geometry.root_count,
        "constructionMedianMs": round(median(durations) * 1_000, 3),
        "tracedRetainedBytes": retained,
        "tracedPeakBytes": peak,
        "serializedUtf8Bytes": len(first.encode("utf-8")),
        "equalRepeatedSnapshots": CONSTRUCTIONS,
    }


if __name__ == "__main__":
    print(json.dumps({
        "python": platform.python_version(),
        "system": platform.system(),
        "geometries": {key: measure(build) for key, build in GEOMETRY_REGISTRY.items()},
    }, indent=2))
