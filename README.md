# hyle-historia-commit-rhetor

[![CI](https://github.com/skupriienko/hyle-historia-commit-rhetor/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/hyle-historia-commit-rhetor/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-brightgreen.svg) ![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-purple.svg) ![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-green.svg) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-teal.svg)](https://skupriienko.github.io/#ai-lab)

Hyle AST boilerplate-to-essence linter, Historia causal changelog synthesizer, Logos-Pathos-Ethos commit/ADR rhetor linter, and fail-fast CI gate cost solver.

## Why It Exists

Codebases accumulate boilerplate, unreadable changelogs, unpersuasive ADRs, and poorly ordered CI pipelines. `hyle-historia-commit-rhetor` brings classical rhetoric and causal synthesis to software engineering hygiene.

## First-Principles Architecture

- **Hyle AST Boilerplate Linter (`engine.py`)**: Inspects Python ASTs (`analyze_hyle_source`, `audit_hyle_ast`) to measure signal-to-boilerplate density (`HyleAuditReport`).
- **Historia Causal Changelog Synthesizer**: Groups commits into narrative `CausalArc` summaries (`synthesize_historia_changelog`).
- **Rhetor Triad Linter**: Evaluates commits and ADRs across Logos (evidence), Pathos (impact), and Ethos (ownership) (`lint_rhetor_triad`).
- **Fail-Fast CI Gate Cost Solver**: Orders `CiStage` pipelines (`solve_ci_gate_order`) by failure probability divided by duration to minimize expected CI cost.

## Installation

```bash
pip install "git+https://github.com/skupriienko/hyle-historia-commit-rhetor.git"
```

## CLI Quickstart

Available subcommands: `ci-gate`, `historia`, `hyle`, `rhetor`

```bash
hyle-historia-commit-rhetor --help
hyle-historia-commit-rhetor hyle --help
```

## Python API Quickstart

```python
from hyle_historia_commit_rhetor import analyze_hyle_source, lint_rhetor_triad

rhetor = lint_rhetor_triad("fix(cache): bound LRU size to 1024 to prevent OOM under burst load")
print(rhetor)
```

## MCP Server Configuration

Expose this toolkit over stdio JSON-RPC 2.0 (`MCP 2026-07-28`) via `hyle-historia-commit-rhetor-mcp`.

Available MCP tools: `lint_hyle_ast`, `synthesize_historia_changelog`, `lint_rhetor_triad`, `solve_ci_gate_order`, `check_license_status`

```json
{
  "mcpServers": {
    "hyle-historia-commit-rhetor": {
      "command": "hyle-historia-commit-rhetor-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under the **Apache-2.0** License. See [LICENSE](LICENSE) for full details.
