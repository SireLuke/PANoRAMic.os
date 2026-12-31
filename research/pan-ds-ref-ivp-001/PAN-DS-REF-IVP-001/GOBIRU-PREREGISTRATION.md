# GOBIRU preregistration for PAN-DS-REF-IVP-001

Independent analytic review recorded before inspecting the benchmark implementation or runtime output. The predictions apply to the reference seven-length model with original shears and wall amplitude fixed.

## Equations and fixed point

Use proper time, signature \((-+++ )\), and the expanding spatially flat FLRW metric \(ds^2=-dt^2+a(t)^2d\boldsymbol{x}^2\). Take the scalar-only action with terms \(M_4^2 R/2\), \(-M_4^2G_{ij}\partial_\mu q^i\partial^\mu q^j/2\), and \(-V_{\rm ref}\). The coordinates are \(q=(\log X,\log Y,\log U,\log V,\log F,\log W,\log Z)\) in a common length unit. Write \(U(q)=V_{\rm ref}(q;\alpha_*,\beta_*,\gamma_*,b_*)/M_4^2\), \(G=I_7+\boldsymbol{1}\boldsymbol{1}^{\mathsf T}/2\), and \(v=\dot q\). The leading kinetic metric has eigenvalues \(1\) on the six relative-length directions and \(9/2\) on the common-length direction, with \(G^{-1}=I_7-\boldsymbol{1}\boldsymbol{1}^{\mathsf T}/9\).

$$
\dot q=v,\qquad \dot v=-3Hv-G^{-1}\nabla_q U,\qquad
\dot H=-\tfrac12 v^{\mathsf T}Gv,\qquad \frac{d\log a}{dt}=H,
\qquad 3H^2=E\equiv \tfrac12 v^{\mathsf T}Gv+U.
$$

For \(a_0>0\) and \(E_0>0\), use \(H_0=+\sqrt{E_0/3}\). At a positive stationary reference point \(q_*\) with \(v=0\), the unique local solution keeps \(q=q_*\), \(v=0\) and \(H=H_*\), where \(H_*^2=U_*/3\). It gives \(a(t)=a_0\exp[H_*(t-t_0)]\). The archived reference energy gives \(H_*/M_4\simeq4.83694\times10^{-18}\). With \(\tau=H_*(t-t_0)\), \(h=H/H_*\), \(p=dq/d\tau\), and \(u=U/H_*^2\), the predicted fixed values are \(u_*=3\), \(h=1\), \(p=0\), and \(\log(a/a_0)=\tau\). A rounded stationary-point seed may have a nonzero force. Its initial acceleration is exactly \(-G^{-1}\nabla U(q_0)\) when started at rest, so report that force alongside any fixed-point drift. [Archived reference scale](../PAN-DS-001/replay/results/02-physical_scales.txt) · [Kinetic convention](../PAN-DS-001/arxiv/main.tex#L2313)

## Linear perturbations and energy

Let \(L=\nabla_q^2 U|_*\). Perturbing the constraint on the expanding branch gives \(6H_*\delta H=0\). With the same initial scale normalization, changes in \(H\) and \(\log a\) are second order in the scalar perturbation amplitude at fixed time. The linear scalar modes solve

$$
L e_j=m_j^2 G e_j,\qquad e_i^{\mathsf T}G e_j=\delta_{ij},\qquad
y_j''+3y_j'+(m_j/H_*)^2 y_j=0,\qquad y_j=e_j^{\mathsf T}G(q-q_*),
$$

where primes denote \(d/d\tau\). For \(m_j/H_*>3/2\), the roots are \(-3/2\pm i\sqrt{(m_j/H_*)^2-9/4}\). The manuscript gives approximate mass ratios \((9.55,49,78,89,133,149,7.67\times10^3)\) for this restriction, predicting that all seven modes oscillate with the same \(e^{-3\tau/2}\) amplitude envelope. This is a comparison against approximate source values. Frequencies used for a direct linear trajectory check should come from the fixed-original-shear Hessian at the actual benchmark stationary point. For a fixed finite interval and a smooth potential, halving a pure-mode seed amplitude should halve the leading modal signal and reduce the leading absolute nonlinear correction and expansion response by roughly a factor of four once root and integration errors are smaller. A mode with \(m/H_*=3/2\) would have a repeated root. A mode with \(0<m/H_*<3/2\) would decay without oscillations, and a negative \(m^2\) would give a growing mode. [Seven-length mass estimates](../PAN-DS-001/arxiv/main.tex#L2313)

The scalar equation implies \(\dot E=-3H v^{\mathsf T}Gv\). Raychaudhuri then gives \(d(3H^2-E)/dt=0\) identically in the continuous evolution. In dimensionless units an evolved \(h\) should preserve the initialized value of \(3h^2-\tfrac12p^{\mathsf T}Gp-u\), and \(h\) and total scalar energy should be nonincreasing while \(h>0\). The potential and kinetic terms can exchange energy. A small-step finite-difference slope can be noisy on a nearly stationary trajectory, so a quantitative balance test is the integrated defect

$$
\left[\tfrac12p^{\mathsf T}Gp+u\right]_0^\tau
+3\int_0^\tau h(s)p(s)^{\mathsf T}Gp(s)\,ds.
$$

It should tend to zero under refinement of the trajectory and the quadrature. If \(h\) is computed algebraically from the root at each evaluation, the Friedmann residual is zero by construction. The integrated energy and Hubble-rate balances still test trajectory accuracy.

## Tests for omitted fields and shear coordinates

For any proposed full two-derivative scalar metric \(\mathcal G=K/M_4^2\) and full potential \(\mathcal U\), use adapted coordinates \((q^i,\chi^a)\) with the proposed slice \(\chi=\chi_*\), \(\dot\chi=0\). Each omitted equation requires

$$
\Gamma^a{}_{ij}(\mathcal G)v^iv^j+\mathcal G^{aB}\partial_B\mathcal U=0
$$

along the trajectory. To preserve the entire slice for arbitrary admissible tangent velocities, both expressions must vanish separately throughout the slice, with \(\Gamma^a{}_{ij}=0\) for all tangent index pairs. These conditions express vanishing normal acceleration from the field metric and tangency of the full potential gradient. Mixed inverse kinetic entries matter. At rest in a full stationary vacuum both terms vanish at the initial point. Along a perturbed trajectory a mixed Hessian can source an omitted field at first order, and the connection term can source one at second order in tangent velocity. Flat angles need their own kinetic and charge conditions. A compactification embedding also requires the residual gauge and gravitational constraints and the moving profiles and compensators. The archived leading block supplies the tangent equations for this benchmark. [Omitted-mode feasibility](../PAN-DS-DYNAMICS-001/FEASIBILITY.md#minimal-homogeneous-equations)

**Falsifiable cross-field example.** Take a \(G\)-unit length direction \(e\) and its canonical coordinate \(x=e^{\mathsf T}G(q-q_*)\). Add a canonical omitted scalar \(\chi\) with a constant block-diagonal metric. In units \(H_*=1\), choose \(u=3+(x^2+\chi^2+x\chi)/2\) in these two coordinates, with independent positive quadratic terms along the remaining length directions. The origin is a positive stationary minimum, with two-field Hessian eigenvalues \(1/2\) and \(3/2\). The restricted evolving model at \(\chi=0\) has \(u|_{\chi=0}=3+x^2/2\). For \(x_0=\epsilon\ne0\), zero velocities and \(\chi_0=0\), constrained expanding full data give \(\chi''(0)=-\epsilon/2\) and \(\chi(\tau)=-\epsilon\tau^2/4+O(\tau^3)\). This directly tests whether fixed-point stationarity and a well-behaved restricted energy suffice to freeze an omitted field in the full rolling problem.

**Falsifiable shear-coordinate example.** The manuscript defines \(d_x=3(U_{\rm length}/X)(\alpha-1/6)\), \(d_y=-3(V_{\rm length}/Y)(\beta-1/6)\), and \(d_w=(F/W)(\gamma+5/6)\). Along fixed original shears, increasing \(q_X\) by \(s\) with the other lengths held fixed changes a nonzero \(d_x^0\) to \(d_x^0e^{-s}\). For a toy potential term \(C(d_x-d_x^0)^2/2\) with \(C>0\), the curvature in \(s\) at the base point is \(C(d_x^0)^2\) along fixed \(\alpha\), and zero along fixed \(d_x\). Both base-point gradients vanish. A finite-difference test can distinguish the two paths even exactly at stationarity. In the full reference evaluator the fixed-original-shear derivative with respect to \(q_X\) is \(\partial_{q_X}|_{d}-d_x\partial_{d_x}\). A zero shear displacement removes the corresponding path dependence for that coordinate. [Original and rescaled shears](../PAN-DS-001/arxiv/main.tex#L1961)
