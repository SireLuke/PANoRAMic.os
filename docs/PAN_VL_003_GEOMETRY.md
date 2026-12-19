# PAN-VL-003 geometry contract and runtime assurance

## Baseline and scope

The implementation starts at `2d0d19bf0c4f8a0c58a934e7ee0acb6309ea2c39`, the fetched `origin/main` on 2026-12-18. The earlier shared E₈ harness landed at `ef8ddd57` (#40). Between that commit and this baseline the audited root module added its simple-root basis in `71823abe` (#64). The enumerator, float adapter and four shared-adapter tests are byte-identical to their original versions. Before implementation, the shared-root and Weyl suites passed 11 tests and the existing View Ladder TypeScript check passed. The new association fence also passed on the audited code before the contract adapter was added.

## Contract and registry

[`RootGeometry`](../core/geometry/root_geometry.py) is a frozen finite geometry value with a rank, coordinate dimension, ordered tuple of exact rational roots, deterministic IDs, and validation metadata. `dot(i, j)`, `norm_squared(i)` and `neighbors(i, product)` use exact arithmetic. Neighbor queries omit the source itself. An optional adjacency product supplies the default relation. A module may supply a simple-root basis and enable root reflections. No Weyl group enumeration or renderer is required. Built-in constructors return frozen data composed of immutable tuples and fractions.

| Registry key | Rank / dimension | Roots | Squared norms | Default adjacency |
| --- | --- | ---: | --- | --- |
| `a3` | 3 / 4 | 12 | 2 | Inner product 1 |
| `d4` | 4 / 4 | 24 | 2 | Inner product 1 |
| `e8` | 8 / 8 | 240 | 2 | Inner product 1 |
| `f4` | 4 / 4 | 48 | 1 and 2 | Explicit product required |

[`GEOMETRY_REGISTRY`](../core/geometry/registry.py) maps each key to its constructor. Root IDs are `<key>:<zero-based index>` within the v1 ordering. A₃ enumerates ordered coordinate differences in lexicographic index order. D₄ enumerates axis pairs lexicographically, with signs in order − then +. F₄ starts with that D₄ ordering, then negative and positive coordinate axes, then all half-sign vectors in lexicographic order. E₈ keeps the audited enumeration. A change to the index order needs a new version and an explicit consumer migration.

The `pan.root-geometry/v1` snapshot is compact, key-sorted JSON. Rational coordinates and the optional adjacency product are strings in reduced numerator/denominator form or integer form. The snapshot includes geometry key, rank, dimension, count, ordered root IDs and coordinates, optional adjacency, simple-root IDs, reflection availability, and construction and test references. Metadata points to validation evidence. Python deserialization is limited to 65,536 characters and rebuilds a registered geometry to check the payload. It accepts JSON formatting changes and refuses unknown versions and different geometry data.

PAN Resonance, Parallax, Lemma Vera and View Ladder can adopt the snapshot independently. The [View Ladder projection adapter](../integrations/pan/view-ladder/rootGeometryProjection.mjs) accepts two caller-supplied axes and returns fresh display coordinates; this is the boundary at which rationals become browser numbers. The fixture uses axes with components `i+1` and `(i+1)^2`, 0-based, with per-module canvas scaling computed from the projected extents. The renderer checks shape and numeric range. Use the exact tests and registry reader for geometry verification. The existing View Ladder fractal layer still has its own data and tests.

## E₈ association verification

The audited construction is 112 signed integral coordinate pairs and 128 half-sign vectors with an even number of negative signs. All squared norms are 2. For the ordered dot-product classes `(-2,-1,0,1,2)`, each root sees `(1,56,126,56,1)` roots, including itself. Dot product 1 gives 6,720 undirected edges and degree 56.

For ordered roots `x,y` with `x·y=t`, the entry `P_t[a,b]` counts all roots `z` with `x·z=a` and `y·z=b`. The [expected matrices](../tests/test_e8_association.py) list all 125 entries. They were tabulated using doubled integer coordinates, fixing `2x=(-2,-2,0,…)` and the following choices for the first three coordinates of `2y` (other coordinates zero).

| `t=x·y` | Representative `2y` | Squared distance | Common neighbors at dot product 1 |
| ---: | --- | ---: | ---: |
| −2 | (2, 2, 0) | 8 | 0 |
| −1 | (2, 0, −2) | 6 | 1 |
| 0 | (−2, 2, 0) | 4 | 12 |
| 1 | (−2, 0, −2) | 2 | 27 |
| 2 | (−2, −2, 0) | 0 | 56 |

To reproduce the tabulation, form the two integer-coordinate products with each signed pair `(±2,±2)` on each support, and then each vector in `{−1,1}⁸` of even negative parity. Divide both products by 4 and increment that cell. Negating `y` reverses the columns. The test builds integer Gram masks and checks all five tables for **every** ordered pair, 57,600 pairs including the diagonal. The three nonadjacent classes have distinct common-neighbor counts, so the adjacency graph fails the constant nonadjacent count condition for strong regularity.

The second fence pins the ordered 1,920 coordinate bytes, encoded as `2*x+2` per coordinate, against the baseline SHA-256 in the test. The original adapter equivalence and Weyl/ABOM/affine/spherical regressions also run. The contract test verifies that its reflection operation agrees with the audited eight simple reflection permutations.

## A₃, D₄ and F₄ validation

The coordinate descriptions above are the standard finite root constructions. The implementation checks compare the simple-root Gram matrices, exact row counts, and reflection actions independently of rendering. The simple-root Gram determinants are 4 for A₃, 4 for D₄ and 1/4 for F₄. These certify the rank lower bounds for the supplied bases; A₃ is in the sum-zero hyperplane, and D₄ and F₄ are in four dimensions.

- **A₃** verifies the sum-zero hyperplane, one orbit of 12 under the simple reflections, and row counts `(1,4,2,4,1)` in product order `(-2,-1,0,1,2)`.
- **D₄** verifies four distinct signed roots on each of six supports, one orbit of 24, and row counts `(1,8,6,8,1)` in the same order.
- **F₄** verifies 24 short and 24 long roots and simple-reflection orbits of 24 in each shell. Short-to-short rows count `(1,8,6,8,1)` at `(-1,-1/2,0,1/2,1)`. Long-to-long rows match D₄. Each cross-shell row counts `(6,12,6)` at `(-1,0,1)`.

The [module test classes](../tests/test_root_geometry.py) check every root reflection as a norm-preserving involutive permutation, as well as repeated enumeration and round trips. The expected tables and the exhaustive finite checks are computational evidence about the implementation.

## Bounded RGGE addressing

[`RGGEAddress`](../core/geometry/rgge_address.py) is an immutable tuple of at most four branch indices in `0..239`. The empty path is the root. A parent removes the final index and a child appends one. Serialization is ASCII `RGGE`, one version byte `01`, then one raw byte per branch. For example, `(0, 239, 17)` serializes to hex `524747450100ef11`. Encodings are 5–9 bytes. The alphabet reuses RGGE-001's lexicographically sorted doubled E₈ seed, which differs from the geometry registry's E₈ ordering. A test independently sorts the audited roots and verifies equality with the historical seed.

At most 240 children are available at any nonleaf. Traversal yields a lazy preorder prefix including the start address, with at most 4,096 visits per call. An optional lower absolute depth and visit budget can further restrict it. The full logical tree has at most 3,331,641,841 addresses, while the traversal holds only pending iterators along the current path. Edges increase the path length and each prefix has a single parent, so an address cannot be revisited within one walk. Repeated branch labels are valid. The wire form uniquely encodes a path. Geometric point collisions and symmetry equivalence are outside its identity semantics.

The historical RGGE work includes collision diagnostics, but provides no interchangeable orbit representatives for this path namespace. A later experiment can evaluate a separately verified orbit representative and its provenance before integrating it. This milestone provides no Leech24 enumeration, geometric point decoding, or symmetry quotient.

## Reproduction and measured evidence

From the repository root, with Python 3.12 or later and Deno 2.9.7 for the TypeScript checks.

```sh
python -m pip install numpy==2.2.6
python -B -m unittest -v tests.test_shared_e8_root_system tests.test_e8_association tests.test_e8_weyl_orbits tests.test_abom_v8_e8_symmetry tests.test_e10_affine_e8_cusp_link_audit tests.test_e8_spherical_shell_audit tests.test_root_geometry tests.test_rgge_address experiments.rgge_001.rgge
python -B -m tools.validation.pan_vl_003_benchmark
deno run tests/fractalKernel/sierpinskiChecks.ts
deno run tests/fractalKernel/gossetSierpinskiExperimentChecks.ts
deno run tests/fractalKernel/viewLadderFractalLayerChecks.ts
python -m pip install playwright==1.66.1
python -m playwright install --only-shell chromium
python -B -m tests.geometry_runtime_smoke
```

On a Linux CI runner, add `--with-deps` to the browser install. The [workflow](../.github/workflows/pan-view-ladder-geometry.yml) reports the exact geometry and RGGE job separately from Chromium and the existing Deno runtime checks. The browser fixture serves the real Python snapshots through Playwright's local route interception, projects each twice, checks invalid-coordinate handling, and verifies painted pixels on four canvases. It uses no external browser page resources.

One local Windows/Python 3.14.7 run produced the following medians over 25 timed constructions. The byte counts are Python allocations retained and peak for one separately traced construction; they exclude process RSS and serialization. All 25 repeated payloads per module matched byte for byte. No timing thresholds are enforced.

| Geometry | Construction median | Traced retained / peak | Serialized UTF-8 |
| --- | ---: | ---: | ---: |
| A₃ | 0.018 ms | 2,312 / 2,688 B | 876 B |
| D₄ | 0.033 ms | 4,424 / 4,800 B | 1,449 B |
| E₈ | 7.437 ms | 21,416 / 52,160 B | 18,287 B |
| F₄ | 0.047 ms | 6,056 / 6,416 B | 2,759 B |

Local evidence: 41 Python tests passed in 9.521 s and three Deno checks passed. Playwright's Chromium 161.0.8219.4 rendered all four snapshots in 0.694 s including browser startup and shutdown. Hosted runner results are tracked by GitHub Actions. The synthetic canvas fixture supplies runtime evidence; the exact suites supply mathematical implementation evidence. Lucas retains certification authority.
