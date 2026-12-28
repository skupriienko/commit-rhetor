# commit-rhetor

[![CI](https://github.com/skupriienko/commit-rhetor/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/commit-rhetor/actions/workflows/ci.yml)
![Version](https://img.shields.io/badge/version-0.1.1-blue.svg)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![Zero Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen.svg)
![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg)
![License: Apache-2.0](https://img.shields.io/badge/License-Apache--2.0-green.svg)

> Stop shipping vague commit messages, bloated boilerplate, and slow CI stage orders: Hyle AST essence linter, Historia causal changelog synthesizer, Rhetor triad linter, and Smith's-rule CI gate solver.

## The Problem: Vague Commits, Boilerplate Bloat, and Slow CI Order

Vague commit messages hide why a change happened, boilerplate wrappers obscure core logic, and slow CI stages waste runner minutes before fast checks even fail. `commit-rhetor` measures AST boilerplate-to-essence ratio, synthesizes causal changelogs from diffs, scores Logos-Pathos-Ethos commit clarity, and orders CI stages by fail-fast cost.

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

## Quickstart

Run the verified end-to-end example:

```bash
python examples/quickstart.py
```

```python
from commit_rhetor import analyze_hyle_source, lint_rhetor_triad, solve_ci_gate_order

hyle = analyze_hyle_source(
    "def add(a: int, b: int) -> int:\n    return a + b\n", file_path="math_ops.py"
)
rhetor = lint_rhetor_triad(
    "Fix auth bypass because empty tokens skipped checks; verified by tests."
)
ci_plan = solve_ci_gate_order(
    [
        {"name": "ruff", "command": "ruff check .", "cost_seconds": 2.0, "fail_probability": 0.25},
        {"name": "pytest", "command": "pytest -q", "cost_seconds": 12.0, "fail_probability": 0.15},
    ]
)
```

## CLI & MCP Usage

```bash
commit-rhetor --help
commit-rhetor rhetor "Fix auth bypass because empty bearer tokens skipped validation; verified with unit tests."
```

Stdio MCP server (`protocolVersion: 2026-07-28`):

```json
{
  "mcpServers": {
    "commit-rhetor": {
      "command": "commit-rhetor-mcp",
      "args": []
    }
  }
}
```

## Competitive Comparison Matrix

| Capability | `commit-rhetor` | Conventional Commits | Generic CI Config |
| :--- | :--- | :--- | :--- |
| Runtime dependencies | `0` (pure stdlib) | Node/regex | Varies |
| Logos-Pathos-Ethos commit lint | Built-in | Prefix only | None |
| Hyle AST essence ratio | Built-in | None | None |
| Smith's-rule CI gate order | Built-in | None | Manual |

See [Architecture](docs/ARCHITECTURE.md) and [Competitive Research](docs/COMPETITIVE_RESEARCH.md).

## Technical Architecture & Specialist Reference

- **`engine.py` & `models.py`**:
  - `analyze_hyle_source` & `audit_hyle_ast` — Computes ceremonial-vs-essence AST node ratio (`hyle_ratio`).
  - `synthesize_historia_changelog` — Extracts causal arcs and architectural layers from unified diffs.
  - `lint_rhetor_triad` — Scores Logos (cause/mechanism), Pathos (impact), and Ethos (evidence/verification).
  - `solve_ci_gate_order` — Applies Smith's rule (`fail_probability / cost_seconds`) respecting stage dependencies.
- **`cli.py` & `mcp_server.py`**: 4 CLI subcommands (`hyle`, `historia`, `rhetor`, `ci-gate`) and stdio MCP server (`protocolVersion: 2026-07-28`).

See [`docs/spec.md`](docs/spec.md) for the full module and verification contract.

## When NOT to Use

Do not use `commit-rhetor` as an LLM commit-message generator or full static type checker; it is a deterministic structural linter and cost-model optimizer.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **Apache-2.0**. See [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).
