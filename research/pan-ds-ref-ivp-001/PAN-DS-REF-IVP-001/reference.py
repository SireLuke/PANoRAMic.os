"""Read the pinned static evaluator and integrate the restricted reference IVP."""
import ast
from pathlib import Path
import re
import sys

import numpy as np
from scipy.integrate import cumulative_simpson, solve_ivp
from scipy.linalg import eigh
from scipy.optimize import root

HERE = Path(__file__).resolve().parent
DS = HERE.parent / "PAN-DS-001"
SECTION = DS / "canonical/section5"
FIELDS = ["log_X", "log_Y", "log_U", "log_V", "log_F", "log_W", "log_Z"]
G = np.eye(7) + np.ones((7, 7)) / 2
G_INV = np.eye(7) - np.ones((7, 7)) / 9
POWERS = np.eye(7)[[2, 3, 4]] - np.eye(7)[[0, 1, 5]]
SPLIT, EXP_CUT = 1.7, 65.0
HESS_STEP = 2e-5


def load_pinned_functions():
    # The upstream CLI parses argv and executes its replay on import. Load only
    # its named function definitions and their documented dependencies instead.
    file = SECTION / "check_spectrum.py"
    source = ast.parse(file.read_text(encoding="utf-8"), filename=str(file))
    names = {"A", "truncated", "winding", "energy", "hessian"}
    assignments = {"pi", "D", "nu"}
    nodes = [node for node in source.body
             if (isinstance(node, ast.FunctionDef) and node.name in names)
             or (isinstance(node, ast.Assign) and len(node.targets) == 1
                 and isinstance(node.targets[0], ast.Name) and node.targets[0].id in assignments)]
    assert len(nodes) == len(names) + len(assignments)
    sys.path.insert(0, str(SECTION))
    import check_minimum
    from scipy.special import expn, gamma, gammaincc

    namespace = dict(np=np, c=check_minimum, expn=expn, gamma=gamma, gammaincc=gammaincc)
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(file), "exec"), namespace)
    return namespace


def archived_start(length_reference):
    path = DS / "tail-replay/results/24-check_spectrum.txt"
    values = re.findall(r"^Unrounded fit for reuse \(seven lengths, three shears, b\) (.+)$",
                        path.read_text(encoding="utf-8"), re.MULTILINE)
    # Index one is the first resummation, with the same frozen image support.
    first_split = np.fromstring(values[1], sep=" ")
    assert len(first_split) == 11
    lengths = first_split[:7].copy()
    first_split[:7] = np.log(lengths / length_reference)
    first_split[10] = 0.0  # Analytically stationary by evenness of the reference potential.
    return first_split


class Reference:
    def __init__(self):
        upstream = load_pinned_functions()
        self.evaluate = upstream["energy"]
        self.up_hessian = upstream["hessian"]
        self.constants = upstream["c"]
        self.cas = upstream["winding"](SPLIT, EXP_CUT)
        self.seed = archived_start(self.constants.L_REF)
        self.q0 = self.seed[:7].copy()
        self.d0 = self.seed[7:10].copy()
        self.scale = float(self.raw(self.q0)[0] / 3)
        fit = root(lambda q: self.raw(q)[1] / self.scale, self.q0,
                   jac=lambda q: self.hessian(q), tol=2e-11)
        self.center = fit.x
        self.fit_success = bool(fit.success)
        self.fit_message = str(fit.message)
        self.scale = float(self.raw(self.center)[0] / 3)
        self.curvature = self.hessian(self.center)
        self.mass2, self.modes = eigh(self.curvature, G)

    def embedding(self, q):
        shears = self.d0 * np.exp(POWERS @ (q - self.q0))
        full = np.r_[q, shears, 0.0]
        jac = np.vstack((np.eye(7), shears[:, None] * POWERS, np.zeros(7)))
        return full, jac

    def original_angles(self, coordinates):
        X, Y, U, V, F, W, _ = self.constants.L_REF * np.exp(coordinates[:7])
        dx, dy, dw = coordinates[7:10]
        return np.array([1/6 + (X/(3*U))*dx, 1/6 - (Y/(3*V))*dy, -5/6 + (W/F)*dw])

    def raw(self, q):
        full, jac = self.embedding(q)
        value, gradient = self.evaluate(full, self.cas)
        return value, jac.T @ gradient

    def potential(self, q):
        value, gradient = self.raw(q)
        return value / self.scale, gradient / self.scale

    def hessian(self, q, step=HESS_STEP):
        full, jac = self.embedding(q)
        _, gradient = self.evaluate(full, self.cas)
        chain = POWERS.T @ np.diag(full[7:10] * gradient[7:10]) @ POWERS
        return (jac.T @ self.up_hessian(full, self.cas, step) @ jac + chain) / self.scale

    def omitted_gradient(self, q):
        full, _ = self.embedding(q)
        _, gradient = self.evaluate(full, self.cas)
        return self.original_omitted_covector(q, gradient[7:10], gradient[10]) / self.scale

    def original_omitted_covector(self, q, shear, wall):
        X, Y, U, V, F, W, _ = self.constants.L_REF * np.exp(q)
        return np.r_[shear * [3*U/X, -3*V/Y, F/W], wall]

    def scaled_physical_values(self):
        # Matches check_spectrum.show's conversion from its dimensionless energy.
        volume_factor = np.prod(self.constants.L_REF) / 16 * 2 / (2 * np.pi)**8
        return dict(Hstar_over_M4=float(np.sqrt(self.scale * self.constants.D_REF / volume_factor)),
                    Vstar_over_M4_fourth=float(3 * self.scale * self.constants.D_REF / volume_factor))

    def integrate(self, displacement, velocity, times, settings, algebraic=False):
        u0, _ = self.potential(self.center + displacement)
        h0 = np.sqrt((kinetic(velocity) + u0) / 3)
        assert h0 > 0

        def rhs(tau, state):
            q, v = self.center + state[:7], state[7:14]
            if np.max(np.abs(state[:7])) >= settings["max_displacement"]:
                raise ValueError("displacement left the bounded reference domain")
            u, grad = self.potential(q)
            t = kinetic(v)
            h = np.sqrt((t + u) / 3) if algebraic else state[14]
            if not np.isfinite(h) or h <= 0:
                raise ValueError("expanding branch lost")
            # h is diagnostic-only in the algebraic branch.
            return np.r_[v, -3*h*v - G_INV @ grad, -t, h, 6*h*t]

        solver_options = {}
        if settings.get("use_reference_jacobian"):
            assert settings["method"] == "Radau" and not algebraic

            def near_vacuum_jacobian(_, state):
                # Newton iteration aid. The RHS still evaluates the pinned potential.
                v, h = state[7:14], state[14]
                normed_v = G @ v
                matrix = np.zeros((17,17))
                matrix[:7,7:14] = np.eye(7)
                matrix[7:14,:7] = -G_INV @ self.curvature
                matrix[7:14,7:14] = -3*h*np.eye(7)
                matrix[7:14,14] = -3*v
                matrix[14,7:14] = -normed_v
                matrix[15,14] = 1.
                matrix[16,7:14] = 6*h*normed_v
                matrix[16,14] = 6*kinetic(v)
                return matrix

            solver_options["jac"] = near_vacuum_jacobian
        answer = solve_ivp(rhs, (0, times[-1]), np.r_[displacement, velocity, h0, 0., 0.],
                           dense_output=True, method=settings["method"], rtol=settings["rtol"],
                           atol=settings["atol"], max_step=settings["max_step"], **solver_options)
        if not answer.success:
            raise RuntimeError(f"{answer.message}; last accepted tau={answer.t[-1]}")
        series = answer.sol(times).T
        k = np.einsum("ni,ij,nj->n", series[:,7:14], G, series[:,7:14]) / 2
        evaluated = []
        for state in series:
            q = self.center + state[:7]
            x, _ = self.embedding(q)
            u, grad = self.evaluate(x, self.cas)
            evaluated.append((u / self.scale, -self.original_omitted_covector(q, grad[7:10], grad[10])
                              / self.scale))
        energies = k + np.array([row[0] for row in evaluated])
        h_evolved = series[:, 14].copy()
        if algebraic:
            series[:, 14] = np.sqrt(energies/3)
        fine_energy = cumulative_simpson(6*series[:,14]*k, x=times, initial=0)
        fine_h = cumulative_simpson(k, x=times, initial=0)
        coarse_energy = cumulative_simpson(6*series[::2,14]*k[::2], x=times[::2], initial=0)
        coarse_h = cumulative_simpson(k[::2], x=times[::2], initial=0)
        midpoint = series[1::2]
        coarse = series[::2]
        return series, dict(
            rhs_evaluations=answer.nfev,
            accepted_step_count=len(answer.t)-1, accepted_tau=answer.t.tolist(),
            accepted_max_step=float(np.diff(answer.t).max()),
            solver_message=answer.message,
            max_constraint=float(np.max(np.abs(3*series[:,14]**2 - energies))),
            max_normalized_constraint=float(np.max(np.abs(3*series[:,14]**2 - energies) /
                                              np.maximum(1., np.maximum(3*series[:,14]**2, energies)))),
            max_raychaudhuri_shadow_constraint=float(np.max(np.abs(3*h_evolved**2 - energies))),
            max_energy_balance=float(np.max(np.abs(energies - energies[0] + series[:,16]))),
            maximum_upward_energy_step=float(max(0., np.diff(energies).max())),
            max_energy_increase_from_running_min=float(np.max(energies-np.minimum.accumulate(energies))),
            max_h_increase_from_running_min=float(np.max(series[:,14]-np.minimum.accumulate(series[:,14]))),
            max_recomputed_energy_defect=float(np.max(np.abs(energies-energies[0]+fine_energy))),
            max_recomputed_raychaudhuri_defect=float(np.max(np.abs(series[:,14]-h0+fine_h))),
            independent_quadrature_refinement_energy=float(np.max(np.abs(fine_energy[::2]-coarse_energy))),
            independent_quadrature_refinement_h=float(np.max(np.abs(fine_h[::2]-coarse_h))),
            midpoint_max_displacement_increment=float(max(0., np.max(np.abs(midpoint[:,:7]))
                                                            - np.max(np.abs(coarse[:,:7])))),
            midpoint_max_velocity_increment=float(max(0., np.max(np.abs(midpoint[:,7:14]))
                                                        - np.max(np.abs(coarse[:,7:14])))),
            dissipated_energy=float(series[-1,16]),
            measured_energy_decrease=float(energies[0]-energies[-1]),
            maximum_field_displacement=float(np.max(np.abs(series[:,:7]))),
            maximum_velocity=float(np.max(np.abs(series[:,7:14]))),
            minimum_h=float(series[:,14].min()), energies=energies.tolist(),
            omitted_forces=[row[1].tolist() for row in evaluated])


def kinetic(velocity):
    return .5 * (velocity @ G @ velocity)
