"""commit-rhetor public API."""

from __future__ import annotations

from .engine import (
    analyze_hyle_source,
    audit_hyle_ast,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)
from .license_guard import LicenseStatus, check_license_status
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

__all__ = [
    "CausalArc",
    "CiGatePlan",
    "CiStage",
    "HistoriaChangelogReport",
    "HyleAuditReport",
    "HyleFileReport",
    "HyleHotspot",
    "LicenseStatus",
    "RhetorTriadReport",
    "analyze_hyle_source",
    "audit_hyle_ast",
    "check_license_status",
    "lint_rhetor_triad",
    "solve_ci_gate_order",
    "synthesize_historia_changelog",
]

__version__ = "0.1.1"
