# hyle-historia-commit-rhetor

Zero-dependency Python CLI and MCP (`2026-07-28`) server unifying four BWI architectural & engineering quality tools under Apache-2.0:

1. **Hyle (`#240`)**: Matter-vs-form ceremonial boilerplate-to-essence AST ratio linter for Python modules.
2. **Historia-Changelog (`#247`)**: Causal architectural narrative changelog synthesizer from unified git diffs.
3. **Logos-Pathos-Ethos (`#233`)**: Aristotelian rationale triad completeness linter for commits, PRs, and ADRs.
4. **Filter CI Gate (`#221`)**: DAG-aware fail-fast CI stage cost ordering solver and `filter_ci_gate.sh` generator.

## Quick Start

```bash
# 1. Lint Python AST boilerplate-to-essence ratio
PYTHONPATH=src python -m hyle_historia_commit_rhetor.cli hyle src/

# 2. Synthesize causal architectural changelog from a unified diff
PYTHONPATH=src python -m hyle_historia_commit_rhetor.cli historia changes.diff

# 3. Lint commit/ADR rationale triad (Logos, Pathos, Ethos)
PYTHONPATH=src python -m hyle_historia_commit_rhetor.cli rhetor commit_msg.txt

# 4. Solve fail-fast CI stage order & emit filter_ci_gate.sh
PYTHONPATH=src python -m hyle_historia_commit_rhetor.cli ci-gate stages.json --emit-script

# 5. Start MCP stdio JSON-RPC 2.0 server (2026-07-28)
PYTHONPATH=src python -m hyle_historia_commit_rhetor.mcp_server
```

## MCP Tools (`2026-07-28`)

- `lint_hyle_ast`: Compute ceremonial boilerplate-to-essence AST ratio and hotspot diagnostics.
- `synthesize_historia_changelog`: Synthesize a causal architectural narrative changelog from a unified diff.
- `lint_rhetor_triad`: Score Logos, Pathos, and Ethos completeness in commit/ADR text.
- `solve_ci_gate_order`: Solve optimal fail-fast CI stage execution order with DAG constraints.
- `check_license_status`: Inspect OSS Apache-2.0 license status.

## License

Apache-2.0 — see [LICENSE](LICENSE) and [NOTICE](NOTICE).
