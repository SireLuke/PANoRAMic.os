# Diablo's own eight cases (the originals are not published; fixed before any run)
q = log(L/L*), qdot in units of sqrt(D_ref), original shears fixed at vacuum values, beta=0, amp = max|dq| = 1e-3.
C1 stationary; C2 +slow; C3 -slow; C4 mixed (two softest + stiffest, equal max-norm, renormalised);
C5 velocity only (slow mode, max|qdot| = amp*H0); C6 uniform +1e-3; C7 uniform -1e-3; C8 random, numpy seed 20261226.
Duration 2/H0. Solvers: DOP853 rtol 1e-11 and 1e-13; fixed RK4 as a second method.
Predictions: C1 stays; all others keep H>0, E non-increasing; restricted runs leave nonzero original-shear force
(C6, C7: only w-shear; x,y vanish because they carry no winding term); full 10-field runs depart from alpha=const.
