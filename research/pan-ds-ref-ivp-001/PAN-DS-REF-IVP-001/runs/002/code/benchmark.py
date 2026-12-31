"""Execute the preregistered scalar-only reference benchmarks with receipts."""
import hashlib
import json
from pathlib import Path
import platform
import subprocess
import sys

import numpy as np
import scipy
from scipy.integrate import solve_ivp

from reference import DS, EXP_CUT, FIELDS, G, G_INV, HESS_STEP, HERE, SECTION, SPLIT, Reference


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n", encoding="utf-8")


def preregistered():
    manifest = HERE / "PRE-RUN-SHA256SUMS"
    entries = dict(line.split("  ", 1)[::-1] for line in manifest.read_text().splitlines())
    for file, expected in entries.items():
        assert digest(HERE / file) == expected
    return digest(manifest)


def compare(left, right, frequency):
    scale = np.r_[np.ones(7), np.full(7, 1/frequency)]
    error = (left[:, :14] - right[:, :14]) * scale
    return dict(field=float(np.max(np.abs(error[:, :7]))),
                velocity_over_omega_max=float(np.max(np.abs(error[:, 7:]))),
                h=float(np.max(np.abs(left[:,14] - right[:,14]))),
                log_a=float(np.max(np.abs(left[:,15] - right[:,15]))))


def linear(ref, y0, v0, times):
    modes = ref.modes
    frequency = np.sqrt(ref.mass2 - 2.25)
    c = modes.T @ G @ y0
    d = (modes.T @ G @ v0 + 1.5*c) / frequency
    phase = times[:,None] * frequency
    envelope = np.exp(-1.5 * times)[:,None]
    shape = c*np.cos(phase) + d*np.sin(phase)
    return np.column_stack(((envelope*shape) @ modes.T,
                            (envelope*(frequency*(-c*np.sin(phase)+d*np.cos(phase))-1.5*shape)) @ modes.T))


def gradient_audit(ref, q, direction=None):
    full, jac = ref.embedding(q)
    gradient = ref.potential(q)[1]
    frozen_gradient = ref.evaluate(full, ref.cas)[1][:7] / ref.scale
    # Check a genuinely transverse coordinate displacement and a mixed direction.
    checks = []
    directions = np.eye(7)
    if direction is not None:
        directions = np.vstack((directions, direction))
    for vector in directions:
        def shifted(s):
            return ref.potential(q + s * vector)[0]

        analytic = float(gradient @ vector)
        for step in (2e-6, 5e-7):
            measured = float((-shifted(2*step)+8*shifted(step)-8*shifted(-step)+shifted(-2*step))/(12*step))
            checks.append(dict(direction=vector.tolist(), step=step, chain_rule=analytic,
                               fourth_order_difference=measured, error=abs(measured-analytic)))
    qx = ref.center + 1e-4*np.eye(7)[0]
    held, _ = ref.embedding(qx)
    frozen = np.r_[qx, ref.embedding(ref.center)[0][7:]]
    return dict(full_coordinates=full.tolist(), jacobian=jac.tolist(), checks=checks,
                max_analytic_chain_correction=float(np.max(np.abs(gradient - frozen_gradient))),
                angle_invariance=float(np.max(np.abs(ref.original_angles(held)-ref.original_angles(full)))),
                frozen_scaled_shear_angle_drift=float(np.max(np.abs(
                    ref.original_angles(frozen)-ref.original_angles(held)))),
                fixed_alpha_dx_ratio=float(held[7]/ref.embedding(ref.center)[0][7]))


def omitted_audit(ref, q):
    x, _ = ref.embedding(q)
    analytic = -ref.omitted_gradient(q)
    estimates = []
    for h in (2e-5, 1e-5):
        derivatives = []
        for direction in np.eye(11)[7:]:
            f = lambda offset: ref.evaluate(x + offset*direction, ref.cas)[0]
            derivatives.append((-f(2*h)+8*f(h)-8*f(-h)+f(-2*h))/(12*h))
        estimates.append(-ref.original_omitted_covector(q, np.array(derivatives[:3]),
                                                       derivatives[3]) / ref.scale)
    uncertainty = np.max(np.abs(np.vstack(estimates) - analytic), axis=0)
    return dict(analytic_force=analytic.tolist(), finite_difference_forces=np.array(estimates).tolist(),
                estimated_uncertainty=uncertainty.tolist(),
                resolved_nonzero=(np.abs(analytic)>5*uncertainty).tolist())


def counterexample():
    epsilon = 1e-3
    # GOBIRU's two-dimensional toy, separate from the pinned potential.
    def rhs(_, state):
        x, chi, vx, vc = state
        u = 3 + (x*x + chi*chi + x*chi)/2
        h = np.sqrt((u + (vx*vx+vc*vc)/2)/3)
        return [vx, vc, -3*h*vx-x-chi/2, -3*h*vc-chi-x/2]

    initial = [epsilon, 0., 0., 0.]
    times = np.array([1e-2, 5e-3, 2.5e-3])
    sol = solve_ivp(rhs, (0., times[0]), initial, t_eval=times[::-1], method="DOP853",
                    rtol=1e-11, atol=1e-15, max_step=1e-3)
    assert sol.success
    return dict(epsilon=epsilon, chi_acceleration_at_zero=rhs(0., initial)[3],
                predicted_chi_over_tau_squared=-epsilon/4, tau=times.tolist(),
                measured_chi_over_tau_squared=(sol.y[1,::-1]/times**2).tolist())


def main():
    prereg = preregistered()
    output = Path(sys.argv[1]).resolve()
    output.mkdir()
    input_file = HERE / (sys.argv[2] if len(sys.argv) > 2 else "INPUTS.json")
    inputs = json.loads(input_file.read_text())
    pin = subprocess.check_output(["git", "-C", str(DS/"upstream"), "rev-parse", "HEAD"], text=True).strip()
    assert pin == inputs["upstream_pin"]
    for name in ("check_minimum.py", "check_spectrum.py"):
        expected = subprocess.check_output(["git", "-C", str(DS/"upstream"), "show", f"HEAD:section5/{name}"])
        assert (SECTION/name).read_bytes() == expected
    code_paths = [HERE/"reference.py", HERE/"benchmark.py", input_file,
                  SECTION/"check_spectrum.py", SECTION/"check_minimum.py",
                  DS/"tail-replay/results/24-check_spectrum.txt"]
    code_sha = {p.relative_to(HERE.parent).as_posix(): digest(p) for p in code_paths}
    dump(output/"run-inputs.json", dict(upstream_pin=pin,
         preregistration_manifest_sha256=prereg, code_revision_sha256=code_sha,
         platform=platform.platform(), python=sys.version, numpy=np.__version__, scipy=scipy.__version__,
         winding_split=SPLIT, winding_exponent_cut=EXP_CUT, hessian_stencil=HESS_STEP, inputs=inputs))
    ref = Reference()
    np.testing.assert_allclose(G @ G_INV, np.eye(7), atol=1e-13)
    np.testing.assert_allclose(np.linalg.eigvalsh(G), [1]*6+[4.5], atol=1e-13)
    assert np.all(ref.mass2 > 2.25)
    # Remove the eigensolver's arbitrary signs for seeded modal tests.
    signs = np.sign(ref.modes[np.argmax(np.abs(ref.modes), axis=0), np.arange(7)])
    ref.modes *= signs
    mass = np.sqrt(ref.mass2)
    result = dict(fields=FIELDS, metric=G.tolist(), metric_eigenvalues=np.linalg.eigvalsh(G).tolist(),
                  restricted_coordinates=ref.center.tolist(), archived_seed=ref.seed.tolist(),
                  length_unit="eleven-dimensional Planck length",
                  stationary_lengths=(ref.constants.L_REF*np.exp(ref.center)).tolist(),
                  original_angles=ref.original_angles(ref.embedding(ref.center)[0]).tolist(),
                  potential_scale=ref.scale, stationary_force_inf=float(np.max(np.abs(
                      G_INV @ ref.potential(ref.center)[1]))), root_success=ref.fit_success,
                  stationary_force_dual_norm=float(np.sqrt(
                      ref.potential(ref.center)[1] @ G_INV @ ref.potential(ref.center)[1])),
                  root_message=ref.fit_message, curvature=ref.curvature.tolist(),
                  m_over_Hstar=mass.tolist(), eigenvectors=ref.modes.tolist(),
                  underdamped_frequency=np.sqrt(ref.mass2-2.25).tolist(),
                  second_stencil=HESS_STEP/2, second_stencil_m_over_Hstar=np.sqrt(
                      scipy.linalg.eigvalsh(ref.hessian(ref.center,HESS_STEP/2), G)).tolist(),
                  **ref.scaled_physical_values())
    rng = np.random.default_rng(inputs["seed"])
    direction = rng.normal(size=7)
    direction /= np.linalg.norm(direction)
    result["fixed_point_gradient_audit"] = gradient_audit(ref, ref.center)
    result["off_stationary_coordinate_audit"] = gradient_audit(ref, ref.center+8e-5*direction, direction)
    result["fixed_point_omitted_audit"] = omitted_audit(ref, ref.center)
    result["counterexample"] = counterexample()
    dump(output/"static-and-gradient.json", result)
    print("stationary and gradient receipts complete;", "m/H* =", mass, flush=True)

    short = np.linspace(0., inputs["mixed_tau"], inputs["samples"])
    long = np.linspace(0., inputs["slow_tau"], inputs["samples"])
    a = inputs["amplitude"]
    zero = np.zeros(7)
    # Populate fast modes without making their quadratic energy dominate.
    mixed_delta = ref.modes @ (a*mass[0]/mass*direction)
    mixed_velocity = ref.modes @ (a*mass[0]*np.roll(direction, 1))
    slow_settings = inputs.get("slow_settings", "tight")
    cases = [
        ("stationary", zero, zero, long, slow_settings, False),
        ("slow_amplitude", a*ref.modes[:,0], zero, long, slow_settings, False),
        ("slow_half", a/2*ref.modes[:,0], zero, long, slow_settings, False),
        ("slow_velocity", zero, a*mass[0]*ref.modes[:,0], long, slow_settings, False),
        ("mixed_coarse", mixed_delta, mixed_velocity, short, "coarse", False),
        ("mixed_medium", mixed_delta, mixed_velocity, short, "medium", False),
        ("mixed_tight", mixed_delta, mixed_velocity, short, "tight", False),
        ("mixed_algebraic", mixed_delta, mixed_velocity, short, "independent", True),
    ]
    series, summary = {}, {}
    for name, displacement, velocity, times, choice, algebraic in cases:
        try:
            rows, info = ref.integrate(displacement, velocity, times, inputs["settings"][choice], algebraic)
        except (ValueError, RuntimeError, FloatingPointError) as failure:
            dump(output/f"{name}-failure.json", dict(error=str(failure), settings=inputs["settings"][choice],
                 initial_displacement=displacement.tolist(), initial_velocity=velocity.tolist()))
            raise
        series[name] = rows
        predicted = linear(ref, displacement, velocity, times)
        linear_error = rows[:,:14] - predicted
        summary[name] = dict(
            **{k:v for k,v in info.items() if k not in ("energies", "omitted_forces")},
            settings=choice, algebraic_h=algebraic,
            initial_displacement=displacement.tolist(), initial_velocity=velocity.tolist(),
            max_abs_linear_field_error=float(np.max(np.abs(linear_error[:,:7]))),
            max_abs_log_a_minus_tau=float(np.max(np.abs(rows[:,15]-times))),
            max_abs_h_minus_one=float(np.max(np.abs(rows[:,14]-1))),
            max_abs_omitted_force=np.max(np.abs(info["omitted_forces"]),axis=0).tolist(),
            omitted_audit_at_midpoint=omitted_audit(ref, ref.center + rows[len(rows)//2,:7]),
            restricted_gradient_audit=gradient_audit(
                ref, ref.center + rows[len(rows)//2,:7]) if name != "stationary" else None,
        )
        dump(output/f"{name}.json", dict(tau=times.tolist(), series=rows.tolist(),
             scalar_energy=info["energies"], omitted_force=info["omitted_forces"], summary=summary[name]))
        print(name, "completed;", info["rhs_evaluations"], "RHS calls", flush=True)
    comparisons = {a+"__"+b: compare(series[a], series[b], mass[-1]) for a,b in (
        ("mixed_coarse","mixed_medium"), ("mixed_medium","mixed_tight"),
        ("mixed_tight","mixed_algebraic"), ("slow_amplitude","slow_half"),
        ("slow_amplitude","slow_velocity"))}
    dump(output/"summary.json", dict(
        state_columns=[f"delta_{field}" for field in FIELDS] + [f"d_{field}_d_tau" for field in FIELDS]
                      + ["h","log_a_over_a0","integrated_dissipation"],
        cases=summary, comparisons=comparisons))


if __name__ == "__main__":
    main()
