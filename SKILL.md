---
name: hyle-historia-commit-rhetor
description: OSS Apache-2.0 Hyle AST boilerplate-to-essence linter, Historia causal changelog synthesizer, Logos-Pathos-Ethos commit/ADR triad linter, and fail-fast CI gate cost solver.
---

# hyle-historia-commit-rhetor

Zero-dependency Python CLI and MCP (`2026-07-28`) toolkit for structural code essence, causal diff narratives, rhetorical rationale completeness, and optimal fail-fast CI ordering.

## CLI Usage

```bash
# Lint AST boilerplate-to-essence (Hyle vs Form) ratio
hyle-historia-commit-rhetor hyle src/ --max-ratio 0.60

# Synthesize causal architectural narrative changelog from unified diff
hyle-historia-commit-rhetor historia changes.diff --format markdown

# Lint commit/ADR for Logos-Pathos-Ethos triad completeness
hyle-historia-commit-rhetor rhetor commit_msg.txt --min-triad 0.60

# Solve fail-fast CI stage order and optionally emit filter_ci_gate.sh
hyle-historia-commit-rhetor ci-gate stages.json --emit-script

# Start MCP stdio JSON-RPC 2.0 server (protocol 2026-07-28)
hyle-historia-commit-rhetor-mcp
```

## Consolidated Capabilities

1. **Hyle (`#240`)**: Separates substantive domain logic (Form) from ceremonial boilerplate (Hyle) via Python `ast`.
2. **Historia-Changelog (`#247`)**: Extracts architectural layers, symbol deltas, and cause-mechanism-effect chains from diffs.
3. **Logos-Pathos-Ethos (`#233`)**: Scores technical rationale (Logos), stakeholder impact (Pathos), and verification grounding (Ethos).
4. **Filter CI Gate (`#221`)**: Solves DAG-constrained fail-fast CI ordering maximizing `fail_probability / cost_seconds` and emits `filter_ci_gate.sh`.

## MCP Tools (`2026-07-28`)

- `lint_hyle_ast`: Audit Python file or directory for boilerplate-to-essence ratio.
- `synthesize_historia_changelog`: Build causal architectural changelog from unified diff text.
- `lint_rhetor_triad`: Evaluate Logos, Pathos, and Ethos completeness in commit/ADR text.
- `solve_ci_gate_order`: Compute optimal fail-fast CI stage sequence and expected cost savings.
- `check_license_status`: Inspect OSS Apache-2.0 license status.
