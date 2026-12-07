"""CLI entrypoint for hyle-historia-commit-rhetor."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .engine import (
    audit_hyle_ast,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)


def _read_text_or_stdin(path_arg: str) -> str:
    if path_arg == "-":
        return sys.stdin.read()
    return Path(path_arg).read_text(encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    """Build argument parser for hyle-historia-commit-rhetor CLI."""
    parser = argparse.ArgumentParser(
        prog="hyle-historia-commit-rhetor",
        description=(
            "Hyle AST boilerplate linter, Historia causal changelog synthesizer, "
            "Logos-Pathos-Ethos triad linter, and fail-fast CI gate solver."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_hyle = sub.add_parser("hyle", help="Lint Python AST boilerplate-to-essence ratio.")
    p_hyle.add_argument("target", help="Python file or directory to audit.")
    p_hyle.add_argument("--max-ratio", type=float, default=0.60, help="Max allowed Hyle ratio.")
    p_hyle.add_argument("--format", choices=["json", "text"], default="json")

    p_hist = sub.add_parser("historia", help="Synthesize causal changelog from unified diff.")
    p_hist.add_argument("diff_file", help="Path to unified diff file, or '-' for stdin.")
    p_hist.add_argument("--format", choices=["json", "markdown"], default="markdown")

    p_rhetor = sub.add_parser("rhetor", help="Lint commit/ADR Logos-Pathos-Ethos triad.")
    p_rhetor.add_argument("message_file", help="Path to commit/ADR text file, or '-' for stdin.")
    p_rhetor.add_argument("--min-triad", type=float, default=0.60, help="Minimum triad score.")
    p_rhetor.add_argument("--format", choices=["json", "text"], default="json")

    p_ci = sub.add_parser("ci-gate", help="Solve fail-fast CI stage execution order.")
    p_ci.add_argument("stages_json", help="Path to JSON file containing CI stage definitions.")
    p_ci.add_argument(
        "--emit-script",
        action="store_true",
        help="Print generated filter_ci_gate.sh script instead of JSON summary.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run CLI command and return process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "hyle":
        report = audit_hyle_ast(Path(args.target), max_ratio=args.max_ratio)
        if args.format == "json":
            print(json.dumps(report.to_dict(), indent=2))
        else:
            print(
                f"Hyle AST Audit: {report.verdict} "
                f"(ratio={report.hyle_ratio:.2f}, files={report.files_scanned})"
            )
        return 0 if report.passed else 1

    if args.command == "historia":
        diff_text = _read_text_or_stdin(args.diff_file)
        hist = synthesize_historia_changelog(diff_text)
        if args.format == "json":
            print(json.dumps(hist.to_dict(), indent=2))
        else:
            print(hist.markdown, end="")
        return 0

    if args.command == "rhetor":
        text = _read_text_or_stdin(args.message_file)
        rhetor = lint_rhetor_triad(text, min_triad=args.min_triad)
        if args.format == "json":
            print(json.dumps(rhetor.to_dict(), indent=2))
        else:
            status = "PASS" if rhetor.passed else "FAIL"
            print(
                f"Rhetor Triad: {status} (triad={rhetor.triad_score:.2f}, "
                f"logos={rhetor.logos_score:.2f}, pathos={rhetor.pathos_score:.2f}, "
                f"ethos={rhetor.ethos_score:.2f})"
            )
        return 0 if rhetor.passed else 1

    if args.command == "ci-gate":
        raw_stages = json.loads(Path(args.stages_json).read_text(encoding="utf-8"))
        if not isinstance(raw_stages, list):
            raise ValueError("stages_json must contain a JSON array of stage objects")
        plan = solve_ci_gate_order(raw_stages)
        if args.emit_script:
            print(plan.generated_script, end="")
        else:
            print(json.dumps(plan.to_dict(), indent=2))
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
