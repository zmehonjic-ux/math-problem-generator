"""Problem generators.

Every generator starts from a known answer and builds the problem backwards,
so the answer is always exact and the tests can check it independently.
"""

import math
import random
from fractions import Fraction

from .formatting import frac_latex, frac_text, paren, sub, term
from .models import MathProblem


def generate_quadratic(rng: random.Random) -> MathProblem:
    """Quadratic equation ax² + bx + c = 0 with rational roots.

    The equation is (q1·x - p1)(q2·x - p2) = 0 multiplied out, so the roots
    are p1/q1 and p2/q2 and the discriminant is always a perfect square.
    """
    while True:
        q1, q2 = rng.choice([1, 1, 2, 3]), rng.choice([1, 1, 2, 3])
        p1, p2 = rng.randint(-9, 9), rng.randint(-9, 9)
        if math.gcd(p1, q1) != 1 or math.gcd(p2, q2) != 1:
            continue  # each root p/q must be in lowest terms
        a, b, c = q1 * q2, -(q1 * p2 + q2 * p1), p1 * p2
        if (b, c) != (0, 0) and math.gcd(math.gcd(a, b), c) == 1:
            break  # skip x² = 0 and equations with a common factor

    d = b * b - 4 * a * c
    s = math.isqrt(d)  # exact square root, because d is a perfect square
    x1, x2 = Fraction(-b - s, 2 * a), Fraction(-b + s, 2 * a)

    equation_md = f"{term(a, 'x²', first=True)}{term(b, 'x')}{term(c, '')} = 0"
    equation_tex = f"{term(a, 'x^2', first=True)}{term(b, 'x')}{term(c, '')} = 0"

    steps_md = [
        f"a = {a}, b = {b}, c = {c}",
        f"D = b² - 4ac = {paren(b)}² - 4·{a}·{paren(c)} = {b * b} - {paren(4 * a * c)} = {d}",
        f"x = (-b ± √D) / (2a) = ({-b} ± {s}) / {2 * a}",
    ]
    steps_tex = [
        rf"a = {a},\quad b = {b},\quad c = {c}",
        rf"D = b^2 - 4ac = {paren(b)}^2 - 4 \cdot {a} \cdot {paren(c)}"
        rf" = {b * b} - {paren(4 * a * c)} = {d}",
        rf"x_{{1,2}} = \frac{{-b \pm \sqrt{{D}}}}{{2a}} = \frac{{{-b} \pm {s}}}{{{2 * a}}}",
    ]

    if d == 0:
        answer = f"x = {frac_text(x1)}"
        steps_md.append(f"D = 0, so there is one double root: {answer}")
        steps_tex.append(rf"D = 0 \;\Rightarrow\; x = {frac_latex(x1)} \text{{ (double root)}}")
    else:
        answer = f"x₁ = {frac_text(x1)}, x₂ = {frac_text(x2)}"
        steps_md.append(
            f"x₁ = ({-b} - {s}) / {2 * a} = {frac_text(x1)}, "
            f"x₂ = ({-b} + {s}) / {2 * a} = {frac_text(x2)}"
        )
        steps_tex.append(rf"x_1 = {frac_latex(x1)},\quad x_2 = {frac_latex(x2)}")

    return MathProblem(
        topic="quadratic",
        prompt_md=f"Solve the equation: {equation_md}",
        prompt_latex=rf"Solve the equation \({equation_tex}\).",
        steps_md=steps_md,
        steps_latex=steps_tex,
        answer=answer,
        metadata={"a": a, "b": b, "c": c, "roots": sorted({x1, x2})},
    )


def generate_linear_system(rng: random.Random) -> MathProblem:
    """Two linear equations with one integer solution, solved by Cramer's rule."""
    x0, y0 = rng.randint(-8, 8), rng.randint(-8, 8)
    nonzero = [-4, -3, -2, -1, 1, 2, 3, 4]
    while True:
        # positive x-coefficients, so we never write equations like -4x - 3y = 16
        a1, a2 = rng.randint(1, 4), rng.randint(1, 4)
        b1, b2 = rng.choice(nonzero), rng.choice(nonzero)
        c1, c2 = a1 * x0 + b1 * y0, a2 * x0 + b2 * y0
        det = a1 * b2 - a2 * b1
        reduced = math.gcd(math.gcd(a1, b1), c1) == 1 and math.gcd(math.gcd(a2, b2), c2) == 1
        if det != 0 and reduced:
            break  # exactly one solution, and no equation has a common factor
    dx = c1 * b2 - c2 * b1
    dy = a1 * c2 - a2 * c1

    eq1 = f"{term(a1, 'x', first=True)}{term(b1, 'y')} = {c1}"
    eq2 = f"{term(a2, 'x', first=True)}{term(b2, 'y')} = {c2}"
    check1 = f"{paren(a1)}·{paren(x0)} + {paren(b1)}·{paren(y0)} = {c1}"
    check2 = f"{paren(a2)}·{paren(x0)} + {paren(b2)}·{paren(y0)} = {c2}"

    steps_md = [
        f"a₁ = {a1}, b₁ = {b1}, c₁ = {c1}; a₂ = {a2}, b₂ = {b2}, c₂ = {c2}",
        f"D = a₁b₂ - a₂b₁ = {paren(a1)}·{paren(b2)} - {paren(a2)}·{paren(b1)} = {det}",
        f"Dx = c₁b₂ - c₂b₁ = {paren(c1)}·{paren(b2)} - {paren(c2)}·{paren(b1)} = {dx}",
        f"Dy = a₁c₂ - a₂c₁ = {paren(a1)}·{paren(c2)} - {paren(a2)}·{paren(c1)} = {dy}",
        f"x = Dx / D = {dx} / {paren(det)} = {x0}, y = Dy / D = {dy} / {paren(det)} = {y0}",
        f"Check: {check1} and {check2}",
    ]
    steps_tex = [
        rf"a_1 = {a1},\ b_1 = {b1},\ c_1 = {c1};\quad a_2 = {a2},\ b_2 = {b2},\ c_2 = {c2}",
        rf"D = \begin{{vmatrix}} {a1} & {b1} \\ {a2} & {b2} \end{{vmatrix}}"
        rf" = {paren(a1)} \cdot {paren(b2)} - {paren(a2)} \cdot {paren(b1)} = {det}",
        rf"D_x = \begin{{vmatrix}} {c1} & {b1} \\ {c2} & {b2} \end{{vmatrix}}"
        rf" = {paren(c1)} \cdot {paren(b2)} - {paren(c2)} \cdot {paren(b1)} = {dx}",
        rf"D_y = \begin{{vmatrix}} {a1} & {c1} \\ {a2} & {c2} \end{{vmatrix}}"
        rf" = {paren(a1)} \cdot {paren(c2)} - {paren(a2)} \cdot {paren(c1)} = {dy}",
        rf"x = \frac{{D_x}}{{D}} = \frac{{{dx}}}{{{det}}} = {x0},"
        rf"\quad y = \frac{{D_y}}{{D}} = \frac{{{dy}}}{{{det}}} = {y0}",
        rf"\text{{Check: }} {check1},\quad {check2}".replace("·", r" \cdot "),
    ]

    return MathProblem(
        topic="linear-system",
        prompt_md=f"Solve the system of equations:\n\n1) {eq1}\n2) {eq2}",
        prompt_latex=(
            r"Solve the system of equations"
            rf" \[ \begin{{cases}} {eq1} \\ {eq2} \end{{cases}} \]"
        ),
        steps_md=steps_md,
        steps_latex=steps_tex,
        answer=f"(x, y) = ({x0}, {y0})",
        metadata={"coeffs": (a1, b1, c1, a2, b2, c2), "solution": (x0, y0)},
    )


def generate_arithmetic_sequence(rng: random.Random) -> MathProblem:
    """Arithmetic sequence: find the n-th term and the sum of the first n terms."""
    a1 = rng.randint(-15, 20)
    d = rng.choice([-5, -4, -3, -2, 2, 3, 4, 5])
    n = rng.randint(8, 25)
    an = a1 + (n - 1) * d
    sn = n * (a1 + an) // 2  # n·(a1 + an) is always even, so this is exact

    steps_md = [
        f"aₙ = a₁ + (n - 1)·d, so a{sub(n)} = {a1} + {n - 1}·{paren(d)} = {an}",
        f"Sₙ = n·(a₁ + aₙ) / 2, so S{sub(n)} = {n}·({a1} + {paren(an)}) / 2 = {sn}",
    ]
    steps_tex = [
        rf"a_n = a_1 + (n-1)d \;\Rightarrow\; a_{{{n}}} = {a1} + {n - 1} \cdot {paren(d)} = {an}",
        rf"S_n = \frac{{n(a_1 + a_n)}}{{2}} \;\Rightarrow\;"
        rf" S_{{{n}}} = \frac{{{n} \cdot ({a1} + {paren(an)})}}{{2}} = {sn}",
    ]

    return MathProblem(
        topic="sequence",
        prompt_md=f"Arithmetic sequence with a₁ = {a1} and d = {d}. Find a{sub(n)} and S{sub(n)}.",
        prompt_latex=(
            rf"Arithmetic sequence with \(a_1 = {a1}\) and \(d = {d}\)."
            rf" Find \(a_{{{n}}}\) and \(S_{{{n}}}\)."
        ),
        steps_md=steps_md,
        steps_latex=steps_tex,
        answer=f"a{sub(n)} = {an}, S{sub(n)} = {sn}",
        metadata={"a1": a1, "d": d, "n": n, "an": an, "sn": sn},
    )


# Topic name used on the command line -> generator function.
GENERATORS = {
    "quadratic": generate_quadratic,
    "linear-system": generate_linear_system,
    "sequence": generate_arithmetic_sequence,
}
