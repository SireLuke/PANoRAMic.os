"""Exact localized transport for COV-001, using row lanes (bit j = column j)."""
import argparse
import base64
import hashlib
import json
from collections import Counter
from pathlib import Path

import numpy as np

N = 98_280
K = 24
X_SHA = "f48534eebd2eaeeeabb314c8bc849d5bbc54c4e18d789bb943b799713cb079ab"
Y_SHA = "ce767c084cb8d0c3196753ad60a22366865e391328e8d232731fb8c26ea45a87"
T_SHA = "2c157f61e5ac8020554369ddfc3f85cb3fa2ce02593e0c558219296eeb93a369"
WAVE_SHA = "0a0e15e03026627f5d10905b252de037c02baf02dded9e4c34320777401d2b47"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def reduce_pair(value, image, pivots):
    while value and value.bit_length() in pivots:
        row, mapped = pivots[value.bit_length()]
        value ^= row
        image ^= mapped
    return value, image


def insert(value, pivots):
    value, _ = reduce_pair(int(value), 0, pivots)
    if value:
        pivots[value.bit_length()] = (value, 0)
    return bool(value)


def rank(rows):
    pivots = {}
    for row in rows:
        insert(row, pivots)
    return len(pivots)


def apply(rows, mapping):
    out = np.zeros(len(rows), dtype=np.uint32)
    for j, image in enumerate(mapping):
        out ^= ((rows >> j) & 1) * image
    return out


def transport(x, y, keep, width):
    """Find A by extending the isomorphism on paired row spans to the dual."""
    xr, yr = x[keep], y[keep]
    rx, ry = rank(xr), rank(yr)
    joint = rank(xr.astype(np.uint64) | (yr.astype(np.uint64) << width))
    result = dict(x_rank=rx, y_rank=ry, joint_rank=joint,
                  intersection=rx + ry - joint, vacuous=not bool(keep.any()))
    if rx != ry or rx != joint:
        return result, None

    domain, codomain = {}, {}
    for left, right in zip(yr, xr):
        value, image = reduce_pair(int(left), int(right), domain)
        if value:
            domain[value.bit_length()] = (value, image)
            insert(image, codomain)
        elif image:
            raise ValueError("inconsistent row relation")

    images = (1 << j for j in range(width))
    for j in range(width):
        value, image = reduce_pair(1 << j, 0, domain)
        if value:
            fresh = next(unit for unit in images if insert(unit, codomain))
            domain[value.bit_length()] = (value, image ^ fresh)
    mapping = [reduce_pair(1 << j, 0, domain)[1] for j in range(width)]
    delta = apply(y, mapping) ^ x
    if rank(mapping) != width or delta[keep].any():
        raise ValueError("invalid transport witness")
    result.update(a_rows=mapping, correction_union=int(np.count_nonzero(delta)),
                  correction_weights=[int(np.count_nonzero(delta & (1 << j)))
                                      for j in range(width)])
    return result, delta


def cut_product(cut, lanes, flip, outside):
    out = np.zeros_like(lanes)
    for j, row in enumerate(cut):
        selected = outside[row]
        out[flip[j]] = np.bitwise_xor.reduce(lanes[selected], initial=0)
        out[selected] ^= lanes[flip[j]]
    return out


def small_region_rank(reps, support, ey, yrank):
    """Use B times corrections on S to compute the restricted intersection."""
    if int(support.sum()) > 46:
        raise ValueError("small-region bound exceeded")
    columns = reps @ reps[support].T == -16
    originals = [int.from_bytes(row, "little") for row in
                 np.packbits(columns, axis=1, bitorder="little")]
    base = rank(originals)
    width = int(support.sum())
    extended = rank(left | (int(right) << width) for left, right in zip(originals, ey))
    increment = extended - base
    return dict(x_rank=K - width + base, y_rank=yrank,
                joint_rank=K - width + extended, intersection=yrank - increment,
                b_support_rank=base, b_support_plus_ey_rank=extended)


def incidence(reps, outside, cut):
    family = np.where((reps[outside, 0] & 1) != 0, "C",
                      np.where(np.abs(reps[outside]).max(axis=1) == 4, "A", "B"))
    counts = {name: dict(Counter(map(int, cut[:, family == name].sum(axis=0))))
              for name in "ABC"}
    # For the special-0 C columns choose the flipped row of each sign pair
    # whose partner coordinate is negative. Its incidence bit is the Golay bit.
    special_zero = (family == "C") & (reps[outside, 0] == 3)
    negatives = reps[2:46, 2:].min(axis=1) == -4
    projected = cut[negatives][:, special_zero]
    weights = 1 << np.arange(22)
    observed = projected.T @ weights
    bit_one = reps[outside[special_zero], 1] < 0
    generator = sum(1 << i for i in (0, 1, 5, 6, 7, 9, 11))
    shortened, expected = set(), [set(), set()]
    for message in range(1 << 12):
        word = 0
        for j in range(12):
            if (message >> j) & 1:
                word ^= generator << j
        word |= (word.bit_count() & 1) << 23
        if word & 1:
            expected[(word >> 1) & 1].add(word >> 2)
        elif (word & 3) == 0:
            shortened.add(word >> 2)
    equality = [set(observed[bit_one == j]) == expected[j] for j in range(2)]
    affine = [{word ^ min(coset) for word in coset} == shortened for coset in expected]
    return dict(family_column_weight_counts=counts, golay_coset_sizes=list(map(len, expected)),
                golay_cosets_equal_incidence=equality, golay_cosets_equal_affine=affine,
                shortened_golay_rank=rank(shortened))


def direct_products(reps, flip, lanes):
    """Rebuild both orientations and multiply, independently of the cut."""
    positions = np.arange(N // 8)
    flip_rep = reps.copy()
    flip_rep[flip] *= -1
    for frame, bitorder, named_lanes in (
        (reps, "big", {"BX": lanes["X"]}),
        (flip_rep, "little", {k: v for k, v in lanes.items() if k != "X"}),
    ):
        tables = {}
        outputs = {}
        for name, values in named_lanes.items():
            table = np.zeros((N // 8, 256), dtype=np.uint32)
            for byte in range(1, 256):
                low = byte & -byte
                j = low.bit_length() - 1
                if bitorder == "big":
                    j = 7 - j
                table[:, byte] = table[:, byte ^ low] ^ values[8 * positions + j]
            tables[name] = table
            outputs[name] = np.empty(N, dtype=np.uint32)
        digest = hashlib.sha256()
        frame = frame.astype(np.float32)
        for start in range(0, N, 64):
            block = np.packbits(frame[start:start + 64] @ frame.T == -16,
                                axis=1, bitorder=bitorder)
            digest.update(block)
            for name, table in tables.items():
                outputs[name][start:start + len(block)] = np.bitwise_xor.reduce(
                    table[positions, block], axis=1)
        yield bitorder, digest.hexdigest(), outputs


def summarize_product(values):
    return dict(sha256=sha(values.astype("<u4").tobytes()),
                nonzero_rows=int(np.count_nonzero(values)),
                nonzero_entries=sum(int(row).bit_count() for row in values))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("transversal", type=Path)
    p.add_argument("wave_base64", type=Path)
    p.add_argument("--original", type=Path, help="Original kernel_basis.npz from PR #243")
    p.add_argument("--direct", action="store_true", help="Stream exact matrix products")
    p.add_argument("--out", type=Path, required=True, help="New directory for evidence")
    args = p.parse_args()
    with np.load(args.transversal, allow_pickle=False) as data:
        reps = data["T"].astype("<i2")
    t_sha = sha(reps.tobytes())
    if reps.shape != (N, K) or t_sha != T_SHA:
        raise ValueError("unexpected transversal dimensions or ordering")
    raw = base64.b64decode(b"".join(args.wave_base64.read_bytes().split()), validate=True)
    if sha(raw) != Y_SHA:
        raise ValueError("unexpected wave basis hash")
    y = np.frombuffer(raw, dtype="<u4")
    if y.shape != (N,) or int(y.max()) >= (1 << K) or rank(y) != K:
        raise ValueError("invalid wave lanes")
    if args.original:
        with np.load(args.original, allow_pickle=False) as data:
            packed = data["basis_packed"]
        if packed.shape != (K, N // 8) or packed.dtype != np.uint8 or sha(packed.tobytes()) != X_SHA:
            raise ValueError("unexpected original packed basis")
        x = np.zeros(N, dtype=np.uint32)
        for j, row in enumerate(np.unpackbits(packed, axis=1)):
            x |= row.astype(np.uint32) << j
        if rank(x) != K:
            raise ValueError("invalid original basis")
    else:
        # Known original columns, checked by direct products when requested.
        x = np.zeros(N, dtype=np.uint32)
        x[1] = 1
        x[np.r_[0, 2:46]] = 2

    flip = np.arange(2, 46)
    outside = np.r_[0:2, 46:N]
    cut = np.abs(reps[flip] @ reps[outside].T) == 16
    actual = np.zeros(N, dtype=bool)
    actual[flip], actual[outside] = cut.any(axis=1), cut.any(axis=0)
    star = np.arange(N) < 46
    flipped_only = np.zeros(N, dtype=bool)
    flipped_only[flip] = True
    regions = {"actual_E": actual, "flipped": flipped_only, "coordinate_0_star": star}
    ex = cut_product(cut, x, flip, outside)
    ey = cut_product(cut, y, flip, outside)
    pair = np.array([np.bitwise_xor.reduce(ex[(y & (1 << j)) != 0], initial=0)
                     for j in range(K)], dtype="<u4")

    args.out.mkdir()
    result = dict(full_original=bool(args.original), ordered_t_sha256=t_sha,
                  original_file_sha256=sha(args.original.read_bytes()) if args.original else None,
                  wave_sha256=Y_SHA, wave_lane_rank=rank(y), original_lane_rank=rank(x),
                  cut_shape=list(cut.shape), cut_nnz=int(cut.sum()),
                  cut_rank=rank(int.from_bytes(row, "little")
                                for row in np.packbits(cut, axis=1, bitorder="little")),
                  cut_column_weight_counts=dict(Counter(map(int, cut.sum(axis=0)))),
                  cut_distinct_columns=len(np.unique(np.packbits(cut.T, axis=1), axis=0)),
                  p15_cut_pairing_rank=rank(pair), products={"EX": summarize_product(ex)},
                  incidence=incidence(reps, outside, cut), regions={})
    np.packbits(cut, axis=1, bitorder="little").tofile(args.out / "M-packed.bin")
    result["cut_packed_sha256"] = sha((args.out / "M-packed.bin").read_bytes())
    pair.tofile(args.out / "H-cut.u32")
    ex.astype("<u4").tofile(args.out / "EX.u32")

    direct_lanes = {"X": x, "flipped_X": x, "flipped_Y": y}
    for name, support in regions.items():
        path = args.out / f"S-{name}.u32"
        np.flatnonzero(support).astype("<u4").tofile(path)
        entry = dict(size=int(support.sum()), support_sha256=sha(path.read_bytes()),
                     vacuous=bool(support.all()), y_rank=rank(y[~support]))
        if args.original:
            evidence, delta = transport(x, y, ~support, K)
            entry.update(evidence)
            if delta is not None:
                key = f"correction_{name}"
                representative = f"representative_{name}"
                direct_lanes[key] = delta
                direct_lanes[representative] = x ^ delta
                np.asarray(evidence["a_rows"], dtype="<u4").tofile(args.out / f"A-{name}.u32")
                delta.astype("<u4").tofile(args.out / f"{key}.u32")
                entry["correction_sha256"] = sha((args.out / f"{key}.u32").read_bytes())
        else:
            entry["known_x_rank"] = rank(x[~support])
            entry["joint_rank_lower_bound"] = rank(
                x[~support].astype(np.uint64) | (y[~support].astype(np.uint64) << K))
        result["regions"][name] = entry

    if args.direct:
        for bitorder, digest, products in direct_products(reps, flip, direct_lanes):
            result[f"matrix_{bitorder}_sha256"] = digest
            if bitorder == "little" and digest != WAVE_SHA:
                raise ValueError("wave hash mismatch: check transversal ordering")
            for name, values in products.items():
                key = f"product-{name}.u32" if name.startswith("correction_") else f"{name}.u32"
                values.astype("<u4").tofile(args.out / key)
                result["products"][name] = summarize_product(values)
                if name == "flipped_Y" and not values.any():
                    # Then B Y = E Y. The original nullity of record is K.
                    for region in ("flipped", "coordinate_0_star"):
                        support = regions[region]
                        entry = result["regions"][region]
                        entry["small_region_rank_certificate"] = small_region_rank(
                            reps, support, ey, entry["y_rank"])
                if name == "flipped_X":
                    p15 = np.array([np.bitwise_xor.reduce(values[(y & (1 << j)) != 0], initial=0)
                                    for j in range(K)], dtype="<u4")
                    p15.tofile(args.out / "H-direct.u32")
                    result["p15_direct_pairing_rank"] = rank(p15)
                    result["syndrome_disagreements"] = summarize_product(values ^ ex)
                if name.startswith("correction_"):
                    residual = values ^ ex
                    residual.astype("<u4").tofile(args.out / f"residual-{name}.u32")
                    result["products"][name]["residual"] = summarize_product(residual)
    (args.out / "report.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
