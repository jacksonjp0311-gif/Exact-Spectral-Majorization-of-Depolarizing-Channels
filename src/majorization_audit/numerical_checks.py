"""Independent small-matrix checks (NumPy; corroboration, not proof)."""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Sequence

import numpy as np

from .graph_exact import graph_integer_spectrum, physical_parameters


def majorization_margins(output: Sequence[float], reference: Sequence[float]) -> np.ndarray:
    x = np.sort(np.asarray(output, dtype=float))[::-1]
    y = np.sort(np.asarray(reference, dtype=float))[::-1]
    if x.shape != y.shape:
        raise ValueError("spectra must have equal length")
    return np.cumsum(y - x)


def _single_site_reference(d: int, p: float, n: int) -> np.ndarray:
    return _heterogeneous_reference(d, [p] * n)


def _heterogeneous_reference(d: int, ps: Sequence[float]) -> np.ndarray:
    spectrum = np.asarray([1.0])
    for p in ps:
        alpha = 1 - p + p / d
        beta = p / d
        local = np.sort(np.asarray([alpha] + [beta] * (d - 1)))[::-1]
        spectrum = np.kron(spectrum, local)
    return np.sort(spectrum)[::-1]


def _graph_state(d: int, gamma: Sequence[Sequence[int]]) -> np.ndarray:
    n = len(gamma)
    omega = np.exp(2j * np.pi / d)
    vector = np.empty(d**n, dtype=complex)
    for index, s in enumerate(product(range(d), repeat=n)):
        phase = sum(gamma[i][j] * s[i] * s[j] for i in range(n) for j in range(i + 1, n))
        vector[index] = omega**phase / np.sqrt(d**n)
    return vector


def _weyl(d: int, x: int, z: int) -> np.ndarray:
    omega = np.exp(2j * np.pi / d)
    shift = np.zeros((d, d), dtype=complex)
    for u in range(d):
        shift[(u + x) % d, u] = 1
    phase = np.diag([omega ** (z * u) for u in range(d)])
    return shift @ phase


def _direct_graph_output(d: int, gamma: Sequence[Sequence[int]], p: float | Sequence[float]) -> np.ndarray:
    n = len(gamma)
    ps = [float(p)] * n if isinstance(p, (int, float)) else [float(x) for x in p]
    if len(ps) != n:
        raise ValueError("one channel parameter is required per site")
    psi = _graph_state(d, gamma)
    rho = np.zeros((d**n, d**n), dtype=complex)
    local_errors = [[(x, z, 1 - ps[i] + ps[i] / (d * d) if (x, z) == (0, 0) else ps[i] / (d * d), _weyl(d, x, z)) for x in range(d) for z in range(d)] for i in range(n)]
    for errors in product(*local_errors):
        weight = float(np.prod([item[2] for item in errors]))
        if weight == 0:
            continue
        unitary = np.asarray([[1.0 + 0j]])
        for item in errors:
            unitary = np.kron(unitary, item[3])
        vector = unitary @ psi
        rho += weight * np.outer(vector, vector.conj())
    return rho


def _apply_one_site_channel(rho: np.ndarray, d: int, p: float, site: int, n: int) -> np.ndarray:
    shape = (d,) * (2 * n)
    tensor = rho.reshape(shape)
    row_axis, col_axis = site, site + n
    reduced = np.trace(tensor, axis1=row_axis, axis2=col_axis)
    # np.trace removes the two axes; place the remaining row and column axes
    # back into their natural site order by an explicit index contraction.
    letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if 2 * n > len(letters):
        raise ValueError("direct tensor implementation supports at most 26 sites")
    row_labels = list(letters[:n])
    col_labels = list(letters[n:2*n])
    reduced_labels = [row_labels[j] for j in range(n) if j != site] + [col_labels[j] for j in range(n) if j != site]
    target_labels = row_labels + col_labels
    eye_labels = [row_labels[site], col_labels[site]]
    term = np.einsum(f"{''.join(reduced_labels)},{''.join(eye_labels)}->{''.join(target_labels)}", reduced, np.eye(d), optimize=True) / d
    return ((1 - p) * tensor + p * term).reshape((d**n, d**n))


def _direct_channel_two_site(rho: np.ndarray, d: int, p: float) -> np.ndarray:
    out = rho.copy()
    out = _apply_one_site_channel(out, d, p, 0, 2)
    out = _apply_one_site_channel(out, d, p, 1, 2)
    return out


def _random_state(rng: np.random.Generator, dimension: int) -> np.ndarray:
    vector = rng.normal(size=dimension) + 1j * rng.normal(size=dimension)
    return vector / np.linalg.norm(vector)


def run_direct_matrix_checks() -> dict[str, object]:
    graph_specs = [
        (2, ((0, 1, 1), (1, 0, 1), (1, 1, 0)), Fraction(1, 4)),
        (2, ((0, 1, 1), (1, 0, 1), (1, 1, 0)), Fraction(0)),
        (3, ((0, 1, 2), (1, 0, 1), (2, 1, 0)), Fraction(1)),
        (4, ((0, 3), (3, 0)), Fraction(16, 15)),
    ]
    graph_receipts = []
    for d, rows, p in graph_specs:
        gamma = tuple(tuple(int(x) for x in row) for row in rows)
        p_float = float(p)
        rho = _direct_graph_output(d, gamma, p_float)
        matrix_spectrum = np.sort(np.linalg.eigvalsh(rho))[::-1]
        integer_spectrum, one_den, _, _ = graph_integer_spectrum(d, gamma, p)
        syndrome_spectrum = np.asarray(integer_spectrum, dtype=float) / (one_den ** len(gamma))
        difference = float(np.max(np.abs(matrix_spectrum - syndrome_spectrum)))
        margins = majorization_margins(matrix_spectrum, _single_site_reference(d, p_float, len(gamma)))
        graph_receipts.append({
            "d": d,
            "n": len(gamma),
            "p": str(p),
            "matrix_trace_error": float(abs(np.trace(rho).real - 1)),
            "minimum_matrix_eigenvalue": float(matrix_spectrum[-1]),
            "max_syndrome_vs_matrix_spectrum_error": difference,
            "minimum_reference_majorization_margin": float(np.min(margins)),
            "max_abs_imaginary_trace": float(abs(np.trace(rho).imag)),
        })

    heterogeneous_gamma = ((0, 1), (1, 0))
    heterogeneous_ps = (0.2, 1.1)
    heterogeneous_rho = _direct_graph_output(3, heterogeneous_gamma, heterogeneous_ps)
    heterogeneous_spectrum = np.sort(np.linalg.eigvalsh(heterogeneous_rho))[::-1]
    heterogeneous_margins = majorization_margins(heterogeneous_spectrum, _heterogeneous_reference(3, heterogeneous_ps))
    heterogeneous_receipt = {
        "d": 3,
        "n": 2,
        "p_by_site": list(heterogeneous_ps),
        "matrix_trace_error": float(abs(np.trace(heterogeneous_rho).real - 1)),
        "minimum_matrix_eigenvalue": float(heterogeneous_spectrum[-1]),
        "minimum_reference_majorization_margin": float(np.min(heterogeneous_margins)),
    }

    rng = np.random.default_rng(20261203)
    two_site_receipts = []
    p_cases = lambda d: (0.0, 0.25, 1.0, d * d / (d * d - 1))
    trials_per_parameter = 8
    for d in (2, 3, 4):
        for p in p_cases(d):
            worst_margin = float("inf")
            worst_trace_error = 0.0
            worst_min_eigenvalue = float("inf")
            for _ in range(trials_per_parameter):
                vector = _random_state(rng, d * d)
                rho = np.outer(vector, vector.conj())
                output = _direct_channel_two_site(rho, d, p)
                spectrum = np.sort(np.linalg.eigvalsh(output))[::-1]
                target = _single_site_reference(d, p, 2)
                margins = majorization_margins(spectrum, target)
                worst_margin = min(worst_margin, float(np.min(margins)))
                worst_trace_error = max(worst_trace_error, float(abs(np.trace(output).real - 1)))
                worst_min_eigenvalue = min(worst_min_eigenvalue, float(spectrum[-1]))
            two_site_receipts.append({
                "d": d,
                "p": p,
                "trials": trials_per_parameter,
                "minimum_majorization_margin": worst_margin,
                "maximum_trace_error": worst_trace_error,
                "minimum_output_eigenvalue": worst_min_eigenvalue,
            })
    return {
        "seed": 20261203,
        "tolerance": 1e-10,
        "graph_direct_matrix_cases": graph_receipts,
        "heterogeneous_graph_direct_matrix_case": heterogeneous_receipt,
        "random_pure_two_site_cases": two_site_receipts,
        "graph_cases_pass": all(x["max_syndrome_vs_matrix_spectrum_error"] <= 1e-10 and x["minimum_reference_majorization_margin"] >= -1e-10 and x["minimum_matrix_eigenvalue"] >= -1e-10 for x in graph_receipts) and heterogeneous_receipt["minimum_reference_majorization_margin"] >= -1e-10 and heterogeneous_receipt["minimum_matrix_eigenvalue"] >= -1e-10,
        "two_site_cases_pass": all(x["minimum_majorization_margin"] >= -1e-10 and x["maximum_trace_error"] <= 1e-10 and x["minimum_output_eigenvalue"] >= -1e-10 for x in two_site_receipts),
        "random_pure_trials": len(two_site_receipts) * trials_per_parameter,
    }


def run_generalization_probes() -> dict[str, object]:
    """Finite falsification probes outside the proved graph-state input class."""
    rng = np.random.default_rng(8675309)
    probes: list[dict[str, object]] = []
    d, n = 2, 3
    for family in ("random_flat_phase", "haar_pure"):
        for p in (0.25, 0.6, 1.0, 4 / 3):
            worst = 0.0
            violation_count = 0
            count = 12
            for trial in range(count):
                if family == "random_flat_phase":
                    phases = rng.uniform(0, 2 * np.pi, size=d**n)
                    vector = np.exp(1j * phases) / np.sqrt(d**n)
                else:
                    vector = _random_state(rng, d**n)
                rho = np.outer(vector, vector.conj())
                output = rho
                for site in range(n):
                    output = _apply_one_site_channel(output, d, p, site, n)
                spectrum = np.sort(np.linalg.eigvalsh(output))[::-1]
                margins = majorization_margins(spectrum, _single_site_reference(d, p, n))
                min_margin = float(np.min(margins))
                worst = min(worst, min_margin)
                violation_count += int(min_margin < -1e-10)
            probes.append({"family": family, "d": d, "n": n, "p": p, "trials": count, "minimum_margin": worst, "violations": violation_count})
    return {
        "interpretation": "finite falsification probes only; they neither prove nor extend the graph-state theorem",
        "seed": 8675309,
        "tolerance": 1e-10,
        "probes": probes,
        "counterexamples_found": sum(item["violations"] for item in probes),
    }


def run_two_site_operator_checks() -> dict[str, object]:
    """Numerically probe the H and reduction-map inequalities in the p>1 proof."""
    rng = np.random.default_rng(31415926)
    records = []
    tolerance = 1e-10
    for d in (2, 3, 4):
        lambdas = [
            np.asarray([1.0] + [0.0] * (d - 1)),
            np.full(d, 1.0 / d),
            np.asarray([0.6, 0.4] + [0.0] * (d - 2)),
            np.asarray([0.500001, 0.499999] + [0.0] * (d - 2)),
        ]
        for _ in range(12):
            values = rng.random(d)
            lambdas.append(values / values.sum())
        pmax = d * d / (d * d - 1)
        parameters = (1 + 1e-7, (1 + pmax) / 2, pmax)
        for lam in lambdas:
            vector = np.zeros(d * d, dtype=complex)
            for i, value in enumerate(lam):
                vector[i * d + i] = np.sqrt(value)
            projector = np.outer(vector, vector.conj())
            diagonal_a = np.asarray([lam[i] + lam[j] for i in range(d) for j in range(d)])
            a_matrix = np.diag(diagonal_a)
            reduction = np.eye(d * d) - a_matrix + projector
            min_reduction = float(np.linalg.eigvalsh(reduction)[0])
            for p in parameters:
                t = d * (p - 1) / p
                h = a_matrix - t * projector
                upper_gap = np.eye(d * d) + (1 - t) * projector - h
                records.append({
                    "d": d,
                    "p": p,
                    "schmidt_rank": int(np.count_nonzero(lam > 1e-14)),
                    "min_H_eigenvalue": float(np.linalg.eigvalsh(h)[0]),
                    "min_reduction_eigenvalue": min_reduction,
                    "min_upper_gap_eigenvalue": float(np.linalg.eigvalsh(upper_gap)[0]),
                    "trace_H_error": float(abs(np.trace(h).real - (2 * d - t))),
                })
    passed = all(
        rec["min_H_eigenvalue"] >= -tolerance
        and rec["min_reduction_eigenvalue"] >= -tolerance
        and rec["min_upper_gap_eigenvalue"] >= -tolerance
        and rec["trace_H_error"] <= tolerance
        for rec in records
    )
    return {
        "seed": 31415926,
        "tolerance": tolerance,
        "checks": len(records),
        "minimum_H_eigenvalue": min(rec["min_H_eigenvalue"] for rec in records),
        "minimum_reduction_eigenvalue": min(rec["min_reduction_eigenvalue"] for rec in records),
        "minimum_upper_gap_eigenvalue": min(rec["min_upper_gap_eigenvalue"] for rec in records),
        "rank_deficient_vectors_included": True,
        "pass": passed,
        "records": records,
    }

