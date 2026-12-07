"""Property, mutation, and fuzz tests for hyle-historia-commit-rhetor."""

from __future__ import annotations

import random

from hyle_historia_commit_rhetor import (
    CiStage,
    analyze_hyle_source,
    lint_rhetor_triad,
    solve_ci_gate_order,
    synthesize_historia_changelog,
)


def test_property_hyle_ratio_bounded_in_unit_interval() -> None:
    rng = random.Random(42)
    snippets = [
        "",
        "pass\n",
        "x = 1\ny = 2\n",
        "def f(a):\n    return a + 1 if a > 0 else 0\n",
        "class C:\n    def m(self):\n        pass\n",
    ]
    for _ in range(25):
        code = "\n".join(rng.choices(snippets, k=rng.randint(1, 6)))
        rep = analyze_hyle_source(code)
        assert 0.0 <= rep.hyle_ratio <= 1.0


def test_property_smith_rule_never_worse_than_input_order_when_unconstrained() -> None:
    rng = random.Random(99)
    for _ in range(20):
        stages = [
            CiStage(
                name=f"s{i}",
                command=f"echo {i}",
                cost_seconds=rng.uniform(1.0, 50.0),
                fail_probability=rng.uniform(0.0, 0.9),
            )
            for i in range(5)
        ]
        plan = solve_ci_gate_order(stages)
        assert plan.expected_cost_seconds <= plan.naive_cost_seconds + 1e-9


def test_mutation_removing_ethos_fails_rhetor_gate() -> None:
    full_msg = (
        "Because latency spiked due to lock contention, we switched to lock-free queues "
        "to reduce operator timeout risk and user friction. Verified with pytest and mypy exit 0."
    )
    mutated_msg = (
        "Because latency spiked due to lock contention, we switched to lock-free queues "
        "to reduce operator timeout risk and user friction."
    )
    assert lint_rhetor_triad(full_msg, min_triad=0.45).passed is True
    mutated = lint_rhetor_triad(mutated_msg, min_triad=0.45)
    assert mutated.passed is False
    assert "Ethos" in mutated.missing_pillars


def test_mutation_adding_ceremony_increases_hyle_ratio() -> None:
    base = "def calc(x: int) -> int:\n    return (x * 3 + 7) if x > 0 else 0\n"
    mutated = base + "\n" + "\n".join(
        f"def stub_{i}():\n    pass\n    return None\n" for i in range(6)
    )
    assert analyze_hyle_source(mutated).hyle_ratio > analyze_hyle_source(base).hyle_ratio


def test_fuzz_historia_and_hyle_handle_arbitrary_inputs() -> None:
    rng = random.Random(1234)
    alphabet = "abcdefghijklmnopqrstuvwxyz0123456789+-/@ \n\t:#_"
    for _ in range(30):
        fuzz_text = "".join(rng.choices(alphabet, k=rng.randint(0, 300)))
        hist = synthesize_historia_changelog(fuzz_text)
        assert hist.files_changed >= 0
        assert isinstance(hist.markdown, str)
        rep = analyze_hyle_source(fuzz_text)
        assert 0.0 <= rep.hyle_ratio <= 1.0
        triad = lint_rhetor_triad(fuzz_text)
        assert 0.0 <= triad.triad_score <= 1.0
