"""Cross-check small energy losses without subtracting two vacuum-sized values."""
import json
from pathlib import Path
import sys

import numpy as np
from scipy.integrate import cumulative_simpson

from reference import G, Reference


def main():
    run = Path(sys.argv[1])
    ref = Reference()
    stationary = json.loads((run/"static-and-gradient.json").read_text())
    np.testing.assert_allclose(ref.center, stationary["restricted_coordinates"], atol=1e-13, rtol=0)
    result = {}
    for name in sys.argv[2:]:
        recorded = json.loads((run/f"{name}.json").read_text())
        tau = np.array(recorded["tau"])
        series = np.array(recorded["series"])
        displacements, p = series[:,:7], series[:,7:14]
        kinetic = np.einsum("ni,ij,nj->n", p, G, p) / 2
        dissipation = cumulative_simpson(6*series[:,14]*kinetic,x=tau,initial=0)
        excess_energies = []
        for order in (2,4):
            x, weights = np.polynomial.legendre.leggauss(order)
            excess = []
            for delta in displacements:
                gradients = np.array([ref.potential(ref.center+(node+1)*delta/2)[1] for node in x])
                excess.append(float(weights @ gradients @ delta / 2))
            excess_energies.append(kinetic + np.array(excess))
        two, four = excess_energies
        loss = float(four[0]-four[-1])
        defect = float(np.max(np.abs(four-four[0]+dissipation)))
        raw = np.array(recorded["scalar_energy"])
        result[name] = dict(
            method="Independent straight-path quadrature of the pinned gradient from the reference fit; sampled trajectories unchanged",
            excess_energy=four.tolist(),
            raw_minus_reconstructed_max=float(np.max(np.abs(raw-3-four))),
            max_two_vs_four_node_excess_change=float(np.max(np.abs(two-four))),
            loss=loss, max_energy_defect=defect, defect_over_loss=defect/loss,
            max_running_min_increase=float(np.max(four-np.minimum.accumulate(four))))
        print(name, "loss", loss, "relative defect", defect/loss, flush=True)
    target = run/"compensated-energy.json"
    target.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n",encoding="utf-8")


if __name__ == "__main__":
    main()
