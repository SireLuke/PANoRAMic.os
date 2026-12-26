"""Refine the slow cases and cross-check with independently formulated BDF."""
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp

from judge import compare
from reference import G, G_INV, Reference, kinetic

RADAU = dict(method="Radau", use_reference_jacobian=True, rtol=2e-9, atol=5e-11,
             max_step=.002, max_displacement=.001)
BDF = dict(method="BDF", rtol=2e-9, atol=5e-11, max_step=.002)


def independent(ref, q0, p0, tau):
    def data(y):
        q, p = ref.center+y[:7], y[7:14]
        u, grad = ref.potential(q)
        h = np.sqrt((kinetic(p)+u)/3)
        return p,h,grad

    def rhs(_, y):
        p,h,grad = data(y)
        return np.r_[p, -3*h*p-G_INV@grad, h]

    def approximate_jacobian(_, y):
        p,h,grad = data(y)
        dh_q = grad/(6*h)
        dh_p = G@p/(6*h)
        jac = np.zeros((15,15))
        jac[:7,7:14] = np.eye(7)
        jac[7:14,:7] = -G_INV@ref.curvature - 3*np.outer(p,dh_q)
        jac[7:14,7:14] = -3*h*np.eye(7) - 3*np.outer(p,dh_p)
        jac[14,:7],jac[14,7:14] = dh_q,dh_p
        return jac

    ans = solve_ivp(rhs, (0,tau[-1]), np.r_[q0,p0,0.], dense_output=True,
                    jac=approximate_jacobian, **BDF)
    if not ans.success:
        raise RuntimeError(f"BDF stopped at tau={ans.t[-1]}: {ans.message}")
    values = ans.sol(tau).T
    speeds = np.array([kinetic(state[7:14]) for state in values])
    e = np.array([ref.potential(ref.center+state[:7])[0] for state in values])+speeds
    h = np.sqrt(e/3)
    states = np.column_stack((values[:,:14],h,values[:,14],
                              cumulative_simpson(6*h*speeds,x=tau,initial=0)))
    h_balance = h-h[0]+cumulative_simpson(speeds,x=tau,initial=0)
    return dict(tau=tau.tolist(), series=states.tolist(), scalar_energy=e.tolist(),
                accepted_tau=ans.t.tolist(), rhs_evaluations=ans.nfev,
                raychaudhuri_defect=float(np.max(np.abs(h_balance))))


def main():
    run = Path(sys.argv[1])
    if len(sys.argv) > 2:
        cases = ("slow_velocity",)
        radau_settings = dict(RADAU, atol=1.5e-10)
        output = run/"slow-refinement-velocity.json"
    else:
        cases = ("slow_amplitude", "slow_half", "slow_velocity")
        radau_settings = RADAU
        output = run/"slow-refinement.json"
    relative = ("reference.py","slow_refinement.py","judge.py")
    out = dict(configurations=dict(Radau=radau_settings,BDF=BDF),
               code_sha256={p:hashlib.sha256(Path(p).read_bytes()).hexdigest() for p in relative},
               cases={})
    ref = Reference()
    for name in cases:
        nominal = json.loads((run/f"{name}.json").read_text())
        tau = np.array(nominal["tau"])
        q0 = np.array(nominal["summary"]["initial_displacement"])
        p0 = np.array(nominal["summary"]["initial_velocity"])
        refined, stats = ref.integrate(q0,p0,tau,radau_settings)
        radau = dict(tau=tau.tolist(), series=refined.tolist(), scalar_energy=stats["energies"],
                     accepted_tau=stats["accepted_tau"], rhs_evaluations=stats["rhs_evaluations"])
        bdf = independent(ref,q0,p0,tau)
        comparisons = dict(nominal_vs_bdf=compare(nominal,bdf), refined_vs_bdf=compare(radau,bdf))
        first,last = comparisons.values()
        passes = all(item["max_ratio"]<=1 for group in comparisons.values() for item in group.values())
        converges = all(last[k]["max_error"]<=first[k]["max_error"]
                        or last[k]["floor_saturated"] and first[k]["floor_saturated"] for k in first)
        out["cases"][name] = dict(status="PASS" if passes and converges else "FAIL",
                                  comparisons=comparisons, radau=radau, bdf=bdf)
        print(name, out["cases"][name]["status"], flush=True)
        output.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
