"""Typed data models for hyle-historia-commit-rhetor."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class HyleHotspot:
    """A function or method with elevated ceremonial boilerplate ratio."""

    file_path: str
    symbol: str
    line: int
    ceremonial_nodes: int
    essence_nodes: int
    hyle_ratio: float
    reason: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize hotspot to a dictionary."""
        return {
            "file_path": self.file_path,
            "symbol": self.symbol,
            "line": self.line,
            "ceremonial_nodes": self.ceremonial_nodes,
            "essence_nodes": self.essence_nodes,
            "hyle_ratio": round(self.hyle_ratio, 4),
            "reason": self.reason,
        }


@dataclass(frozen=True)
class HyleFileReport:
    """Hyle matter-vs-form AST analysis for a single Python file."""

    file_path: str
    ceremonial_nodes: int
    essence_nodes: int
    hyle_ratio: float
    verdict: str
    hotspots: list[HyleHotspot] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize file report to a dictionary."""
        return {
            "file_path": self.file_path,
            "ceremonial_nodes": self.ceremonial_nodes,
            "essence_nodes": self.essence_nodes,
            "hyle_ratio": round(self.hyle_ratio, 4),
            "verdict": self.verdict,
            "hotspots": [h.to_dict() for h in self.hotspots],
        }


@dataclass(frozen=True)
class HyleAuditReport:
    """Aggregate Hyle AST boilerplate-to-essence audit report."""

    target: str
    files_scanned: int
    total_ceremonial_nodes: int
    total_essence_nodes: int
    hyle_ratio: float
    max_ratio: float
    passed: bool
    verdict: str
    files: list[HyleFileReport] = field(default_factory=list)
    recommendations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize aggregate report to a dictionary."""
        return {
            "target": self.target,
            "files_scanned": self.files_scanned,
            "total_ceremonial_nodes": self.total_ceremonial_nodes,
            "total_essence_nodes": self.total_essence_nodes,
            "hyle_ratio": round(self.hyle_ratio, 4),
            "max_ratio": round(self.max_ratio, 4),
            "passed": self.passed,
            "verdict": self.verdict,
            "files": [f.to_dict() for f in self.files],
            "recommendations": list(self.recommendations),
        }


@dataclass(frozen=True)
class CausalArc:
    """A single cause -> mechanism -> effect architectural narrative arc."""

    cause: str
    mechanism: str
    effect: str
    files: list[str]
    symbols: list[str]

    def to_dict(self) -> dict[str, Any]:
        """Serialize causal arc to a dictionary."""
        return {
            "cause": self.cause,
            "mechanism": self.mechanism,
            "effect": self.effect,
            "files": list(self.files),
            "symbols": list(self.symbols),
        }


@dataclass(frozen=True)
class HistoriaChangelogReport:
    """Causal architectural narrative changelog synthesized from unified diffs."""

    headline: str
    files_changed: int
    insertions: int
    deletions: int
    layers_touched: list[str]
    causal_arcs: list[CausalArc]
    sections: dict[str, list[str]]
    markdown: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize changelog report to a dictionary."""
        return {
            "headline": self.headline,
            "files_changed": self.files_changed,
            "insertions": self.insertions,
            "deletions": self.deletions,
            "layers_touched": list(self.layers_touched),
            "causal_arcs": [arc.to_dict() for arc in self.causal_arcs],
            "sections": {k: list(v) for k, v in self.sections.items()},
            "markdown": self.markdown,
        }


@dataclass(frozen=True)
class RhetorTriadReport:
    """Logos-Pathos-Ethos completeness audit for commit messages or ADRs."""

    logos_score: float
    pathos_score: float
    ethos_score: float
    triad_score: float
    min_triad: float
    passed: bool
    missing_pillars: list[str]
    matched_signals: dict[str, list[str]]
    prompts: list[str]

    def to_dict(self) -> dict[str, Any]:
        """Serialize triad report to a dictionary."""
        return {
            "logos_score": round(self.logos_score, 4),
            "pathos_score": round(self.pathos_score, 4),
            "ethos_score": round(self.ethos_score, 4),
            "triad_score": round(self.triad_score, 4),
            "min_triad": round(self.min_triad, 4),
            "passed": self.passed,
            "missing_pillars": list(self.missing_pillars),
            "matched_signals": {k: list(v) for k, v in self.matched_signals.items()},
            "prompts": list(self.prompts),
        }


@dataclass(frozen=True)
class CiStage:
    """A single CI pipeline stage with cost, failure probability, and DAG dependencies."""

    name: str
    command: str
    cost_seconds: float
    fail_probability: float
    depends_on: tuple[str, ...] = ()

    def to_dict(self) -> dict[str, Any]:
        """Serialize stage to a dictionary."""
        return {
            "name": self.name,
            "command": self.command,
            "cost_seconds": round(self.cost_seconds, 4),
            "fail_probability": round(self.fail_probability, 4),
            "depends_on": list(self.depends_on),
        }


@dataclass(frozen=True)
class CiGatePlan:
    """Optimal fail-fast CI stage schedule and generated filter_ci_gate.sh script."""

    ordered_stages: list[CiStage]
    expected_cost_seconds: float
    naive_cost_seconds: float
    savings_seconds: float
    savings_pct: float
    generated_script: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize CI gate plan to a dictionary."""
        return {
            "ordered_stages": [s.to_dict() for s in self.ordered_stages],
            "expected_cost_seconds": round(self.expected_cost_seconds, 4),
            "naive_cost_seconds": round(self.naive_cost_seconds, 4),
            "savings_seconds": round(self.savings_seconds, 4),
            "savings_pct": round(self.savings_pct, 2),
            "generated_script": self.generated_script,
        }
