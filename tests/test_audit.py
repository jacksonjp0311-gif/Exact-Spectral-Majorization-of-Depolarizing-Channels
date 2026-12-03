from __future__ import annotations

import json
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from majorization_audit.graph_exact import graph_from_edges, graph_integer_spectrum, run_exhaustive, verify_graph_case
from majorization_audit.numerical_checks import run_direct_matrix_checks, run_two_site_operator_checks


class ExactGraphTests(unittest.TestCase):
    def test_graph_input_validation(self) -> None:
        with self.assertRaises(ValueError):
            graph_from_edges(3, 2, (0,))
        with self.assertRaises(ValueError):
            graph_from_edges(3, 2, (0, 2, 1))
        with self.assertRaises(ValueError):
            graph_integer_spectrum(2, ((0, 1), (0, 0)), Fraction(0))
        with self.assertRaises(ValueError):
            graph_integer_spectrum(2, ((0, 1), (1, 0)), Fraction(3, 2))

    def test_isolated_product_graph_is_equality(self) -> None:
        result = verify_graph_case(3, ((0, 0), (0, 0)), Fraction(1, 2))
        self.assertEqual(result["violations"], 0)
        self.assertEqual(result["output_spectrum"], result["target_spectrum"])

    def test_nontrivial_graph_at_cp_boundary(self) -> None:
        gamma = ((0, 1), (1, 0))
        result = verify_graph_case(3, gamma, Fraction(9, 8))
        self.assertEqual(result["violations"], 0)
        self.assertEqual(result["min_margin"], 0)

    def test_full_preregistered_exact_enumeration(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "receipts.csv"
            summary = run_exhaustive(str(path))
            self.assertEqual(summary["cases"], 930)
            self.assertEqual(summary["inequalities"], 35094)
            self.assertEqual(summary["violations"], 0)
            self.assertEqual(summary["minimum_integer_margin"], 0)
            self.assertTrue(summary["case_count_matches_preregistration"])
            self.assertTrue(summary["inequality_count_matches_preregistration"])
            self.assertGreater(path.stat().st_size, 500_000)


class MatrixCheckTests(unittest.TestCase):
    def test_independent_matrix_checks(self) -> None:
        result = run_direct_matrix_checks()
        self.assertTrue(result["graph_cases_pass"])
        self.assertTrue(result["two_site_cases_pass"])
        self.assertEqual(result["random_pure_trials"], 96)
        self.assertGreaterEqual(result["heterogeneous_graph_direct_matrix_case"]["minimum_reference_majorization_margin"], -1e-10)

    def test_p_above_one_operator_bounds(self) -> None:
        result = run_two_site_operator_checks()
        self.assertTrue(result["pass"])
        self.assertEqual(result["checks"], 144)
        self.assertTrue(result["rank_deficient_vectors_included"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
