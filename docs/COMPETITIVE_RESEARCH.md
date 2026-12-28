# Competitive Research: `commit-rhetor` vs Commit Linters & Changelog Engines (2025–2026)

## Executive Summary

`commit-rhetor` (`v0.1.1`) is a zero-dependency Python `3.11+` toolkit uniting **Hyle AST boilerplate-to-essence linting**, **Rhetor triad commit clarity scoring** (Logos / Pathos / Ethos), **Historia causal changelog synthesis**, and **Smith's-rule CI gate ordering** (`solve_ci_gate_order`), exposed via CLI, Python API, and `MCP 2026-07-28` `stdio` server (`commit-rhetor-mcp`).

Standard Git release pipelines rely on **Conventional Commits** enforced by **`commitlint`**, changelog rendering via **`git-cliff`**, and SemVer tagging/publishing via **`semantic-release`**. While those tools excel at **syntactic format compliance and automated publishing**, they accept vacuous commits like `fix: stuff` without checking whether the message states *why* the bug occurred or *how* it was verified—and none optimize CI stage order mathematically via Smith's rule.

## Key Research Findings (2025–2026)

1. **Conventional Commits standardize machine-parseable syntax, not semantic clarity:** The `<type>(<scope>): <description>` spec enables automated SemVer bumps (`feat`, `fix`, `!` breaking changes), yet cannot detect empty rationale or missing verification evidence — [Conventional Commits](https://www.conventionalcommits.org/).
2. **`commitlint` + Squash-Merge PR linting catch format violations:** Teams pair local Husky hooks with remote GitHub Actions PR-title linting because squash merges collapse messy branch histories into the PR title/description — [ReleasePad](https://releasepad.io/), [Deployment.to](https://deployment.to/).
3. **`git-cliff` leads customizable Rust changelog generation:** Written in Rust with Jinja2-style `cliff.toml` templates, `git-cliff` groups Conventional Commits rapidly inside local CLIs and CI actions — [git-cliff](https://git-cliff.org/).
4. **`semantic-release` automates end-to-end version bumping and publishing:** Computes next SemVer version, updates manifests, tags Git, and publishes artifacts to npm/PyPI/Docker on merge to `main` — [Usenotra](https://usenotra.com/).
5. **Smith's rule optimizes fail-fast CI pipelines:** Sorting independent verification stages by descending `fail_probability / cost_seconds` provably minimizes expected time-to-first-failure without guesswork.
6. **AST essence ratio highlights ceremonial boilerplate:** Measuring structural complexity vs wrapper overhead helps reviewers focus attention on high-signal logic rather than redundant scaffolding.

## Named Competitor Profiles

### `commitlint` (`conventional-changelog/commitlint`)
The dominant Node.js linter enforcing Conventional Commits syntax via `@commitlint/config-conventional` and Husky hooks. Strictly superior for standardized prefix/scope enforcement across JS/TS monorepos, though blind to Logos/Pathos/Ethos semantic quality and requires a Node toolchain.

### `git-cliff` (`orhun/git-cliff`)
A blazing-fast Rust changelog generator transforming Git commit logs into customizable `CHANGELOG.md` files via `cliff.toml`. Ideal for formatted release notes built directly from Conventional Commit prefixes, without AST boilerplate auditing or CI stage ordering.

### `semantic-release` (`semantic-release/semantic-release`)
A mature Node.js CI orchestrator that computes SemVer bumps from commit history, creates Git tags/releases, and publishes packages to npm, PyPI, or container registries. Far broader release automation than `commit-rhetor`, which focuses purely on commit clarity, essence ratios, and fail-fast CI ordering.

### `Conventional Commits` Specification
The open specification underpinning `commitlint`, `git-cliff`, and `semantic-release`. Defines structured headers (`feat`, `fix`, `BREAKING CHANGE`) rather than rhetorical completeness or causal reasoning checks.

## 10-Dimension Competitive Comparison Matrix

| Dimension | `commit-rhetor` (`v0.1.1`) | `commitlint` | `git-cliff` | `semantic-release` |
| :--- | :--- | :--- | :--- | :--- |
| **1. Primary Focus** | Clarity, AST essence, CI order | Commit syntax linting | Changelog rendering | SemVer & publishing |
| **2. Runtime Dependencies** | **0 (Python `3.11+` stdlib)** | Node.js / npm | Rust binary | Node.js / npm |
| **3. Logos/Pathos/Ethos Scoring** | **Yes** (`lint_rhetor_triad`) | No | No | No |
| **4. Conventional Commit Syntax** | Complementary | **Yes** (canonical) | Parses syntax | Parses syntax |
| **5. AST Boilerplate Ratio (`Hyle`)** | **Yes** (`analyze_hyle_source`) | No | No | No |
| **6. Smith's-Rule CI Stage Order** | **Yes** (`solve_ci_gate_order`) | No | No | No |
| **7. Automated `CHANGELOG.md`** | Causal synthesis (`Historia`) | No | **Yes** (`cliff.toml`) | Via plugin |
| **8. Registry Publishing (PyPI/npm)** | No | No | No | **Yes** (built-in) |
| **9. Native `stdio` MCP Server** | **Yes** (`MCP 2026-07-28`) | No | No | No |
| **10. Pre-Commit Zero-Node Speed** | **Yes** | Requires Node | **Yes** (Rust) | CI-only |

## When Competitors Are Strictly Superior

Choose an established release tool instead of `commit-rhetor` when your primary goal matches its lane:

- **Enforcing `<type>(<scope>): <subject>` prefix syntax across JS/TS teams:** Choose **`commitlint`**.
- **Generating richly templated `CHANGELOG.md` files from large Git histories:** Choose **`git-cliff`**.
- **Automating SemVer bumps, Git tags, GitHub Releases, and npm/PyPI publishing:** Choose **`semantic-release`**.

## Verified Primary Sources

1. Conventional Commits Specification — `https://www.conventionalcommits.org/`
2. `git-cliff` Changelog Generator — `https://git-cliff.org/`
3. ReleasePad PR Title Linting — `https://releasepad.io/`
4. Deployment.to Automated Release Pipelines — `https://deployment.to/`
5. Kompozy `git-cliff` Workflow Guide — `https://kompozy.io/`
6. Usenotra `semantic-release` Patterns — `https://usenotra.com/`

## Detailed Evaluation Rubric

| Axis | `commit-rhetor` | `commitlint` | `git-cliff` | `semantic-release` |
| :--- | :--- | :--- | :--- | :--- |
| **Semantic Commit Quality** | **Yes (triad check)** | Syntax only | None | None |
| **Fail-Fast CI Optimization** | **Smith's rule** | None | None | None |
| **Zero-Install Python Fit** | **Native (0 deps)** | Needs Node | Needs binary | Needs Node |
| **Agent / MCP Ergonomics** | **Native (`commit-rhetor-mcp`)** | None | None | None |
| **Tag & Artifact Publishing** | Out of scope | Out of scope | Out of scope | **Built-in** |
| **Zero-Egress Offline** | **Yes** | Yes | Yes | No (pushes tags) |

## Complementary Release Pipeline

1. **Format Check (`commitlint`):** Validates Conventional Commit prefix syntax on PR titles and local commits.
2. **Semantic & CI Gate (`commit-rhetor`):** Verifies Logos/Pathos/Ethos clarity (`lint_rhetor_triad`), audits Python boilerplate (`analyze_hyle_source`), and orders independent CI jobs by Smith's rule (`solve_ci_gate_order`).
3. **Changelog (`git-cliff`):** Renders grouped release notes from merged history.
4. **Publish (`semantic-release`):** Computes next SemVer version, tags Git, and publishes artifacts.

## Risk & Limitation Summary

- **Independent stage assumption:** Smith's rule assumes CI stages can run independently; stages with hard build dependencies must stay topologically ordered.
- **No registry publishing:** Intentionally omits Git tagging, PyPI/npm uploads, and release creation.
- **Heuristic clarity scoring:** `lint_rhetor_triad()` checks structural presence of cause, impact, and verification cues rather than factual correctness of the patch.

## Frequently Asked Questions

- **Does `commit-rhetor` replace `commitlint`?** No—use `commitlint` for strict `<type>(<scope>):` syntax and `commit-rhetor` for semantic clarity and CI stage ordering.
- **Why does Smith's rule work?** Sorting independent jobs by descending `fail_probability / cost_seconds` provably minimizes expected time before the first failure.
- **Does it require Node.js or Rust?** No—pure Python `3.11+` stdlib with zero runtime dependencies.
- **Is `commit-rhetor-mcp` local-only?** Yes—strictly `stdio` JSON-RPC 2.0 (`MCP 2026-07-28`) with zero external egress.

## Sign-Off Criteria

- Confirm `python examples/quickstart.py` passes cleanly.
- Confirm `solve_ci_gate_order()` sorts higher `fail_probability / cost_seconds` stages first.
- Confirm zero third-party runtime dependencies in `pyproject.toml`.
- Confirm all cited URLs remain accurate each release cycle.
- Re-run `pytest -q --repos commit-rhetor` after any doc edit.
- Confirm zero private repository diffs appear in fixtures.

## Additional Delivery Notes

- Apply `lint_rhetor_triad()` to squash-merge PR descriptions so final `main` history preserves causal rationale.
- Recompute CI stage `fail_probability` and `cost_seconds` quarterly from workflow run logs.
- Use `analyze_hyle_source()` during refactoring sprints to spot low-essence wrapper bloat.
- Keep `commit-rhetor` pinned inside pre-commit configs for reproducible team checks.
- Combine with `git-cliff` when customers expect categorized Markdown release notes.
- Preserve deterministic tie-breaking inside `solve_ci_gate_order()`.
- Never skip verification cues (`Ethos`) on security-relevant bug fixes.
- Test edge cases (zero `cost_seconds`, empty commit message) in unit tests.
- Document any future non-Python AST support before expanding `Hyle`.
- Maintain strict local-first, zero-egress execution posture.
- Verify `commit-rhetor-mcp` schemas stay synced with Python API signatures.
- Check Python `3.11+` compatibility on every minor release.

## Review & Benchmarking Checklist

- Re-run `python examples/quickstart.py` before tagging new releases.
- Benchmark `solve_ci_gate_order()` on representative 10-stage CI pipelines.
- Audit `lint_rhetor_triad()` false-positive rates against real squash-merge PR titles.
- Confirm `commitlint` and `commit-rhetor` compose cleanly in dual-gate hooks.
- Confirm `git-cliff` consumes commits validated by `commit-rhetor` without conflict.
- Keep all cited URLs (`conventionalcommits.org`, `git-cliff.org`) current.
- Re-run `pytest -q --repos commit-rhetor` after doc updates.
- Verify zero Node.js or Rust toolchain requirements for pure-Python usage.
- Keep `commit-rhetor-mcp` schemas aligned with Python API signatures.
- Confirm zero private repository diffs appear in committed fixtures.
- Track Python `3.11+` compatibility on every minor release.
- Maintain strict local-first, zero-egress execution posture.
- Document any breaking JSON schema changes clearly in release notes.
