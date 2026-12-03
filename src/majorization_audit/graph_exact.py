"""Integer-only graph-state Weyl-noise enumeration.

The functions here implement the finite, preregistered check. They do not
constitute the proof; the analytic rearrangement argument is in whitepaper.md.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import product
from typing import Iterable, Iterator, Sequence


def physical_parameters(d: int) -> tuple[Fraction, ...]:
    if d < 2:
        raise ValueError("local dimension d must be at least 2")
    return (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(1), Fraction(d * d, d * d - 1))


def edge_pairs(n: int) -> tuple[tuple[int, int], ...]:
    if n < 1:
        raise ValueError("n must be positive")
    return tuple((i, j) for i in range(n) for j in range(i + 1, n))


def graph_from_edges(n: int, d: int, weights: Sequence[int]) -> tuple[tuple[int, ...], ...]:
    pairs = edge_pairs(n)
    if len(weights) != len(pairs):
        raise ValueError("one weight is required for each undirected edge")
    if any(type(w) is not int or not 0 <= w < d for w in weights):
        raise ValueError("edge weights must be integers in Z_d")
    gamma = [[0] * n for _ in range(n)]
    for (i, j), w in zip(pairs, weights):
        gamma[i][j] = gamma[j][i] = w
    return tuple(tuple(row) for row in gamma)


def all_graphs(d: int, n: int) -> Iterator[tuple[int, tuple[tuple[int, ...], ...], tuple[int, ...]]]:
    if d < 2 or n < 1:
        raise ValueError("d must be at least 2 and n must be positive")
    for graph_id, weights in enumerate(product(range(d), repeat=n * (n - 1) // 2)):
        edge_weights = tuple(weights)
        yield graph_id, graph_from_edges(n, d, edge_weights), edge_weights


def _flatten_base_d(values: Sequence[int], d: int) -> int:
    out = 0
    for value in values:
        out = out * d + value
    return out


def _target_integer_spectrum(d: int, n: int, w00: int, m: int) -> list[int]:
    local = [w00 + (d - 1) * m] + [d * m] * (d - 1)
    return sorted((__import__("math").prod(items) for items in product(local, repeat=n)), reverse=True)


def graph_integer_spectrum(
    d: int,
    gamma: Sequence[Sequence[int]],
    p: Fraction,
) -> tuple[list[int], int, int, int]:
    """Return sorted syndrome masses, common one-site denominator, w00, and m."""
    n = len(gamma)
    if d < 2 or n < 1 or any(len(row) != n for row in gamma):
        raise ValueError("gamma must be a nonempty square matrix and d >= 2")
    if any(type(value) is not int for row in gamma for value in row):
        raise ValueError("exact adjacency entries must be integers")
    if any(gamma[i][i] % d != 0 for i in range(n)):
        raise ValueError("adjacency diagonal must be zero modulo d")
    if any((gamma[i][j] - gamma[j][i]) % d for i in range(n) for j in range(n)):
        raise ValueError("adjacency must be symmetric modulo d")
    if not isinstance(p, (Fraction, int)):
        raise TypeError("exact enumeration requires a Fraction or integer p")
    p = Fraction(p)
    pmax = Fraction(d * d, d * d - 1)
    if not 0 <= p <= pmax:
        raise ValueError("p is outside the completely-positive depolarizing interval")
    b, m = p.denominator, p.numerator
    w00 = d * d * b - (d * d - 1) * m
    total_one_site = d * d * b
    masses = [0] * (d**n)
    # Recreate X values for each Z word. The finite grid is small by design.
    for x in product(range(d), repeat=n):
        for z in product(range(d), repeat=n):
            weight = 1
            for xi, zi in zip(x, z):
                weight *= w00 if xi == 0 and zi == 0 else m
                if weight == 0:
                    break
            if weight == 0:
                continue
            y = tuple((z[i] - sum(gamma[i][j] * x[j] for j in range(n))) % d for i in range(n))
            masses[_flatten_base_d(y, d)] += weight
    return sorted(masses, reverse=True), total_one_site, w00, m


def verify_graph_case(d: int, gamma: Sequence[Sequence[int]], p: Fraction) -> dict[str, object]:
    n = len(gamma)
    output, one_denominator, w00, m = graph_integer_spectrum(d, gamma, p)
    target = _target_integer_spectrum(d, n, w00, m)
    if len(output) != d**n or len(target) != d**n:
        raise AssertionError("spectrum length mismatch")
    out_prefix = target_prefix = 0
    margins: list[int] = []
    for ov, tv in zip(output, target):
        out_prefix += ov
        target_prefix += tv
        margins.append(target_prefix - out_prefix)
    denominator = one_denominator**n
    if out_prefix != denominator or target_prefix != denominator:
        raise AssertionError("integer masses do not sum to the common denominator")
    return {
        "d": d,
        "n": n,
        "p_num": Fraction(p).numerator,
        "p_den": Fraction(p).denominator,
        "w00": w00,
        "m": m,
        "one_site_denominator": one_denominator,
        "denominator": denominator,
        "output_spectrum": output,
        "target_spectrum": target,
        "margins": margins,
        "min_margin": min(margins),
        "violations": sum(x < 0 for x in margins),
        "equalities": sum(x == 0 for x in margins),
    }


def exhaustive_preregistered_cases() -> Iterator[tuple[int, int, int, tuple[tuple[int, ...], ...], tuple[int, ...], Fraction]]:
    for d, n in ((2, 4), (3, 3), (4, 3)):
        for graph_id, gamma, edges in all_graphs(d, n):
            for p in physical_parameters(d):
                yield d, n, graph_id, gamma, edges, p


def run_exhaustive(csv_path: str) -> dict[str, object]:
    """Run all preregistered cases and write one exact receipt per inequality."""
    import csv

    case_count = inequality_count = violations = equalities = 0
    minimum_margin: int | None = None
    dimensions: dict[str, dict[str, int]] = {}
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(("d", "n", "graph_id", "edge_weights", "p_num", "p_den", "k", "output_prefix", "target_prefix", "margin", "denominator"))
        for d, n, graph_id, gamma, edges, p in exhaustive_preregistered_cases():
            receipt = verify_graph_case(d, gamma, p)
            case_count += 1
            dim = dimensions.setdefault(f"{d}x{n}", {"graphs": 0, "cases": 0, "inequalities": 0, "violations": 0})
            if p == physical_parameters(d)[0]:
                dim["graphs"] += 1
            dim["cases"] += 1
            out_prefix = target_prefix = 0
            for k, (ov, tv, margin) in enumerate(zip(receipt["output_spectrum"], receipt["target_spectrum"], receipt["margins"]), start=1):
                out_prefix += ov
                target_prefix += tv
                writer.writerow((d, n, graph_id, ";".join(map(str, edges)), p.numerator, p.denominator, k, out_prefix, target_prefix, margin, receipt["denominator"]))
                inequality_count += 1
                equalities += int(margin == 0)
                violations += int(margin < 0)
                minimum_margin = margin if minimum_margin is None else min(minimum_margin, margin)
            dim["inequalities"] += len(receipt["margins"])
            dim["violations"] += receipt["violations"]
    return {
        "protocol": "preregistered exhaustive integer enumeration",
        "cases": case_count,
        "inequalities": inequality_count,
        "violations": violations,
        "equalities": equalities,
        "minimum_integer_margin": minimum_margin,
        "dimensions": dimensions,
        "expected_cases": 930,
        "expected_inequalities": 35094,
        "case_count_matches_preregistration": case_count == 930,
        "inequality_count_matches_preregistration": inequality_count == 35094,
    }

