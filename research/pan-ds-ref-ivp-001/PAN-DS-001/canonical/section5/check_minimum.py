"""Reproduce the fixed-sector homogeneous minimum in the accompanying paper.

Requires NumPy and SciPy. Run: python3 check_minimum.py
The seven metric scales are in eleven-dimensional Planck units. The proper
length of a winding includes the fibre tilt and shear in the metric.
"""

import numpy as np
from scipy.optimize import root
from scipy.special import gamma

L_REF = np.array(
    [1681871.0, 8275.79, 185.290139, 122.606849, 1243.45366, 93.222734, 196.476972]
)
D_REF = 2.58348126682962e-17
Q = (2 * np.pi) ** 3
CAS = 256 * ((2 * np.pi) ** 8 / 2) * gamma(5.5) / (2 * np.pi**5.5)
N_T, N1, N2, G_EFF = 4, 2 / 3, 2 / 3, 79968 - 2
TREE_LABELS = ["detuning", "shear", "flux 1", "flux 2", "flux 3", "wall"]


def images(cutoff):
    """Fold four independent signs. Keep t of either sign relative to s."""
    u0, v0, f0, w0, z0 = 158.0, 106.0, 1150.0, 81.0, 177.0
    axes = [np.arange(0.5, cutoff / length, 1.0) for length in (u0, v0, z0)]
    u, v, z = np.meshgrid(*axes, indexing="ij")
    uvz = np.array([u.ravel(), v.ravel(), z.ravel()])
    base = np.sum((uvz * np.array([u0, v0, z0])[:, None]) ** 2, axis=0)
    pieces = []
    for s in np.arange(0.5, cutoff / w0, 1):
        reach = np.sqrt(cutoff**2 - (s * w0) ** 2) / f0
        for t in np.arange(
            np.ceil(5 * s / 6 - reach - 0.5) + 0.5, 5 * s / 6 + reach, 1
        ):
            mask = base + (s * w0) ** 2 + ((t - 5 * s / 6) * f0) ** 2 <= cutoff**2
            if np.any(mask):
                u, v, z = uvz[:, mask]
                pieces.append(
                    np.array(
                        [u, v, np.full_like(u, t - 5 * s / 6), np.full_like(u, s), z]
                    )
                )
    return np.concatenate(pieces, axis=1)


def tree(x, n1=N1, geff=G_EFF):
    """Individual contributions to the inner potential in D_ref units."""
    X, Y, U, V, F, W, Z = L_REF * np.exp(x[:7])
    dx, dy, dw, beta = x[7:]
    a = N_T * F / (X * Y)
    ell = 8 * Q / (U * V * F * Z)
    r1 = Q * n1 / (X * V * W * Z)
    r2 = Q * N2 / (Y * U * W * Z)
    r3 = Q * (geff + 16 * beta**2) / (X * Y * F * Z)
    return (
        np.array(
            [
                (a - ell) ** 2 / 4,
                ell**2 * (dx**2 + dy**2 + dw**2) / 4,
                (r1 - ell * dw * dx) ** 2 / 4,
                (r2 + ell * dw * dy) ** 2 / 4,
                (r3 - ell * dx * dy) ** 2 / 4,
                2 * Q / Z * (1 / (3 * (X * U) ** 2) + (4 * beta / (X * Y)) ** 2),
            ]
        )
        / D_REF
    )


def tree_derivatives(x, n1=N1, geff=G_EFF):
    eye = np.eye(len(x))
    return np.column_stack(
        [tree(x + 1e-20j * row, n1, geff).imag / 1e-20 for row in eye]
    )


def casimir(x, j):
    """Positive inner winding magnitude and its gradient, in D_ref units."""
    U, V, F, W, Z = L_REF[2:] * np.exp(x[2:7])
    u, v, t, s, z = j
    u2, v2, z2 = (U * u) ** 2, (V * v) ** 2, (Z * z) ** 2
    w = W * s
    ft = F * t
    fw = ft + x[9] * w
    r2 = u2 + v2 + fw**2 + w**2 + z2
    term = 16 * CAS / D_REF * r2 ** (-5.5)
    coeff = -11 * term / r2
    grad = np.zeros(11)
    for i, ds in zip(
        [2, 3, 4, 5, 6, 9], [u2, v2, fw * ft, w * w + fw * x[9] * w, z2, fw * w]
    ):
        grad[i] = np.sum(coeff * ds)
    return np.sum(term), grad


def value_gradient(x, j, n1=N1, geff=G_EFF):
    d, gd = casimir(x, j)
    inner = tree(x, n1, geff).sum() - d
    gi = tree_derivatives(x, n1, geff).sum(axis=0) - gd
    gi[:7] -= inner
    rescale = np.exp(-sum(x[:7]))
    return rescale * inner, rescale * gi


def hessian(x, j, n1=N1, geff=G_EFF):
    step = 1e-6
    eye = np.eye(len(x))
    mat = np.column_stack(
        [
            (
                value_gradient(x + step * v, j, n1, geff)[1]
                - value_gradient(x - step * v, j, n1, geff)[1]
            )
            / (2 * step)
            for v in eye
        ]
    )
    return (mat + mat.T) / 2


def fit(j, start=None):
    """Return a numerically resolved local minimum in the dimensionless fields."""
    if start is None:
        start = np.zeros(11)

    def fun(x):
        return value_gradient(x, j)[1]

    ans = root(fun, start, jac=lambda x: hessian(x, j), tol=2e-10)
    if not ans.success:
        raise RuntimeError(f"Stationary-point solver failed: {ans.message}")
    x = ans.x
    if not np.all(np.isfinite(x)):
        raise RuntimeError("Nonfinite field at the candidate minimum")
    val, grad = value_gradient(x, j)
    if not np.isfinite(val) or not np.all(np.isfinite(grad)):
        raise RuntimeError("Nonfinite energy or gradient at the candidate minimum")
    residual = np.max(np.abs(grad))
    if residual > 1e-8:
        raise RuntimeError(f"Gradient too large at the candidate minimum: {residual:g}")

    mat = hessian(x, j)
    if not np.all(np.isfinite(mat)):
        raise RuntimeError("Nonfinite Hessian at the candidate minimum")
    eig = np.linalg.eigvalsh(mat)
    # Reject negative, flat and numerically singular directions.
    floor = len(x) * np.finfo(float).eps * np.max(np.abs(eig))
    if not np.all(np.isfinite(eig)) or eig[0] <= floor:
        raise RuntimeError(f"Hessian is not numerically positive definite: {eig[0]:g}")

    # On a runaway such as exp(-x), the slope and curvature can both be
    # tiny while the Newton step is still of order one in field units.
    step = np.max(np.abs(np.linalg.solve(mat, grad)))
    if not np.isfinite(step) or step > 1e-8:
        raise RuntimeError(f"Newton step too large at the candidate minimum: {step:g}")
    return x


if __name__ == "__main__":
    j = images(3800.0)
    x = fit(j)
    val, grad = value_gradient(x, j)
    mat = hessian(x, j)
    print("Representatives =", j.shape[1], "; each has multiplicity 16")
    print("Lengths =", L_REF * np.exp(x[:7]))
    print("Shears and nonflat Wilson amplitude =", x[7:])
    print("Energy / D_ref =", val, "; max absolute gradient =", max(abs(grad)))
    print("Hessian eigenvalues =", np.linalg.eigvalsh(mat))
    assert abs(val - 0.0010068417) < 2e-9 and np.linalg.eigvalsh(mat)[0] > 0.016
