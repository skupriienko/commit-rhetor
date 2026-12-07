"""Core analysis and synthesis engines for hyle-historia-commit-rhetor."""

from __future__ import annotations

import ast
import heapq
import re
import shlex
from pathlib import Path
from typing import Any

from .models import (
    CausalArc,
    CiGatePlan,
    CiStage,
    HistoriaChangelogReport,
    HyleAuditReport,
    HyleFileReport,
    HyleHotspot,
    RhetorTriadReport,
)

# ---------------------------------------------------------------------------
# 1. #240 Hyle: Matter-vs-Form Ceremonial Boilerplate-to-Essence AST Linter
# ---------------------------------------------------------------------------

_BOILERPLATE_DUNDERS = frozenset(
    {"__repr__", "__str__", "__eq__", "__ne__", "__hash__", "__lt__", "__le__", "__gt__", "__ge__"}
)


def _is_trivial_return(node: ast.Return) -> bool:
    if node.value is None:
        return True
    return isinstance(node.value, (ast.Constant, ast.Name))


def _is_docstring_expr(node: ast.stmt) -> bool:
    return (
        isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    )


def _is_trivial_init(func: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    if func.name != "__init__":
        return False
    body = [s for s in func.body if not _is_docstring_expr(s)]
    if not body:
        return True
    for stmt in body:
        if isinstance(stmt, ast.Pass):
            continue
        if (
            isinstance(stmt, ast.Assign)
            and len(stmt.targets) == 1
            and isinstance(stmt.targets[0], ast.Attribute)
            and isinstance(stmt.targets[0].value, ast.Name)
            and stmt.targets[0].value.id == "self"
            and isinstance(stmt.value, ast.Name)
        ):
            continue
        return False
    return True


def _count_function_hyle(
    func: ast.FunctionDef | ast.AsyncFunctionDef,
) -> tuple[int, int, str]:
    """Return (ceremonial_nodes, essence_nodes, reason) for a function AST."""
    ceremonial = 0
    essence = 0
    reasons: list[str] = []

    if func.name in _BOILERPLATE_DUNDERS:
        ceremonial += 2
        reasons.append(f"boilerplate dunder {func.name}")

    if _is_trivial_init(func):
        body_count = max(1, len([s for s in func.body if not _is_docstring_expr(s)]))
        return body_count + 1, 0, "trivial attribute-assignment __init__"

    for node in ast.walk(func):
        if isinstance(node, (ast.Pass, ast.Import, ast.ImportFrom)) or (
            isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)
        ):
            ceremonial += 1
        elif isinstance(node, ast.Return):
            if _is_trivial_return(node):
                ceremonial += 1
            else:
                essence += 1
        elif isinstance(node, ast.ExceptHandler):
            if len(node.body) == 1 and isinstance(node.body[0], (ast.Pass, ast.Raise)):
                ceremonial += 1
            else:
                essence += 1
        elif isinstance(
            node,
            (
                ast.If,
                ast.For,
                ast.AsyncFor,
                ast.While,
                ast.With,
                ast.AsyncWith,
                ast.Match,
                ast.Call,
                ast.BinOp,
                ast.BoolOp,
                ast.Compare,
                ast.ListComp,
                ast.SetComp,
                ast.DictComp,
                ast.GeneratorExp,
                ast.AugAssign,
                ast.Raise,
            ),
        ):
            essence += 1
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            val = node.value
            if val is None or isinstance(val, (ast.Constant, ast.Name)):
                ceremonial += 1
            else:
                essence += 1

    if not reasons:
        if essence == 0 and ceremonial > 0:
            reasons.append("stub or pass-through with zero domain logic")
        elif ceremonial > essence * 2:
            reasons.append("ceremonial scaffolding outweighs domain logic")

    return ceremonial, essence, "; ".join(reasons) if reasons else "elevated boilerplate ratio"


def analyze_hyle_source(
    source: str,
    file_path: str = "<memory>",
    max_ratio: float = 0.60,
) -> HyleFileReport:
    """Analyze Python source text for ceremonial boilerplate (Hyle) vs domain logic (Form)."""
    if not 0.0 < max_ratio <= 1.0:
        raise ValueError("max_ratio must be in (0.0, 1.0]")

    try:
        tree = ast.parse(source, filename=file_path)
    except SyntaxError as exc:
        hotspot = HyleHotspot(
            file_path=file_path,
            symbol="<module>",
            line=exc.lineno or 1,
            ceremonial_nodes=1,
            essence_nodes=0,
            hyle_ratio=1.0,
            reason=f"SyntaxError: {exc.msg}",
        )
        return HyleFileReport(
            file_path=file_path,
            ceremonial_nodes=1,
            essence_nodes=0,
            hyle_ratio=1.0,
            verdict="FAIL",
            hotspots=[hotspot],
        )

    ceremonial = 0
    essence = 0
    hotspots: list[HyleHotspot] = []

    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom, ast.Pass)) or _is_docstring_expr(node):
            ceremonial += 1
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            val = node.value
            if val is None or isinstance(val, (ast.Constant, ast.Name)):
                ceremonial += 1
            else:
                essence += 1
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            c, e, reason = _count_function_hyle(node)
            ceremonial += c
            essence += e
            total = c + e
            ratio = c / total if total > 0 else 0.0
            if ratio > max_ratio and total >= 2:
                hotspots.append(
                    HyleHotspot(
                        file_path=file_path,
                        symbol=node.name,
                        line=node.lineno,
                        ceremonial_nodes=c,
                        essence_nodes=e,
                        hyle_ratio=ratio,
                        reason=reason,
                    )
                )
        elif isinstance(node, ast.ClassDef):
            for child in node.body:
                if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    c, e, reason = _count_function_hyle(child)
                    ceremonial += c
                    essence += e
                    total = c + e
                    ratio = c / total if total > 0 else 0.0
                    if ratio > max_ratio and total >= 2:
                        hotspots.append(
                            HyleHotspot(
                                file_path=file_path,
                                symbol=f"{node.name}.{child.name}",
                                line=child.lineno,
                                ceremonial_nodes=c,
                                essence_nodes=e,
                                hyle_ratio=ratio,
                                reason=reason,
                            )
                        )
                elif isinstance(child, (ast.Pass, ast.AnnAssign)) or _is_docstring_expr(child):
                    ceremonial += 1
                else:
                    essence += 1
        else:
            essence += 1

    total_nodes = ceremonial + essence
    hyle_ratio = ceremonial / total_nodes if total_nodes > 0 else 0.0
    if hyle_ratio <= max_ratio:
        verdict = "PASS"
    elif hyle_ratio <= min(1.0, max_ratio + 0.15):
        verdict = "WARN"
    else:
        verdict = "FAIL"

    return HyleFileReport(
        file_path=file_path,
        ceremonial_nodes=ceremonial,
        essence_nodes=essence,
        hyle_ratio=hyle_ratio,
        verdict=verdict,
        hotspots=hotspots,
    )


def audit_hyle_ast(target: Path, max_ratio: float = 0.60) -> HyleAuditReport:
    """Audit a Python file or directory tree for ceremonial boilerplate-to-essence ratio."""
    if not target.exists():
        raise FileNotFoundError(f"Target path does not exist: {target}")

    py_files = (
        [target]
        if target.is_file()
        else sorted(
            p
            for p in target.rglob("*.py")
            if "__pycache__" not in p.parts and ".venv" not in p.parts
        )
    )

    file_reports: list[HyleFileReport] = []
    total_ceremonial = 0
    total_essence = 0

    for py_file in py_files:
        source = py_file.read_text(encoding="utf-8", errors="replace")
        rel = str(py_file) if target.is_file() else str(py_file.relative_to(target))
        rep = analyze_hyle_source(source, file_path=rel, max_ratio=max_ratio)
        file_reports.append(rep)
        total_ceremonial += rep.ceremonial_nodes
        total_essence += rep.essence_nodes

    total_nodes = total_ceremonial + total_essence
    hyle_ratio = total_ceremonial / total_nodes if total_nodes > 0 else 0.0
    passed = hyle_ratio <= max_ratio and len(py_files) > 0
    if not py_files:
        verdict = "FAIL"
    elif hyle_ratio <= max_ratio:
        verdict = "PASS"
    elif hyle_ratio <= min(1.0, max_ratio + 0.15):
        verdict = "WARN"
    else:
        verdict = "FAIL"

    recommendations: list[str] = []
    if not py_files:
        recommendations.append("No Python files found in target path.")
    if hyle_ratio > max_ratio:
        recommendations.append(
            f"Overall Hyle ratio {hyle_ratio:.2f} exceeds ceiling {max_ratio:.2f}; "
            "collapse trivial pass-through wrappers or use @dataclass(frozen=True) for data bags."
        )
    hotspot_count = sum(len(f.hotspots) for f in file_reports)
    if hotspot_count > 0:
        recommendations.append(
            f"Inspect {hotspot_count} boilerplate hotspot(s) and inline single-use wrappers."
        )

    return HyleAuditReport(
        target=str(target),
        files_scanned=len(py_files),
        total_ceremonial_nodes=total_ceremonial,
        total_essence_nodes=total_essence,
        hyle_ratio=hyle_ratio,
        max_ratio=max_ratio,
        passed=passed,
        verdict=verdict,
        files=file_reports,
        recommendations=recommendations,
    )


# ---------------------------------------------------------------------------
# 2. #247 Historia-Changelog: Causal Architectural Narrative Synthesizer
# ---------------------------------------------------------------------------

_SYMBOL_DEF_RE = re.compile(r"^\+\s*(?:async\s+)?(?:def|class|fn|struct|function)\s+([A-Za-z_]\w*)")


def _classify_layer(path: str) -> str:
    lower = path.lower()
    if "test" in lower:
        return "tests"
    if "mcp" in lower or "server" in lower:
        return "mcp"
    if "cli" in lower or "main" in lower:
        return "cli"
    if "model" in lower or "schema" in lower or "types" in lower:
        return "models"
    if "security" in lower or "guard" in lower or "auth" in lower:
        return "security"
    if "readme" in lower or "skill" in lower or lower.endswith(".md"):
        return "docs"
    if lower.endswith((".toml", ".json", ".yaml", ".yml", ".sh")):
        return "config"
    return "core"


def synthesize_historia_changelog(diff_text: str) -> HistoriaChangelogReport:
    """Synthesize a causal architectural narrative changelog from a unified git diff."""
    files: list[str] = []
    current_file: str | None = None
    insertions = 0
    deletions = 0
    layer_files: dict[str, list[str]] = {}
    layer_symbols: dict[str, list[str]] = {}

    for raw_line in diff_text.splitlines():
        if raw_line.startswith("+++ b/"):
            current_file = raw_line[6:].strip()
            if current_file and current_file not in files:
                files.append(current_file)
                layer = _classify_layer(current_file)
                layer_files.setdefault(layer, []).append(current_file)
                layer_symbols.setdefault(layer, [])
        elif raw_line.startswith("+++ ") and current_file is None:
            candidate = raw_line[4:].strip()
            if candidate != "/dev/null" and candidate not in files:
                current_file = candidate
                files.append(current_file)
                layer = _classify_layer(current_file)
                layer_files.setdefault(layer, []).append(current_file)
                layer_symbols.setdefault(layer, [])
        elif raw_line.startswith("diff --git "):
            current_file = None
        elif raw_line.startswith("+") and not raw_line.startswith("+++"):
            insertions += 1
            sym_match = _SYMBOL_DEF_RE.match(raw_line)
            if sym_match and current_file is not None:
                layer = _classify_layer(current_file)
                sym = sym_match.group(1)
                if sym not in layer_symbols[layer]:
                    layer_symbols[layer].append(sym)
        elif raw_line.startswith("-") and not raw_line.startswith("---"):
            deletions += 1

    layers_touched = sorted(layer_files.keys())
    causal_arcs: list[CausalArc] = []

    if "models" in layer_files or "core" in layer_files:
        core_files = layer_files.get("models", []) + layer_files.get("core", [])
        core_syms = layer_symbols.get("models", []) + layer_symbols.get("core", [])
        downstream = layer_files.get("cli", []) + layer_files.get("mcp", [])
        causal_arcs.append(
            CausalArc(
                cause="Domain schema or core engine evolution",
                mechanism=(
                    f"Updated {len(core_files)} core/model file(s)"
                    + (f" ({', '.join(core_syms[:4])})" if core_syms else "")
                ),
                effect=(
                    f"Propagated changes to {len(downstream)} interface file(s)"
                    if downstream
                    else "Refined internal domain behavior"
                ),
                files=core_files + downstream,
                symbols=core_syms,
            )
        )

    if "security" in layer_files:
        sec_files = layer_files["security"]
        sec_syms = layer_symbols.get("security", [])
        causal_arcs.append(
            CausalArc(
                cause="Hardening or policy enforcement requirement",
                mechanism=f"Modified security/guard layer across {', '.join(sec_files)}",
                effect="Enforced runtime invariants and boundary checks",
                files=sec_files,
                symbols=sec_syms,
            )
        )

    if "tests" in layer_files:
        test_files = layer_files["tests"]
        test_syms = layer_symbols.get("tests", [])
        causal_arcs.append(
            CausalArc(
                cause="Verification of behavioral changes",
                mechanism=f"Added/updated {len(test_files)} test file(s)",
                effect="Closed regression loop on modified architectural layers",
                files=test_files,
                symbols=test_syms,
            )
        )

    if not causal_arcs and files:
        causal_arcs.append(
            CausalArc(
                cause="Repository maintenance or configuration update",
                mechanism=f"Modified {len(files)} file(s) (+{insertions}/-{deletions})",
                effect="Updated project configuration or documentation",
                files=files,
                symbols=[],
            )
        )

    sections: dict[str, list[str]] = {
        "Core & Domain": layer_files.get("models", [])
        + layer_files.get("core", [])
        + layer_files.get("security", []),
        "Interfaces (CLI/MCP)": layer_files.get("cli", []) + layer_files.get("mcp", []),
        "Verification & Tests": layer_files.get("tests", []),
        "Configuration & Docs": layer_files.get("config", []) + layer_files.get("docs", []),
    }
    sections = {k: v for k, v in sections.items() if v}

    if not files:
        headline = "No architectural diff hunks detected"
    else:
        headline = (
            f"Architectural update across {len(files)} file(s) "
            f"[{', '.join(layers_touched)}] (+{insertions}/-{deletions})"
        )

    md_lines = [f"# Historia Changelog: {headline}", ""]
    if causal_arcs:
        md_lines.append("## Causal Narrative Arcs")
        for idx, arc in enumerate(causal_arcs, start=1):
            md_lines.append(
                f"{idx}. **Cause:** {arc.cause} -> **Mechanism:** {arc.mechanism} "
                f"-> **Effect:** {arc.effect}."
            )
        md_lines.append("")

    for sec_name, sec_files in sections.items():
        md_lines.append(f"## {sec_name}")
        for fpath in sec_files:
            md_lines.append(f"- `{fpath}`")
        md_lines.append("")

    return HistoriaChangelogReport(
        headline=headline,
        files_changed=len(files),
        insertions=insertions,
        deletions=deletions,
        layers_touched=layers_touched,
        causal_arcs=causal_arcs,
        sections=sections,
        markdown="\n".join(md_lines).rstrip() + "\n",
    )


# ---------------------------------------------------------------------------
# 3. #233 Logos-Pathos-Ethos: Commit / ADR Rationale Triad Linter
# ---------------------------------------------------------------------------

_LOGOS_PATTERNS: tuple[tuple[str, str], ...] = (
    ("causality", r"\b(because|therefore|since|due to|results in|consequently)\b"),
    ("tradeoff", r"\b(trade-?off|alternative|instead of|versus|vs\.?|constraint)\b"),
    ("mechanism", r"\b(algorithm|complexity|invariant|architecture|o\(|latency|memory)\b"),
    ("adr_decision", r"(?im)^#+\s*(context|decision|alternatives|consequences)\b"),
)

_PATHOS_PATTERNS: tuple[tuple[str, str], ...] = (
    ("stakeholder", r"\b(user|operator|developer|maintainer|caller|customer|team)\b"),
    ("impact", r"\b(impact|breaking|migration|ergonomic|experience|ux|pain|friction)\b"),
    ("risk", r"\b(risk|downtime|outage|failure|regression|error|timeout|visibility)\b"),
)

_ETHOS_PATTERNS: tuple[tuple[str, str], ...] = (
    ("verification", r"\b(pytest|ruff|mypy|test|tests|verified|passed|coverage|exit 0)\b"),
    ("standard", r"\b(rfc|pep|cwe|spdx|apache-2\.0|spec|adr-\d+|iso)\b"),
    ("reference", r"(?i)(closes\s+#\d+|fixes\s+#\d+|refs?\s+#\d+|#\d+|sha[:\s]+[0-9a-f]{7,})"),
    ("benchmark", r"\b(benchmark|measured|observed|profiled|p95|p99)\b"),
)


def _score_pillar(text: str, patterns: tuple[tuple[str, str], ...]) -> tuple[float, list[str]]:
    matched: list[str] = []
    for label, pattern in patterns:
        if re.search(pattern, text):
            matched.append(label)
    score = min(1.0, len(matched) / max(1, len(patterns) - 1))
    return score, matched


def lint_rhetor_triad(text: str, min_triad: float = 0.60) -> RhetorTriadReport:
    """Audit commit message or ADR text for Logos, Pathos, and Ethos completeness."""
    if not 0.0 <= min_triad <= 1.0:
        raise ValueError("min_triad must be in [0.0, 1.0]")

    logos_score, logos_hits = _score_pillar(text, _LOGOS_PATTERNS)
    pathos_score, pathos_hits = _score_pillar(text, _PATHOS_PATTERNS)
    ethos_score, ethos_hits = _score_pillar(text, _ETHOS_PATTERNS)

    raw_avg = (logos_score + pathos_score + ethos_score) / 3.0
    missing: list[str] = []
    prompts: list[str] = []

    if logos_score < 0.30:
        missing.append("Logos")
        prompts.append(
            "Add Logos: explain technical causality, constraints, or alternatives considered."
        )
    if pathos_score < 0.30:
        missing.append("Pathos")
        prompts.append(
            "Add Pathos: state user/operator impact, migration friction, or failure risk."
        )
    if ethos_score < 0.30:
        missing.append("Ethos")
        prompts.append(
            "Add Ethos: cite observed tests (pytest/mypy/ruff), benchmarks, or spec/issue IDs."
        )

    # Penalize incomplete triads so missing any pillar prevents passing a high bar
    triad_score = raw_avg * (0.70 if missing else 1.0)
    passed = triad_score >= min_triad and len(missing) == 0

    return RhetorTriadReport(
        logos_score=logos_score,
        pathos_score=pathos_score,
        ethos_score=ethos_score,
        triad_score=triad_score,
        min_triad=min_triad,
        passed=passed,
        missing_pillars=missing,
        matched_signals={
            "Logos": logos_hits,
            "Pathos": pathos_hits,
            "Ethos": ethos_hits,
        },
        prompts=prompts,
    )


# ---------------------------------------------------------------------------
# 4. #221 Filter_ci_gate.sh: Fail-Fast CI Stage Cost Ordering Solver
# ---------------------------------------------------------------------------


def _coerce_stage(raw: CiStage | dict[str, Any]) -> CiStage:
    if isinstance(raw, CiStage):
        stage = raw
    else:
        name = str(raw["name"])
        command = str(raw["command"])
        cost_seconds = float(raw["cost_seconds"])
        fail_probability = float(raw["fail_probability"])
        deps_raw = raw.get("depends_on", ())
        depends_on = tuple(str(d) for d in deps_raw)
        stage = CiStage(
            name=name,
            command=command,
            cost_seconds=cost_seconds,
            fail_probability=fail_probability,
            depends_on=depends_on,
        )

    if not stage.name.strip():
        raise ValueError("CI stage name must be non-empty")
    if stage.cost_seconds <= 0.0:
        raise ValueError(f"CI stage '{stage.name}' cost_seconds must be > 0")
    if not 0.0 <= stage.fail_probability <= 1.0:
        raise ValueError(f"CI stage '{stage.name}' fail_probability must be in [0.0, 1.0]")
    return stage


def _expected_sequence_cost(stages: list[CiStage]) -> float:
    survival = 1.0
    expected = 0.0
    for stage in stages:
        expected += survival * stage.cost_seconds
        survival *= 1.0 - stage.fail_probability
    return expected


def _render_filter_ci_gate_script(stages: list[CiStage]) -> str:
    lines = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        "",
        "run_stage() {",
        '  local stage_name="$1"',
        "  shift",
        '  echo "[ci-gate] running ${stage_name}"',
        '  "$@"',
        "}",
        "",
    ]
    for stage in stages:
        parts = shlex.split(stage.command)
        quoted = " ".join(shlex.quote(p) for p in parts) if parts else shlex.quote(stage.command)
        lines.append(
            f"# p_fail={stage.fail_probability:.2f} cost={stage.cost_seconds:.2f}s"
        )
        lines.append(f"run_stage {shlex.quote(stage.name)} {quoted}")
    return "\n".join(lines) + "\n"


def solve_ci_gate_order(stages: list[CiStage | dict[str, Any]]) -> CiGatePlan:
    """Solve DAG-constrained fail-fast CI stage order minimizing expected cost."""
    if not stages:
        raise ValueError("At least one CI stage is required")

    coerced = [_coerce_stage(s) for s in stages]
    by_name: dict[str, CiStage] = {}
    for stage in coerced:
        if stage.name in by_name:
            raise ValueError(f"Duplicate CI stage name: {stage.name}")
        by_name[stage.name] = stage

    in_degree: dict[str, int] = {s.name: 0 for s in coerced}
    dependents: dict[str, list[str]] = {s.name: [] for s in coerced}
    for stage in coerced:
        for dep in stage.depends_on:
            if dep not in by_name:
                raise ValueError(f"Stage '{stage.name}' depends on unknown stage '{dep}'")
            in_degree[stage.name] += 1
            dependents[dep].append(stage.name)

    heap: list[tuple[float, float, str]] = []
    for stage in coerced:
        if in_degree[stage.name] == 0:
            priority = -(stage.fail_probability / stage.cost_seconds)
            heapq.heappush(heap, (priority, stage.cost_seconds, stage.name))

    ordered: list[CiStage] = []
    while heap:
        _, _, name = heapq.heappop(heap)
        ordered.append(by_name[name])
        for child_name in dependents[name]:
            in_degree[child_name] -= 1
            if in_degree[child_name] == 0:
                child = by_name[child_name]
                priority = -(child.fail_probability / child.cost_seconds)
                heapq.heappush(heap, (priority, child.cost_seconds, child.name))

    if len(ordered) != len(coerced):
        raise ValueError("Cycle detected in CI stage dependencies")

    expected_cost = _expected_sequence_cost(ordered)
    naive_cost = _expected_sequence_cost(coerced)
    savings = max(0.0, naive_cost - expected_cost)
    savings_pct = (savings / naive_cost * 100.0) if naive_cost > 0.0 else 0.0

    return CiGatePlan(
        ordered_stages=ordered,
        expected_cost_seconds=expected_cost,
        naive_cost_seconds=naive_cost,
        savings_seconds=savings,
        savings_pct=savings_pct,
        generated_script=_render_filter_ci_gate_script(ordered),
    )
