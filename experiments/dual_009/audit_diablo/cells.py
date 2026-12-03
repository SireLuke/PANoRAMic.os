#!/usr/bin/env python3
"""Shared helpers for the DUAL-009 audit scripts: coordinate-model orbit pairs in the filed
enumeration order, and the sign-form map T(m).

T(m) = sum over orbit pairs o of s_o * Q_o  (mod 2), where s_o is bit o of the mask m and
Q_o = sum over the roots j of orbit o of c_j c_j^T (mod 2), c_j = lattice coordinates of root j
in the Bourbaki simple-root basis, taken mod 2 (an 8x8 symmetric GF(2) matrix, flattened to 64 bits).
"""
import numpy as np


def orbit_pairs():
    R = []
    for i in range(8):
        for j in range(i + 1, 8):
            for a in (-2, 2):
                for b in (-2, 2):
                    v = [0] * 8; v[i] = a; v[j] = b; R.append(tuple(v))
    for k in range(256):
        v = tuple(-1 if (k >> i) & 1 else 1 for i in range(8))
        if sum(x < 0 for x in v) % 2 == 0:
            R.append(v)
    neg = lambda v: tuple(-x for x in v)
    g = lambda v: (v[1], v[2], v[3], v[4], v[5], v[6], v[0], v[7])
    seen = set(); O = []
    for v in R:
        if v in seen: continue
        orb = []; u = v
        while True:
            orb.append(u); seen.add(u); seen.add(neg(u)); u = g(u)
            if u == v: break
        O.append(orb)
    return O


def lattice_coords_mod2():
    # Bourbaki simple roots in real coordinates; doubled coordinates are halved before solving.
    S = np.zeros((8, 8))
    S[0] = [.5, -.5, -.5, -.5, -.5, -.5, -.5, .5]
    S[1] = [1, 1, 0, 0, 0, 0, 0, 0]
    S[2] = [-1, 1, 0, 0, 0, 0, 0, 0]
    for i in range(3, 8):
        S[i, i - 1] = 1; S[i, i - 2] = -1
    assert abs(abs(np.linalg.det(S)) - 1) < 1e-9
    def coords(v):
        c = np.linalg.solve(S.T, np.array(v, dtype=float) / 2)
        ci = np.rint(c).astype(int)
        assert np.allclose(c, ci), (v, c)
        return ci % 2
    return coords


def sign_form_rows():
    """Return (Mq, rowints): Mq is 18x64 over GF(2); rowints are the same rows as Python ints."""
    O = orbit_pairs(); coords = lattice_coords_mod2()
    rows = []
    for o in O:
        Q = np.zeros((8, 8), dtype=int)
        for v in o:
            c = coords(v); Q ^= np.outer(c, c)
        rows.append(Q.flatten() & 1)
    Mq = np.array(rows, dtype=np.uint8)
    rowints = [int("".join(map(str, r)), 2) for r in Mq]
    return Mq, rowints


def T_of(m, rowints):
    t = 0
    for i in range(18):
        if (m >> i) & 1: t ^= rowints[i]
    return t


def nullspace_left(M):
    """Rank and left null space (as rows) of a GF(2) matrix."""
    n, m = M.shape
    A = np.concatenate([M.copy(), np.eye(n, dtype=np.uint8)], axis=1)
    r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if A[i, c]), None)
        if p is None: continue
        A[[r, p]] = A[[p, r]]
        for i in range(n):
            if i != r and A[i, c]: A[i] ^= A[r]
        r += 1
    return r, A[r:, m:]
