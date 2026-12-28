# `commit-rhetor` Architecture (`v0.1.1`)

`commit-rhetor` is a zero-dependency Python `3.11+` toolkit addressing three linked software-delivery bottlenecks: **opaque commit messages**, **boilerplate-heavy source files**, and **suboptimal CI stage ordering**. It combines the **Hyle AST essence linter** (`analyze_hyle_source`), the **Rhetor triad linter** (`lint_rhetor_triad`), the **Historia causal changelog synthesizer**, and **Smith's-rule CI gate ordering** (`solve_ci_gate_order`), exposed via CLI (`commit-rhetor`), Python API, and `MCP 2026-07-28` `stdio` server (`commit-rhetor-mcp`).

## 1. Unified Delivery-Quality Pipeline

```text
  Source File (.py)  |  Commit Message Text  |  CI Stage Specs (cost, fail_probability)
        |                     |                         |
        v                     v                         v
  analyze_hyle_source()  lint_rhetor_triad()    solve_ci_gate_order()
  (AST boilerplate vs    (Logos / Pathos /      (Smith's rule: minimize
   essence ratio)         Ethos clarity score)   expected fail-fast cost)
        |                     |                         |
        +---------------------+-------------------------+
                              |
                              v
                  Historia Causal Changelog Synthesizer
                              |
                              v
  commit-rhetor CLI  |  Python API  |  commit-rhetor-mcp (MCP 2026-07-28)
```

## 2. Core Components & Real API Surface

| Surface | Symbol / Command | Purpose | Invariant |
| :--- | :--- | :--- | :--- |
| **Hyle AST Linter** | `commit_rhetor.analyze_hyle_source(source, file_path)` | Measures AST boilerplate-to-essence ratio | Deterministic AST walk |
| **Rhetor Triad** | `commit_rhetor.lint_rhetor_triad(message)` | Scores Logos (cause), Pathos (impact), Ethos (verification) | Rejects vague `"fix stuff"` commits |
| **CI Gate Solver** | `commit_rhetor.solve_ci_gate_order(stages)` | Orders stages by Smith's rule (`fail_prob / cost_seconds`) | Minimizes expected CI wait time |
| **Historia Engine** | Causal changelog synthesizer | Summarizes diffs into causal release notes | Traceable to commit intent |
| **CLI Binary** | `commit-rhetor rhetor "..."` | Pre-commit / PR commit clarity gate | Zero runtime dependencies |
| **MCP Server** | `commit-rhetor-mcp` (`stdio`) | Exposes checks over `MCP 2026-07-28` | Local-only zero-egress |

## 3. Mathematical Basis: Smith's Rule for CI Stage Ordering

For independent CI stages $i$ with runtime cost $c_i > 0$ (`cost_seconds`) and failure probability $p_i \in (0, 1]$ (`fail_probability`), **Smith's rule** proves that sorting stages in descending order of $p_i / c_i$ minimizes expected total execution time before the first failure terminates the pipeline. Running fast, high-signal checks (`ruff`, `cost=2s, p=0.25 -> 0.125`) ahead of slower suites (`pytest`, `cost=12s, p=0.15 -> 0.0125`) eliminates wasted runner minutes deterministically.

## 4. AIAG-VDA FMEA Controls

| Failure Mode | Potential Effect | Severity | Detection / Control | Mitigation |
| :--- | :--- | :-: | :--- | :--- |
| Vague commit message (`"fix bug"`) | Lost root-cause history | Medium | `lint_rhetor_triad()` missing Logos/Ethos | Block commit or warn in PR |
| Slow CI stage run before fast linter | Wasted runner minutes | Medium | `solve_ci_gate_order()` Smith's rule | Reorder by `p_i / c_i` desc |
| Zero or negative stage `cost_seconds` | Division-by-zero in ratio | High | Input validation in solver | Fail loudly on invalid cost |
| Syntax error in Python source input | Crash in `analyze_hyle_source()` | Medium | Safe `ast.parse()` handling | Return structured diagnostic |
| Excessive wrapper boilerplate | Obscured core logic in review | Low | Hyle essence ratio threshold | Highlight bloated modules |
| Non-deterministic CI ordering | Unstable workflow diffs | Low | Deterministic tie-breaking | Stable sort by stage name |
| External leakage of private diffs | Confidential code exposure | High | 100% local offline execution | Zero network egress |
| Missing `git-cliff` / Node toolchain | Broken developer hook | Low | Zero-dependency Python `3.11+` | Works bare without npm/Rust |

## 5. Design Trade-Offs

- **Why Rhetor triad alongside Conventional Commits?** Conventional Commits (`feat:`, `fix:`) validate *format*; `lint_rhetor_triad()` validates *semantic completeness* (why it broke, what changed, how it was verified).
- **Why Smith's rule instead of static YAML ordering?** Teams commonly append new jobs to the end of `.github/workflows/ci.yml`; computing $p_i / c_i$ empirically keeps fail-fast feedback optimal as suites evolve.
- **Why zero dependencies?** Drops directly into any Python `3.11+` pre-commit hook or `MCP` agent harness without Node.js (`commitlint`) or Rust (`git-cliff`).

## 6. Operational Checklist

- Run `python examples/quickstart.py` to verify all three core APIs after installation.
- Enforce `commit-rhetor rhetor` on squash-merge PR titles and descriptions in CI.
- Supply empirical `fail_probability` and `cost_seconds` estimates from recent CI logs to `solve_ci_gate_order()`.
- Use `analyze_hyle_source()` periodically to identify overly ceremonial wrapper modules.
- Keep `commit-rhetor-mcp` strictly on local `stdio` transport.
- Pair `commit-rhetor` with `git-cliff` or `semantic-release` if automated tag/release publishing is also needed.
- Never commit private repository diffs or secrets into example fixtures.
- Re-check `lint_rhetor_triad()` thresholds if your team uses non-English commit messages.

## 7. Packaging & Layout

- `pyproject.toml`: Python `>= 3.11` package configuration (`dependencies = []`) and `commit-rhetor` / `commit-rhetor-mcp` entrypoints.
- `examples/quickstart.py`: Runnable end-to-end example covering Hyle, Rhetor, and Smith's rule.
- `tests/`: Automated unit and integration test suite.

## 8. Related Documentation

- [README.md](../README.md) — Quickstart, CLI, Python API, and MCP config.
- [COMPETITIVE_RESEARCH.md](COMPETITIVE_RESEARCH.md) — Comparison vs `commitlint`, `git-cliff`, `semantic-release`, and Conventional Commits toolchains.

## 9. Extension Boundaries

- Do **not** expand `commit-rhetor` into a full registry publishing orchestrator; use `semantic-release` for npm/PyPI/Docker publishing.
- Do **not** assume independent failure probabilities when stages have hard build dependencies (e.g., compile must precede test).
- Preserve zero third-party runtime dependencies in `pyproject.toml`.
- Keep all CLI and MCP outputs deterministic for identical inputs.
- Maintain `MCP 2026-07-28` framing inside `commit-rhetor-mcp`.
- Never introduce network calls or hidden telemetry.
- Ensure `solve_ci_gate_order()` validates positive `cost_seconds` and bounded probabilities `[0, 1]`.
- Keep cold startup latency fast for synchronous local git hooks.
- Document any future rhetorical heuristics explicitly alongside unit fixtures.
- Verify all unit tests pass before tagging releases.
- Note that Conventional Commits prefix checks remain complementary to Logos/Pathos/Ethos scoring.
- Archive empirical CI timing updates periodically so Smith's rule ordering stays calibrated.

## Additional Verification Notes

- Confirm `analyze_hyle_source()` handles empty files, docstrings, and type annotations cleanly.
- Confirm `lint_rhetor_triad()` rejects one-word commit messages (`"fix"`, `"wip"`).
- Confirm `solve_ci_gate_order()` preserves stable ordering on equal `p_i / c_i` ratios.
- Confirm `commit-rhetor-mcp` responds cleanly over `stdio` JSON-RPC 2.0.
- Keep `examples/quickstart.py` passing on every Python `3.11+` release.
- Maintain zero third-party runtime dependencies in `pyproject.toml`.
- Keep all CLI exit codes deterministic for CI/CD integration.
- Document any future non-Python AST parsers explicitly before adding.
- Re-check regex/keyword lists in `lint_rhetor_triad()` for false positives quarterly.
- Verify Historia causal changelog formatting stays readable in Markdown.
- Preserve strict Apache-2.0 licensing across source and documentation.
- Confirm zero telemetry or network sockets are opened at runtime.
- Keep cold startup latency fast for local git hooks.
- Archive sample CI timing configs right beside integration tests.
- Re-verify `README.md` examples whenever modifying CLI flags.
- Treat any invalid `cost_seconds <= 0` input as a fail-closed error.
- Keep tests independent of wall-clock timing or external git remotes.
