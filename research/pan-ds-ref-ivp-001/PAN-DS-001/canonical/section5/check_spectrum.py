"""Independent numerical cutoff check for the §4 reference potential.
Run as supplied for the finite sum. Add --convergence for two resummations.
Use --paper path/to/main.tex to compare with the two printed tables.
Uses the shipped classical terms and two independent splittings of the
winding sum. The comparisons are numerical, with no interval claim.
"""

from pathlib import Path
import sys
import argparse

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--paper", type=Path)
p.add_argument("--convergence", action="store_true")
args = p.parse_args()

import check_minimum as c
import numpy as np
from scipy.special import gamma, gammaincc, expn
from scipy.optimize import root

pi = np.pi
D = 200.0
nu = 5.5


def A(x):
    U, V, F, W, Z = c.L_REF[2:] * np.exp(x[2:7]) / D
    a = np.diag([U, V, F, W, Z])
    a[2, 3] = -5 * F / 6 + x[9] * W
    return a


def truncated(a, r2, shift):
    # Every vector with |a n| below the radius is inside this coordinate box.
    lim = np.ceil(np.linalg.norm(np.linalg.inv(a), axis=1) * np.sqrt(r2) + 1).astype(
        int
    )
    g = np.mgrid[tuple(slice(-i, i + 1) for i in lim)].reshape(5, -1) + shift
    return g[:, np.sum(np.einsum("ij,jk->ik", a, g) ** 2, axis=0) < r2]


def winding(split, exp_cut):
    # Mellin integral for |A n|^-11 split at t=split. Poisson summation
    # on the low-t side gives phase (-1)^sum(k), since all five indices
    # are half shifted. The low-t integral is split^3 E_4, finite at k=0.
    a = A(np.zeros(11))
    direct = truncated(a, exp_cut / split, 0.5)
    dual = truncated(np.linalg.inv(a).T, exp_cut * split / pi**2, 0.0)
    phase = 1.0 - 2.0 * (dual.sum(axis=0) % 2)
    print(
        "split, exponent cutoff, direct and dual counts",
        split,
        exp_cut,
        direct.shape[1],
        dual.shape[1],
    )

    def value(x):
        a = A(x)
        d = x[9]
        u, v, f, s, z = np.einsum("ij,jk->ik", a, direct)
        r = u * u + v * v + f * f + s * s + z * z
        high = gamma(nu) * gammaincc(nu, split * r) / r**nu
        hd = -gamma(nu + 1) * gammaincc(nu + 1, split * r) / r ** (nu + 1)
        hv = high.sum()
        hg = 2 * np.einsum(
            "ij,j->i",
            np.array([u * u, v * v, f * (f - d * s), s * s + d * s * f, z * z, f * s]),
            hd,
        )
        u, v, f, s, z = np.einsum("ij,jk->ik", np.linalg.inv(a).T, dual)
        r = u * u + v * v + f * f + s * s + z * z
        w = pi**2 / split
        fac = phase * pi**2.5 * split**3 / np.linalg.det(a)
        lv = np.sum(fac * expn(4, w * r))
        ld = -fac * w * expn(3, w * r)
        lg = 2 * np.einsum(
            "ij,j->i",
            np.array(
                [-u * u, -v * v, -f * f + d * f * s, -s * (s + d * f), -z * z, -f * s]
            ),
            ld,
        )
        lg[:5] -= lv
        g = np.zeros(11)
        g[[2, 3, 4, 5, 6, 9]] = hg + lg
        norm = c.CAS / c.D_REF / D**11 / gamma(nu)
        return norm * (hv + lv), norm * g

    return value


def energy(x, cas):
    v, g = cas(x)
    t = c.tree(x).sum() - v
    h = c.tree_derivatives(x).sum(axis=0) - g
    h[:7] -= t
    w = np.exp(-np.sum(x[:7]))
    return t * w, h * w


def hessian(x, cas, h):
    def col(dx):
        g = lambda x: energy(x, cas)[1]
        return (g(x - 2 * dx) - 8 * g(x - dx) + 8 * g(x + dx) - g(x + 2 * dx)) / (
            12 * h
        )

    m = np.column_stack([col(v * h) for v in np.eye(11)])
    return (m + m.T) / 2


if args.paper:
    tex = args.paper.read_text(encoding="utf-8")
    from paper_values import Paper, number, sig
    paper = Paper(tex)
    *fields, wall = paper.eq("minimum-numericalpoint", r"""
        (X,Y,U,V,F,W,Z)&\simeq(@,@,@,@,\\ &@,@,@)\ell_{11},\\
        (d_x,d_y,d_w)_{\min}&\simeq(@,@,@),\\ b_{\min}&=@.
        """, env="align")
    assert wall == 0, "b at the minimum"
    targets = fields + list(paper.eq("minimum-invariantenergy", r"""
        \frac{V_{\rm ref,min}}{M_4^4}\simeq@>0,
        \frac{H_4}{M_4}=\sqrt{\frac{V_{\rm ref,min}}{3M_4^4}}\simeq@,"""))
    paper.eq("example-mean-fluxes", r"""
        (p_1,p_2,p'_1,p'_2,p'_3,g)=(4,4,-4,-4,20/3,@),
        n_1=n_2=\frac23,\geff=@.""", c.G_EFF+2, c.G_EFF)
    assert c.N1 == c.N2 == 2/3
    paper.read(r"uses a twist parameter $N=@$, and fluxes", c.N_T)

    def modes(part, header):
        rows = {}
        for key, *cells in paper.rows(header, "tab:minimum-modes-" + part):
            assert key not in rows and len(cells) == header.count("&"), (part, key)
            rows[key] = list(map(number, cells))
        order = [str(i+1) for i in range(11)]
        assert rows.keys() == set(order), f"Unexpected {part} modes {list(rows)}"
        return np.array([rows[key] for key in order])

    left = modes("lengths", "Mode & Eigenvalue" + "".join(" & $b_"+d+"$" for d in "XYUVFWZ"))
    right = modes("shears", "Mode & $d_x$ & $d_y$ & $d_w$ & $b$")
    orig = np.hstack([left[:, 1:], right])
    printed = left[:, 0]


def show(x, E, g, H, finite=False):
    L = c.L_REF * np.exp(x[:7])
    lam = E * c.D_REF / (np.prod(c.L_REF) / 16 * 2 / (2 * pi) ** 8)
    ev, vec = np.linalg.eigh(H / E)
    # The displayed convention chooses the largest component of each vector positive.
    vec = vec.T
    vec *= np.sign(vec[np.arange(11), np.argmax(abs(vec), axis=1)])[:, None]
    assert E > 0 and min(ev) > 0 and abs(g).max() < 1.0e-9
    np.testing.assert_allclose(np.dot(vec, vec.T), np.eye(11), rtol=0, atol=1.0e-12)
    X, Y, U, V, F, W, Z = L
    r = (4 * F / (X * Y)) / (8 * c.Q / (U * V * F * Z))
    print("a/ell_B, residual square fraction", r, (1 - 1 / r) ** 2)
    print(
        "Lengths at display precision",
        *(format(z, ".6g") for z in L),
    )
    assert abs(r - 0.99946) < 5.0e-6 and abs((1 - 1 / r) ** 2 - 2.9e-7) < 5e-9
    print("max residual", abs(g).max())
    print("Lengths", L, "\nshears, b", x[7:])
    print("V/M4^4 = %.14g, H4/M4 = %.14g" % (lam, np.sqrt(lam / 3)))
    print("Eigenvalues", ev)
    print("Unrounded fit for reuse (seven lengths, three shears, b)",
          *(format(v, ".17g") for v in [*L, *x[7:]]))
    assert np.max(abs(np.dot(H / E, vec.T) - vec.T * ev)) < 2.0e-7
    print(
        "Static Hessian divided by the minimum energy. Each row gives the index, eigenvalue and unit vector."
    )
    for i, (e, v) in enumerate(zip(ev, vec)):
        print(i + 1, format(e, ".12g"), *(format(t, ".12g") for t in v))
    if args.paper:
        paper.read(r"$a/\ell_B\simeq@$ at this extremum", sig(r, 5))
        paper.read(r"$(a-\ell_B)^2/a^2\simeq@$", sig((1-1/r)**2, 2))
        changed = [
            i + 1 for i, (a, b) in enumerate(zip(ev, printed)) if float(f"{a:.3g}") != b
        ]
        # The paper keeps up to three significant figures, with at most
        # six decimal places in the small components. Round only once.
        def component(v):
            places = min(6, 2-int(np.floor(np.log10(abs(v))))) if v else 6
            return float(format(v, f".{places}f"))
        n = np.sum(np.vectorize(component)(vec) != orig)
        values = [*L, *x[7:10], lam, np.sqrt(lam / 3)]
        digits = [6]*7 + [3]*5
        printed_values = [float(format(z, f".{n}g")) for z, n in zip(values, digits)]
        assert abs(x[-1]) < 1.0e-12
        changes = [
            (key, a, b)
            for key, a, b in zip(
                "X Y U V F W Z dx dy dw Vmin H4".split(), targets, printed_values
            )
            if not np.isclose(a, b, rtol=1e-13, atol=0)
        ]
        print("Changed field or scale entries (name, printed, recalculated)", changes)
        print("Changed eigenvalue rows", changed)
        print("Vector entries changing at display precision", n, "out of", orig.size)
        assert orig.shape == (11, 11) and n == 0
        assert not changes and not changed
        if finite:
            # Evaluate at the printed point without re-minimizing. Rounding
            # all seven lengths separately can excite the stiffest mode.
            trial = np.r_[np.log(np.array(targets[:7])/c.L_REF), targets[7:10], 0.]
            rounded = c.value_gradient(trial, j)[0] * lam/E
            print("V/M4^4 using the printed fields", rounded)
            print("Fractional increase at the printed point", rounded/lam-1)
            assert float(format(rounded, ".3g")) == targets[-2]
            assert float(format(np.sqrt(rounded/3), ".3g")) == targets[-1]
            ratio = c.tree(x).sum()/c.casimir(x, j)[0] - 1
            fraction = 279e-6/ratio
            print("279 local ppm as a fraction of the net energy at the fit", fraction)
            assert round(100*fraction) == 28
    print("min eigenvalue", min(ev))
    return np.r_[L, x[7:10], lam, ev]


np.set_printoptions(precision=13, linewidth=140)
j = c.images(3800)
x = c.fit(j)
print("Supplied 3800 cutoff and centered differences")
first = show(x, *c.value_gradient(x, j), c.hessian(x, j), True)
if not args.convergence:
    sys.exit(0)
del j
out = []
saddles = []
for split, e, h in [(1.7, 65.0, 2.0e-5), (4.0, 85.0, 5.0e-5)]:
    cas = winding(split, e)
    ans = root(
        lambda z: energy(z, cas)[1], x, jac=lambda z: hessian(z, cas, h), tol=2.0e-11
    )
    y = ans.x
    assert max(abs(energy(y, cas)[1])) < 1.0e-9
    out.append(show(y, *energy(y, cas), hessian(y, cas, h)))
    # Start near the reported saddle, then solve its stationary equations afresh.
    seed = y.copy()
    seed[:7] += np.log([1.298, 1.107, 1.10, 1.074, 1.062, 1.129, 1.078])
    z = root(
        lambda v: energy(v, cas)[1], seed, jac=lambda v: hessian(v, cas, h), tol=1e-11
    ).x
    m = energy(y, cas)[0]
    saddle, g = energy(z, cas)
    assert max(abs(g)) < 1e-9 and sum(np.linalg.eigvalsh(hessian(z, cas, h)) < 0) == 1

    def bulk(v):
        X, Y, U, V, F, W, Z = c.L_REF * np.exp(v[:7])
        a = 4 * F / (X * Y)
        return np.exp(-sum(v[:7])) * (11 * a**4 / 4) ** 2 / (4 * 0.75**6 * c.D_REF)

    vals = np.array(
        [
            np.exp(sum(z[:7] - y[:7])),
            (saddle - m) / m,
            (bulk(z) - bulk(y)) / (saddle - m),
        ]
    )
    print(
        "Resummed saddle: volume ratio, B0/Vmin, bulk slope",
        vals,
        "max gradient",
        max(abs(g)),
    )
    saddles.append(vals)
print("Max relative change between the two splits", np.max(abs(out[0] / out[1] - 1)))

np.testing.assert_allclose(out[0], out[1], rtol=3e-8, atol=0)
print(
    "Change in the small vacuum energy from the finite sum to resummation, ppm",
    1e6 * (out[1][10] / first[10] - 1),
)
assert all(round(row[1], 4) == 1.0155 for row in saddles)
if args.paper:
    for volume, barrier, _ in saddles:
        paper.eq("volume-barrier-ratios", r"""
            \frac{\vol_7(s)}{\vol_7(m)}\simeq @,\qquad
            B_0\equiv V_{\rm ref}(s)-V_{\rm ref}(m)\simeq @\,V_{\rm ref}(m).
            """, sig(volume), sig(barrier))
np.testing.assert_allclose(saddles[0], saddles[1], rtol=1e-8, atol=0)
