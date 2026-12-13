import random
from pathlib import Path
from math_gen.cli import build_problem_set, main
from math_gen.generators import generate_arithmetic_sequence, generate_linear_system, generate_quadratic


def test_quadratic_roots():
    rng = random.Random(42)
    for _ in range(50):
        p = generate_quadratic(rng)
        a, b, c = p.metadata["a"], p.metadata["b"], p.metadata["c"]
        assert a != 0 and all(a * r * r + b * r + c == 0 for r in p.metadata["roots"])


def test_linear_system():
    rng = random.Random(101)
    for _ in range(50):
        p = generate_linear_system(rng)
        a1, b1, c1, a2, b2, c2 = p.metadata["coeffs"]
        x0, y0 = p.metadata["solution"]
        assert a1 * b2 - a2 * b1 != 0
        assert a1 * x0 + b1 * y0 == c1 and a2 * x0 + b2 * y0 == c2


def test_arithmetic_sequence():
    rng = random.Random(7)
    for _ in range(50):
        p = generate_arithmetic_sequence(rng)
        a1, d, n = p.metadata["a1"], p.metadata["d"], p.metadata["n"]
        assert p.metadata["an"] == a1 + (n - 1) * d
        assert p.metadata["sn"] == n * (2 * a1 + (n - 1) * d) // 2


def test_seed_and_latex_cli(tmp_path: Path):
    s1 = build_problem_set("all", 6, 123)
    s2 = build_problem_set("all", 6, 123)
    assert [p.answer for p in s1] == [p.answer for p in s2]
    out = tmp_path / "worksheet.tex"
    assert main(["--topic", "quadratic", "--count", "3", "--seed", "9", "--format", "latex", "--solutions", "--output", str(out)]) == 0
    txt = out.read_text(encoding="utf-8")
    assert r"\documentclass[11pt]{article}" in txt and r"\Delta = b^2 - 4ac" in txt
