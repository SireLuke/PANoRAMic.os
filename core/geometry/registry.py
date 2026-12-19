"""Registry and exact snapshot loading for PAN's supported root geometries."""
from fractions import Fraction
import json
from types import MappingProxyType

from .a3 import build_a3
from .d4 import build_d4
from .e8_root_system import e8_roots_exact, e8_simple_roots_exact
from .f4 import build_f4
from .root_geometry import RootGeometry, SNAPSHOT_SCHEMA

MAX_SNAPSHOT_SIZE = 65_536


def build_e8() -> RootGeometry:
    return RootGeometry(
        key="e8", rank=8, dimension=8,
        roots=e8_roots_exact(),
        simple_roots=e8_simple_roots_exact(),
        supports_reflection=True,
        adjacency_product=Fraction(1),
        construction="audited integral pairs and even-parity half-sign vectors",
        validation_suite="tests.test_e8_association.E8AssociationTests",
    )


GEOMETRY_REGISTRY = MappingProxyType({
    "a3": build_a3, "d4": build_d4, "e8": build_e8, "f4": build_f4,
})


def _unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError("duplicate geometry snapshot field")
        fields[key] = value
    return fields


def deserialize_geometry(snapshot: str) -> RootGeometry:
    """Rebuild a registered recipe and verify the supplied snapshot against it."""
    if not isinstance(snapshot, str) or len(snapshot) > MAX_SNAPSHOT_SIZE:
        raise ValueError("geometry snapshot must be text within the size limit")
    try:
        payload = json.loads(snapshot, object_pairs_hook=_unique_fields)
        if payload["schema"] != SNAPSHOT_SCHEMA:
            raise ValueError("unsupported geometry snapshot schema")
        build = GEOMETRY_REGISTRY[payload["geometry"]]
    except (KeyError, TypeError, RecursionError) as exc:
        raise ValueError("invalid or unknown geometry snapshot") from exc
    geometry = build()
    if json.dumps(payload, sort_keys=True, separators=(",", ":")) != geometry.serialize():
        raise ValueError("snapshot disagrees with registered geometry")
    return geometry
