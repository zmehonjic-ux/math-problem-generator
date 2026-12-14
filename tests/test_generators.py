"""Each test checks the answers independently of the generator code."""

import math
import random

import pytest

from math_gen.generators import (
    generate_arithmetic_sequence,
    generate_linear_system,
    generate_quadratic,
)

ROUNDS = 300


@pytest.fixture
def rng() -> random.Random:
    return random.Random(2026)


def test_quadratic_roots_satisfy_the_equation(rng):
    for _ in range(ROUNDS):
        p = generate_quadratic(rng)
        a, b, c = p.metadata["a"], p.metadata["b"], p.metadata["c"]
        assert a > 0
        assert math.gcd(math.gcd(a, b), c) == 1  # no common factor to divide out
        for x in p.metadata["roots"]:
            assert a * x * x + b * x + c == 0  # exact check, the roots are Fractions


def test_quadratic_number_of_roots_matches_the_discriminant(rng):
    double_roots = 0
    for _ in range(ROUNDS * 10):
        p = generate_quadratic(rng)
        a, b, c = p.metadata["a"], p.metadata["b"], p.metadata["c"]
        d = b * b - 4 * a * c
        assert d >= 0 and math.isqrt(d) ** 2 == d  # rational roots only
        assert len(p.metadata["roots"]) == (1 if d == 0 else 2)
        if d == 0:
            double_roots += 1
            assert "double root" in p.steps_md[-1]
    assert double_roots > 0  # the D = 0 branch is really tested


def test_linear_system_solution_satisfies_both_equations(rng):
    for _ in range(ROUNDS):
        p = generate_linear_system(rng)
        a1, b1, c1, a2, b2, c2 = p.metadata["coeffs"]
        x, y = p.metadata["solution"]
        assert a1 > 0 and a2 > 0
        assert a1 * b2 - a2 * b1 != 0  # exactly one solution
        assert a1 * x + b1 * y == c1
        assert a2 * x + b2 * y == c2


def test_arithmetic_sequence_matches_the_terms_written_out(rng):
    for _ in range(ROUNDS):
        p = generate_arithmetic_sequence(rng)
        a1, d, n = p.metadata["a1"], p.metadata["d"], p.metadata["n"]
        terms = [a1 + k * d for k in range(n)]  # a1, a1 + d, a1 + 2d, ...
        assert p.metadata["an"] == terms[-1]
        assert p.metadata["sn"] == sum(terms)


@pytest.mark.parametrize(
    "generator", [generate_quadratic, generate_linear_system, generate_arithmetic_sequence]
)
def test_every_problem_has_steps_in_both_formats(rng, generator):
    for _ in range(20):
        p = generator(rng)
        assert len(p.steps_md) >= 2
        assert len(p.steps_md) == len(p.steps_latex)
        assert p.answer
