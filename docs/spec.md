# Technical Specification — `commit-rhetor` (`v0.1.1`)

## 1. Purpose & Scope
`commit-rhetor` (formerly `hyle-historia-commit-rhetor`) is a zero-dependency Python repository-hygiene and CI optimization toolkit combining AST boilerplate-to-essence linting (`hyle`), causal changelog synthesis from unified diffs (`historia`), Logos-Pathos-Ethos commit/ADR rhetoric linting (`rhetor`), and Smith's-rule fail-fast CI stage ordering (`ci-gate`).

## 2. Package Layout
- `src/commit_rhetor/__init__.py` — Public API exports (`__version__ = "0.1.1"`).
- `src/commit_rhetor/engine.py` — Core engines:
  - `analyze_hyle_source`, `audit_hyle_ast`
  - `synthesize_historia_changelog`
  - `lint_rhetor_triad`
  - `solve_ci_gate_order`
- `src/commit_rhetor/models.py` — Dataclasses (`HyleHotspot`, `HyleFileReport`, `HyleAuditReport`, `CausalArc`, `HistoriaChangelogReport`, `RhetorTriadReport`, `CiStage`, `CiGatePlan`).
- `src/commit_rhetor/cli.py` — CLI entrypoint (`commit-rhetor`) with subcommands: `hyle`, `historia`, `rhetor`, `ci-gate`.
- `src/commit_rhetor/mcp_server.py` — Stdio JSON-RPC 2.0 MCP server (`commit-rhetor-mcp`, `protocolVersion: "2026-07-28"`).
- `src/commit_rhetor/license_guard.py` — `LicenseStatus`, `check_license_status`.

## 3. Verification Contract
- Unit, integration, property, fuzz, and mutation tests in `tests/` (`pytest -q`).
- Runnable end-to-end verification in `examples/quickstart.py`.
