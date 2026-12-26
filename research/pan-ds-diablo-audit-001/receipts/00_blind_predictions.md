# Diablo blind predictions: PAN-DS-REF-REPLAY-001 / KINETIC-BRIDGE-001

## Exposure at time of writing
Read: task brief; bodies of #351, #352, #353 (comment count 0 on each); Diablo's stored project notes (no PAN-DS entry).
Not read: any Gobiru or Codex output, any PAN-DS branch, PR, script or trajectory; upstream gbdl/ds-frontier.
Already exposed through the issue text: exponents -15/-18, K = I7 + 1/2 11^T, "five raw energy FAIL", coarse mixed-step FAIL.
So the rescaling check is a re-derivation, not a blind discovery.

## P1 Rescaling identity
In 11D -> 4D Einstein frame, L -> e^eps L, a density scaling L^-p gives V4 ~ e^-(7+p)eps.
-18 <=> p=11 (Casimir); -15 <=> p=8 (four-form type); curvature would be -9, seven-form -21.
Force = A e^-15eps + B e^-18eps, with A+B=0 at eps=0 => A(e^-15eps - e^-18eps) = 3 A eps + O(eps^2).
It survives unless: A=0 componentwise; a shear-dependent term is not homogeneous; or the probe is not a uniform rescaling.
Prediction: the identity holds for what it claims; it says nothing about moving non-uniform trajectories.

## P2 Kinetic metric
G = N^T diag(e^{2q}) N, W = dN N^-1:
(1/4)tr(G^-1 dG)^2 + (1/2)(dsum q)^2 = sum dq^2 + 1/2 (sum dq)^2 + 1/2 sum_{i<j} e^{2(q_i-q_j)} W_ij^2.
Prediction: in ORIGINAL shear coordinates K_qs = 0 identically and K_qq is s-independent, so Gamma^a_ij = 0.
Then normal acceleration = -K^{ab} d_b V, K positive: a nonzero force covector DOES imply nonzero normal
acceleration, provided the source has this GL(7)-invariant kinetic form (to be checked, including warping and form-field axions).
In q-dependent rescaled shears (sigma != 0) mixed terms appear; holding sigma fixed is a different submanifold.

## P3 Counterexample (form)
A restricted system can relax stably to a vacuum while d_s V(q(t),0) != 0 along the way. Endpoint stability in q
also does not fix the sign of d_s^2 V.

## P4 Replay
The five raw energy failures are probably loss-of-significance in E(t1)-E(t0) with |V| >> dE, in low-amplitude cases;
a compensated integral is a different observable and cannot overturn the raw FAIL.
Two implementations by one author/model sharing formulas are not mathematically independent.
