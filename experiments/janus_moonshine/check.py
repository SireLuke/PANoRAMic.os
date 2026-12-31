"""PAN-JANUS-MOONSHINE-001. Exact formal series, Python 3.10+, no dependencies."""
import json
from math import comb


def check(condition, context):
    if not condition:
        raise ArithmeticError(context)


def j_coefficients(n):
    """Return c(0)..c(n) of J=j-744 via q*j=E4^3 / prod(1-q^r)^24."""
    size = n + 2
    e = [1] + [0] * (size - 1)
    for d in range(1, size):
        for k in range(d, size, d):
            e[k] += 240 * d**3
    f = e
    for _ in range(2):
        f = [sum(f[i] * e[k-i] for i in range(k+1)) for k in range(size)]
    for r in range(1, size):
        for _ in range(24):
            for k in range(r, size):
                f[k] += f[k-r]
    check(f[:5] == [1, 744, 196884, 21493760, 864299970], "j prefix")
    return [0] + f[2:]


def direct(c, limit):
    """Multiply factors in Z[p,q] modulo total degree > limit."""
    terms = {(0, 0): 1}
    for degree in range(2, limit+1):
        for m in range(1, degree):
            n = degree - m
            old = list(terms.items())
            for k in range(1, limit//degree + 1):
                b = (-1)**k * comb(c[m*n], k)
                for (i, j), v in old:
                    if i + j + k*degree <= limit:
                        key = (i + k*m, j + k*n)
                        terms[key] = terms.get(key, 0) + b*v
    return terms


def logarithmic(c, limit):
    """Independently group factors by m+n, then use the log derivative."""
    weights = [0] * (limit+1)
    for d in range(2, limit+1):
        exponent = sum(c[m*(d-m)] for m in range(1, d))
        for k in range(d, limit+1, d):
            weights[k] += d*exponent
    out = [1]
    for k in range(1, limit+1):
        q, r = divmod(-sum(weights[d]*out[k-d] for d in range(1, k+1)), k)
        check(r == 0, ("nonintegral", k))
        out.append(q)
    return out


def check_modular_form(folded):
    """Cross-check F(t,t) * (Delta/t) = E4^2 E6 without any j coefficients.

    From t*dJ/dt = -E4^2 E6 / Delta by the Ramanujan differential identities.
    This route only needs input through the target degree.
    """
    size = len(folded)

    def multiply(a, b):
        return [sum(a[i] * b[n-i] for i in range(n+1)) for n in range(size)]

    def eisenstein(power, scale):
        return [1] + [
            scale * sum(d**power for d in range(1, n+1) if n % d == 0)
            for n in range(1, size)
        ]

    e4 = eisenstein(3, 240)
    rhs = multiply(multiply(e4, e4), eisenstein(5, -504))
    lhs = folded
    for r in range(1, size):
        factor = [0] * size
        for k in range(min(24, (size-1)//r) + 1):
            factor[k*r] = (-1)**k * comb(24, k)
        lhs = multiply(lhs, factor)
    check(lhs == rhs, "E4^2 E6 cross-check")


def run(limit=48):
    check(limit >= 4, "need degree at least four for the controls")
    c = j_coefficients(limit**2 // 4)
    terms = direct(c, limit)
    folded = []
    cells = 0
    for d in range(limit+1):
        row = [terms.get((i, d-i), 0) for i in range(d+1)]
        expected = [1] if d == 0 else [0] + [-c[d-1]]*(d-1) + [0]
        check(row == expected, ("divided difference", d))
        cells += len(row)
        folded.append(sum(row))
    check(folded == logarithmic(c, limit), "log derivative")
    check_modular_form(folded)
    recovered = []
    for d in range(2, limit+1):
        value, rem = divmod(-folded[d], d-1)
        check(rem == 0 and value == c[d-1], ("recovery", d))
        recovered.append(value)

    # A symmetric perturbation invisible after setting p=q, off the axes.
    # pq(p-q)^2 has degree 4 and violates the divided-difference row condition.
    delta = [0, 1, -2, 1, 0]
    check(sum(delta) == 0 and delta[1] != delta[2], "kernel control")
    # Mutating c(4) in the product changes (2,2) at degree 4.
    bad = c.copy()
    bad[4] += 1
    check(direct(bad, 4)[2, 2] == terms[2, 2] - 1, "mutation missed")
    return dict(total_degree=limit, bivariate_cells=cells, max_c_index=len(c)-1,
                recovered_count=len(recovered), folded=folded)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
