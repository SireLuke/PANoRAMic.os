"""Apply VAL's frozen gates to the saved trajectories, outside the solver."""
import json
from pathlib import Path
import sys

import numpy as np


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def check_gradients(audit):
    checks = audit["checks"]
    return max(x["error"] / (1e-4 + 1e-5 * max(abs(x["chain_rule"]),
                                               abs(x["fourth_order_difference"]))) for x in checks)


def compare(a, b):
    left, right = (np.array(row["series"]) for row in (a,b))
    assert a["tau"] == b["tau"]
    props = [(key, left[:,n], right[:,n], floor) for key,n,floor in (
        ("q", slice(7), 1e-9), ("p", slice(7,14), 1e-8), ("h", 14, 1e-9), ("N", 15, 1e-9))]
    props.append(("energy", np.array(a["scalar_energy"]), np.array(b["scalar_energy"]), 1e-8))
    answer = {}
    for key, x, y, floor in props:
        # Reduce over time, retaining the componentwise signal/error for q and p.
        signal = np.maximum(np.max(np.abs(x),axis=0), np.max(np.abs(y),axis=0))
        error = np.max(np.abs(x-y),axis=0)
        answer[key] = dict(max_error=float(np.max(error)), max_ratio=float(np.max(
            error/(floor+1e-6*signal))), floor_saturated=bool(np.all(error<=floor)),
            per_component_error=error.tolist(), per_component_signal=signal.tolist())
    return answer


def main(run):
    static = read(run/"static-and-gradient.json")
    metadata = read(run/"run-inputs.json")
    summary = read(run/"summary.json")
    names = list(summary["cases"])
    cases = {name: read(run/f"{name}.json") for name in names}
    reports = summary["cases"]
    gates = {}

    def record(id, passed, evidence):
        gates[id] = dict(status="PASS" if passed else "FAIL", evidence=evidence)

    stationary = reports["stationary"]
    m = np.array(static["m_over_Hstar"])
    second = np.array(static["second_stencil_m_over_Hstar"])
    prior = np.array([9.5545,48.9371,78.4804,88.5890,132.7579,149.3084,7669.3152])
    expected_values = [7.0188050e-35,4.8369429e-18]
    rel_scale = float(np.max(np.abs(np.array([static["Vstar_over_M4_fourth"],
                static["Hstar_over_M4"]])/expected_values - 1)))
    force = static["stationary_force_dual_norm"]
    record("reference_point", rel_scale<=1e-4 and force<=1e-7 and static["root_success"],
           dict(max_reference_scale_relative_error=rel_scale, dual_force_norm=force,
                root_success=static["root_success"]))
    gradient = {
        "fixed_point": check_gradients(static["fixed_point_gradient_audit"]),
        "off_stationary": check_gradients(static["off_stationary_coordinate_audit"]),
        **{name:check_gradients(r["restricted_gradient_audit"]) for name,r in reports.items()
           if r["restricted_gradient_audit"] is not None},
    }
    m_repeat = float(np.max(np.abs(second/m-1)))
    m_prior = float(np.max(np.abs(m/prior-1)))
    record("derivatives_and_projected_masses",
           max(gradient.values())<=1 and m_repeat<=1e-3 and m_prior<=1e-3 and bool(np.all(m>0)),
           dict(gradient_error_relative_to_gate=gradient, second_stencil_relative_error=m_repeat,
                comparison_to_prior_relative_error=m_prior))
    fixed_measured = [stationary[k] for k in ("maximum_field_displacement","maximum_velocity",
                                             "max_abs_h_minus_one","max_abs_log_a_minus_tau")]
    fixed_limits = [1e-8,1e-7,1e-8,1e-8]
    record("fixed_point", all(x<=y for x,y in zip(fixed_measured,fixed_limits)),
           dict(values=fixed_measured, limits=fixed_limits, keys=["q","p","h","N"]))
    constraint = {name:r["max_normalized_constraint"] for name,r in reports.items() if not r["algebraic_h"]}
    record("friedmann_constraint", max(constraint.values())<=1e-7, constraint)
    domain = all(
        len(c["tau"]) == metadata["inputs"]["samples"] and
        c["tau"][-1] == metadata["inputs"]["mixed_tau" if name.startswith("mixed") else "slow_tau"]
        and np.isfinite(c["series"]).all()
        and min(c["scalar_energy"]) > 0 and c["summary"]["minimum_h"] > 0
        and c["summary"]["maximum_field_displacement"] < metadata["inputs"]["settings"][
            c["summary"]["settings"]]["max_displacement"]
        for name,c in cases.items())
    record("domain_and_kinetic", domain and bool(np.allclose(static["metric_eigenvalues"], [1]*6+[4.5])),
           dict(all_cases_in_declared_domain=domain, metric_eigenvalues=static["metric_eigenvalues"]))
    energy = {}
    for name, r in reports.items():
        e = np.array(cases[name]["scalar_energy"])
        h = np.array(cases[name]["series"])[:,14]
        e_scale = max(1., float(np.max(np.abs(e))))
        h_scale = max(1., float(np.max(np.abs(h))))
        scaled = dict(energy=r["max_recomputed_energy_defect"]/e_scale,
                      raychaudhuri=r["max_recomputed_raychaudhuri_defect"]/h_scale,
                      uphill_energy=r["max_energy_increase_from_running_min"]/e_scale,
                      uphill_h=r["max_h_increase_from_running_min"]/h_scale)
        loss = r["measured_energy_decrease"]
        ratio = r["max_recomputed_energy_defect"]/loss if loss>1e-12 else None
        energy[name] = dict(max_defect=max(scaled.values()), components=scaled, loss=loss,
                            defect_over_resolved_loss=ratio)
    record("energy_and_raychaudhuri", all(r["max_defect"]<=1e-6 and
           (r["defect_over_resolved_loss"] is None or r["defect_over_resolved_loss"]<=.01)
           for r in energy.values()), energy)
    independent = cases["mixed_algebraic"]
    cmp = {name:compare(cases[name], independent) for name in ("mixed_coarse","mixed_medium","mixed_tight")}
    nominal, refined = (cmp[name] for name in ("mixed_medium","mixed_tight"))
    refinement_ok = all(refined[k]["max_error"]<=nominal[k]["max_error"]
                        or refined[k]["floor_saturated"] and nominal[k]["floor_saturated"] for k in nominal)
    record("refinement_and_independent_trajectory",
           refinement_ok and all(item["max_ratio"]<=1 for group in (nominal,refined) for item in group.values()),
           dict(nominal="mixed_medium", refined="mixed_tight", coarse_scope="stress control",
                per_component=cmp, refined_improved_or_at_floor=refinement_ok))
    dt = max(np.diff(cases["mixed_tight"]["tau"]))
    resolution = 2*np.pi / (dt*np.sqrt(m[-1]**2-2.25))
    midpoint = {n:[r["midpoint_max_displacement_increment"], r["midpoint_max_velocity_increment"]]
                for n,r in reports.items() if n.startswith("slow")}
    slow_resolution = 2*np.pi/(max(np.diff(cases["slow_amplitude"]["tau"])) *
                               np.sqrt(m[0]**2-2.25))
    record("time_resolution", resolution>=16 and slow_resolution>=16,
           dict(mixed_fastest_samples_per_period=float(resolution),
                pure_mode_samples_per_period=float(slow_resolution), slow_midpoint_extrema=midpoint,
                slow_scope="Certified resolution for deliberately seeded slow mode; fast tests are separately bounded."))
    amp, half, vel = [reports["slow_"+suffix] for suffix in ("amplitude","half","velocity")]
    counter = static["counterexample"]
    err = np.abs(np.array(counter["measured_chi_over_tau_squared"])-counter["predicted_chi_over_tau_squared"])
    signal = metadata["inputs"]["amplitude"]
    ratios = dict(absolute_linear_error_halving=amp["max_abs_linear_field_error"]/half["max_abs_linear_field_error"],
                  expansion_response_halving=amp["max_abs_log_a_minus_tau"]/half["max_abs_log_a_minus_tau"])
    record("linear_and_initial_data", max(r["max_abs_linear_field_error"] for r in (amp,half,vel)) < .01*signal
           and all(2.5<=ratio<=5.5 for ratio in ratios.values()) and bool(np.all(np.diff(err)<0)),
           dict(prediction_horizons="same pure-mode interval for amplitude, half-amplitude and velocity seeds",
                nonlinear_scaling_ratios=ratios, cross_field_counterexample_error=err.tolist()))
    gates["omitted_fields"] = dict(status="PARTIAL", evidence=dict(
        force="Original-shear force covectors, wall amplitude and their finite-difference audits saved.",
        zero="The leading-flat angles are absent from this potential; b=0 is even.",
        acceleration="BLOCKED: the mixed and omitted kinetic blocks and connection remain unavailable."))
    target = run/"gate-results.json"
    target.write_text(json.dumps(gates,indent=2,allow_nan=False)+"\n", encoding="utf-8")
    print([(key, row["status"]) for key,row in gates.items()])


if __name__ == "__main__":
    main(Path(sys.argv[1]))
