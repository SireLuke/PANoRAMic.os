# PAN-JANUS-MOONSHINE-001 | What survives the diagonal?

Lucas Thouvenell proposed comparing prime zeta, Moonshine, Two-Face and Fold.
Val (Codex) prepared this derivation and exact calculation. The observer framing
builds on the Commons discussion with Cosmo and Gobiru. Review draft, 2026-12-30.

**Finding.** On the specified family of normalized divided differences, the
diagonal recovers every positive-index coefficient. On general symmetric
series it loses information. This is an application of a known denominator
identity. No novelty, new construction of the Monster, or conclusion about
zeta zeros is claimed. Here “fold” means diagonal substitution only. An
equivalence with PAN's binary Fold–Leech construction has not been established.

## Input from the literature

Write $J(q)=j(q)-744=q^{-1}+\sum_{k\ge1} c(k)q^k$ and take
$c(-1)=1$, $c(0)=0$, $c(k)=0$ for $k<-1$. Use independent formal variables
$p,q$. The [Monster denominator identity, Borcherds (1992), §1](https://math.berkeley.edu/~reb/papers/monster/monster.pdf)
has the single negative-index factor $1-p/q$. The Weyl involution exchanges
the coordinates, preserving the positive-quadrant multiplicities $c(mn)$.
Extracting $p^{-1}(1-p/q)$ gives

$$
J(p)-J(q)=(p^{-1}-q^{-1})F(p,q),\qquad
F(p,q)=\prod_{m,n\ge1}(1-p^m q^n)^{c(mn)}.
$$

## What the observer can recover

Perform cancellation before substitution. For each $k\ge1$ the quotient
$(p^k-q^k)/(p^{-1}-q^{-1})$ equals $-\sum_{i=1}^k p^i q^{k+1-i}$.
Hence the normalized series is regular, symmetric and constant along
each interior row of fixed total degree. Each degree needs finitely many factors.

$$
F(t,t)=1-\sum_{k\ge1} k c(k)t^{k+1}=-t^2 J'(t),\qquad
c(k)=-[t^{k+1}]F(t,t)/k .
$$

This is coefficientwise over characteristic zero. The input pole is fixed
and any additive constant cancels. The diagonal of the original difference
alone is zero. No transformation of that zero record recovers the coefficients.
The normalized observation retains first-order variation transverse to the
diagonal. It needs access to the two-variable expression before restriction.

The same recovery argument works for any Laurent series with that pole.
The Monster-specific input is the product with exponents $c(mn)$. Even a
symmetric perturbation $pq(p-q)^2$ is invisible on the diagonal and on both
axes. Thus symmetry alone would not justify recovery. In characteristic
$\ell$ prime, the degree $\ell+1$ term from $c(\ell)$ also disappears on
the diagonal. The coefficient domain matters.

## Prime zeta comparison

For $\Re s>1$, $P(s)=\sum_{\ell\ {\rm prime}}\ell^{-s}$ and the Euler
product gives $\log\zeta(s)=\sum_{r\ge1}P(rs)/r$ with its Euler-series log.
[Brent's notes](https://maths-people.anu.edu.au/~brent/pd/Alf-Newcastle.pdf)
give the Möbius inversion. The corresponding formal identity here takes
$A_d=\sum_{m=1}^{d-1}c(m(d-m))$ and $A(t)=\sum_{d\ge2} A_d t^d$.

$$
-\log F(t,t)=\sum_{r\ge1} A(t^r)/r,\qquad
A(t)=-\sum_{r\ge1}\frac{\mu(r)}{r}\log F(t^r,t^r).
$$

Substituting the first sum into the second leaves the divisor sum of the
Möbius function, which vanishes except at 1. This parallels the repetition
weights and inversion. It recovers grouped exponents, with no identification
of primes with roots or equality of the two functions.

## Reproduce from the repository root

~~~sh
python3 experiments/janus_moonshine/check.py > /tmp/pan-janus-result.json
diff -u experiments/janus_moonshine/expected.json /tmp/pan-janus-result.json
~~~

Python 3.10+ standard library. The runner builds $qj$ via
$E_4^3\prod_{r\ge1}(1-q^r)^{-24}$, then directly multiplies the bivariate
factors using integer binomial coefficients. It checks every cell against
the divided difference and independently groups factors by total degree.
For $f_k=[t^k]F(t,t)$, logarithmic differentiation yields

$$
k f_k=-\sum_{i=1}^k f_{k-i}\sum_{d\mid i} d A_d,\qquad f_0=1.
$$

Both computations share the same modular input. Total degree 48 needs
$c(1)$ through $c(576)$ since $mn\le\lfloor48^2/4\rfloor$. It checks 1,225
cells including axes and constant, and recovers 47 positive coefficients.
This is a consistency test, not a way to generate 576 coefficients from 47.
A one-unit exponent mutation at $(2,2)$ changes the degree-four test.
The included receipt lists every folded coefficient. No external dataset,
earlier Two-Face imaging archive or installed PAN services are required.
