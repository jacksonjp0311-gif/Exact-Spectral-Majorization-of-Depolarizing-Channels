from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from majorization_audit.graph_exact import run_exhaustive
from majorization_audit.numerical_checks import run_direct_matrix_checks, run_generalization_probes, run_two_site_operator_checks


def main() -> None:
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    exact = run_exhaustive(str(data / "exact_graph_inequalities.csv"))
    (data / "graph_enumeration_summary.json").write_text(json.dumps(exact, indent=2) + "\n", encoding="utf-8")
    numeric = run_direct_matrix_checks()
    (data / "direct_matrix_checks.json").write_text(json.dumps(numeric, indent=2) + "\n", encoding="utf-8")
    probes = run_generalization_probes()
    (data / "generalization_probes.json").write_text(json.dumps(probes, indent=2) + "\n", encoding="utf-8")
    operator_checks = run_two_site_operator_checks()
    (data / "two_site_operator_checks.json").write_text(json.dumps(operator_checks, indent=2) + "\n", encoding="utf-8")
    report = {
        "exact_enumeration_pass": exact["violations"] == 0 and exact["case_count_matches_preregistration"] and exact["inequality_count_matches_preregistration"],
        "direct_matrix_pass": numeric["graph_cases_pass"] and numeric["two_site_cases_pass"],
        "two_site_operator_pass": operator_checks["pass"],
        "generalization_probe_counterexamples": probes["counterexamples_found"],
        "interpretation": "numerical corroboration is separate from the analytic proof; no generalized theorem is inferred from random probes",
    }
    (data / "run_summary.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    if not report["exact_enumeration_pass"] or not report["direct_matrix_pass"] or not report["two_site_operator_pass"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
