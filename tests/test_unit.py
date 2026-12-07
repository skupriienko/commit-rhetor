"""Unit tests for hyle-historia-commit-rhetor core engines."""

from __future__ import annotations

from pathlib import Path

import pytest

from hyle_historia_commit_rhetor import (
    CiStage,
    analyze_hyle_source,
    audit_hyle_ast,
    check_license_status,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)


def test_license_status_apache_2() -> None:
    status = check_license_status()
    assert status.spdx_id == "Apache-2.0"
    assert status.osi_approved is True
    assert status.requires_notice is True


def test_hyle_distinguishes_essence_from_boilerplate() -> None:
    essence_code = """
def fibonacci(n: int) -> int:
    if n <= 1:
        return n
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
"""
    ceremonial_code = """
import os
import sys

class Wrapper:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return "Wrapper"

    def noop(self):
        pass
        return None
"""
    rep_essence = analyze_hyle_source(essence_code, "essence.py")
    rep_ceremony = analyze_hyle_source(ceremonial_code, "ceremony.py")
    assert rep_essence.hyle_ratio < 0.40
    assert rep_essence.verdict == "PASS"
    assert rep_ceremony.hyle_ratio > 0.70
    assert rep_ceremony.verdict in {"WARN", "FAIL"}
    assert len(rep_ceremony.hotspots) >= 1


def test_hyle_audit_directory(tmp_path: Path) -> None:
    (tmp_path / "logic.py").write_text(
        "def compute(x: int) -> int:\n    return x * 2 + 1 if x > 0 else 0\n",
        encoding="utf-8",
    )
    report = audit_hyle_ast(tmp_path)
    assert report.files_scanned == 1
    assert report.passed is True
    assert report.verdict == "PASS"


def test_historia_synthesizes_causal_arcs() -> None:
    diff = """diff --git a/src/models.py b/src/models.py
+++ b/src/models.py
@@ -1,2 +1,4 @@
+class NewRecord:
+    pass
diff --git a/src/cli.py b/src/cli.py
+++ b/src/cli.py
@@ -5,0 +6,2 @@
+def run_cli():
+    return 0
diff --git a/tests/test_models.py b/tests/test_models.py
+++ b/tests/test_models.py
@@ -1,0 +1,2 @@
+def test_record():
+    assert True
"""
    report = synthesize_historia_changelog(diff)
    assert report.files_changed == 3
    assert report.insertions == 6
    assert "models" in report.layers_touched
    assert "cli" in report.layers_touched
    assert "tests" in report.layers_touched
    assert len(report.causal_arcs) >= 2
    assert "# Historia Changelog:" in report.markdown


def test_rhetor_triad_passes_complete_rationale() -> None:
    msg = (
        "feat(ci): order stages by fail_probability/cost_seconds\n\n"
        "## Context & Decision\n"
        "Because slow integration tests delayed feedback for developers, we chose Smith's rule "
        "over static ordering as a trade-off for deterministic latency.\n\n"
        "## Impact\n"
        "This reduces operator timeout pain and eliminates breaking CI queue friction.\n\n"
        "## Verification\n"
        "Verified via pytest, mypy, and ruff with exit 0; benchmark p95 improved. Closes #42.\n"
    )
    report = lint_rhetor_triad(msg, min_triad=0.60)
    assert report.passed is True
    assert report.missing_pillars == []
    assert report.triad_score >= 0.60


def test_rhetor_triad_detects_missing_pillars() -> None:
    report = lint_rhetor_triad("wip: tweak stuff", min_triad=0.60)
    assert report.passed is False
    assert set(report.missing_pillars) == {"Logos", "Pathos", "Ethos"}
    assert len(report.prompts) == 3


def test_ci_gate_solver_respects_dag_and_optimality() -> None:
    stages = [
        CiStage(
            name="slow_e2e",
            command="pytest tests/e2e",
            cost_seconds=100.0,
            fail_probability=0.05,
        ),
        CiStage(name="ruff", command="ruff check .", cost_seconds=2.0, fail_probability=0.40),
        CiStage(
            name="build",
            command="python -m build",
            cost_seconds=10.0,
            fail_probability=0.20,
            depends_on=("ruff",),
        ),
    ]
    plan = solve_ci_gate_order(stages)
    names = [s.name for s in plan.ordered_stages]
    assert names[0] == "ruff"
    assert names.index("ruff") < names.index("build")
    assert plan.expected_cost_seconds <= plan.naive_cost_seconds
    assert "set -euo pipefail" in plan.generated_script


def test_ci_gate_solver_rejects_cycles() -> None:
    stages = [
        CiStage(
            name="a",
            command="echo a",
            cost_seconds=1.0,
            fail_probability=0.1,
            depends_on=("b",),
        ),
        CiStage(
            name="b",
            command="echo b",
            cost_seconds=1.0,
            fail_probability=0.1,
            depends_on=("a",),
        ),
    ]
    with pytest.raises(ValueError, match="Cycle"):
        solve_ci_gate_order(stages)
