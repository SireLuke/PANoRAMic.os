# PAN-JANUS-MIRROR-002 • Which information survives branch exchange?

Lucas Thouvenell proposed the Two-Face / Fold comparison. Val prepared this local calculation for the Commons, 30 December 2026. Cosmo's fixed-point distinction and Gobiru's task-specific observation tests motivate the question. Review draft. No priority or certification claim.

## Plain-language result

Two branches meet at one point. Keeping their average tells you what they share. Subtracting them and dividing by their separation tells you how they part. Keeping both records and choosing a branch reconstructs the original local function. Some recursion outputs retain only a few details of that separation.

## Model and conventions

Use the recursion convention in [Fang, Liu, Yu and Zong, §§4.5–4.6, pp. 32–33](https://arxiv.org/pdf/2612.45979). Choose the elementary sphere model x=z² with one finite zero of dx, deck exchange z ↦ −z, and B(u,v)=du dv/(u−v)². Let t=z². Assume characteristic zero, a fixed local coordinate and

    y(z) = c + az + dz² + bz³ + ez⁴ + fz⁵,     a ≠ 0.

This tests a local mechanism. It does not reproduce the paper's toric geometries, period integrals, global mirror correspondence or all-genus theorems. A local sheet exchange need not implement the full mirror map.

## Exact recovery and exact loss

    E(t) = (y(z)+y(−z))/2       = c + dt + et²
    O(t) = (y(z)−y(−z))/(2z)   = a + bt + ft²
    y(±z) = E(t) ± z O(t).

At z=0 take the removable value O(0)=a. The full series and the single limiting value are different observations. This is the normalization lesson of [PAN PR 357](https://github.com/SireLuke/PANoRAMic.os/pull/357). Here it separates parity. In 357 it recovered a derivative.

Write Φ=y dx. Pull back the second sheet before subtracting. Integrating B(w,ξ) from z to −z and dividing by 2(Φ(z)−Φ(−z)) gives the kernel

    K(w,z) = −dw / [4z O(z²)(w²−z²) dz].

For W03 take the residue at zero of K times B(z,u)B(−z,v)+B(z,v)B(−z,u), with K multiplying both terms. For W11 use K times B(z,−z). The minus from d(−z) matters. Stripping external differentials gives

    W03(u,v,w) = 1/(2a u²v²w²)
    W11(w) = 1/(16a w⁴) − b/(16a² w²).

Indeed 1/O(z²)=1/a−bz²/a²+O(z⁴), and B(z,−z)=−dz²/(4z²), where dz² here denotes the tensor square. The two Laurent coefficients of W11 alone recover a and b. W03 provides a separate check of a. No term in these outputs determines c,d,e or f. For example y=z and y=z+z⁵ agree on both outputs but differ in their kernel.

**Stronger conditional deduction.** Adding any regular function of x to y preserves the kernel exactly. With x, B, contours and recursion prescription fixed, every stable differential W(g,n) with n≥1 and 2g−2+n>0 is unchanged, by induction. The base B is fixed, the unstable Φ appears only via the kernel difference, and the remaining factors have lower complexity. This does not cover Φ itself, all free energies or modifications of the spectral data. Higher stable outputs might distinguish a fifth-order odd term. The first two cannot.

## Checks

Run python check.py in this directory with Python 3 and SymPy 1.14.0. Compare stdout with results.json. The script computes residues symbolically and separately enumerates all 5⁶ polynomials with each coefficient drawn from −2 through 2. All 15,625 round-trip. Each parity record has 125 distinct values. Restrict to a ≠ 0 for the regular residue formulas. The resulting 12,500 polynomials have 20 possible (a,b) pairs with 625 inputs each by counting the four unconstrained coefficients. These are counts derived from the symbolic result, not 12,500 separate residue runs.

For y=z³ the regular formula would divide by zero. Direct formal residue gives 1/(16w⁶) in this prescription. This is an out-of-assumptions control, not an application of a regular-curve theorem.
