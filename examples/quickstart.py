"""Quickstart example for commit-rhetor: Hyle AST, Historia changelog, Rhetor triad, and CI gate order."""  # noqa: E501

from __future__ import annotations

import json

from commit_rhetor import (
    analyze_hyle_source,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)


def main() -> None:
    hyle = analyze_hyle_source(
        "def add(a: int, b: int) -> int:\n    return a + b\n",
        file_path="math_ops.py",
    )
    diff = (
        "diff --git a/src/auth.py b/src/auth.py\n"
        "--- a/src/auth.py\n"
        "+++ b/src/auth.py\n"
        "@@ -1,2 +1,3 @@\n"
        "+def verify_token(tok: str) -> bool:\n"
        "+    return bool(tok)\n"
    )
    historia = synthesize_historia_changelog(diff)
    rhetor = lint_rhetor_triad(
        "Fix token validation because empty bearer headers bypassed auth, affecting all API routes; verified with unit tests."  # noqa: E501
    )
    ci_plan = solve_ci_gate_order(
        [
            {
                "name": "ruff",
                "command": "ruff check .",
                "cost_seconds": 2.0,
                "fail_probability": 0.25,
            },
            {
                "name": "pytest",
                "command": "pytest -q",
                "cost_seconds": 12.0,
                "fail_probability": 0.15,
            },
            {"name": "mypy", "command": "mypy src", "cost_seconds": 6.0, "fail_probability": 0.20},
        ]
    )

    assert hyle.file_path == "math_ops.py"  # noqa: S101
    assert len(historia.causal_arcs) >= 1  # noqa: S101
    assert rhetor.triad_score >= 0.0  # noqa: S101
    assert len(ci_plan.ordered_stages) == 3  # noqa: S101

    print(
        json.dumps(
            {
                "hyle_ratio": hyle.hyle_ratio,
                "historia_arcs": len(historia.causal_arcs),
                "rhetor_score": rhetor.triad_score,
                "ci_order": [s.name for s in ci_plan.ordered_stages],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
