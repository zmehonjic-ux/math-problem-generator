import math, random
from .models import MathProblem


def _t(c: int, v: str, first: bool = False) -> str:
    if c == 0:
        return ""
    s = "-" if c < 0 else ("+" if not first else "")
    k = "" if (abs(c) == 1 and v) else str(abs(c))
    return f"{s}{k}{v}" if first else f" {s} {k}{v}"


def generate_quadratic(rng: random.Random) -> MathProblem:
    a = rng.choice([-3, -2, -1, 1, 2, 3, 4])
    r1, r2 = rng.randint(-9, 9), rng.randint(-9, 9)
    b, c = -a * (r1 + r2), a * r1 * r2
    expr = f"{_t(a, 'x^2', True)}{_t(b, 'x')}{_t(c, '')}"
    d = b * b - 4 * a * c
    sd = math.isqrt(d)
    roots = sorted({r1, r2})
    ans = f"x = {roots[0]}" if len(roots) == 1 else f"x_1 = {roots[0]}, x_2 = {roots[1]}"
    return MathProblem(
        "quadratic", f"Solve: `{expr} = 0`", f"\\text{{Solve: }} {expr} = 0",
        [f"a={a}, b={b}, c={c}", f"D = {d}", f"x = ({-b} +/- {sd}) / {2*a}", ans],
        [f"a={a},\\; b={b},\\; c={c}", f"\\Delta = b^2 - 4ac = {d}", f"x_{{1,2}} = \\frac{{{-b} \\pm {sd}}}{{{2*a}}}", ans],
        ans, {"a": a, "b": b, "c": c, "roots": roots},
    )


def generate_linear_system(rng: random.Random) -> MathProblem:
    x0, y0 = rng.randint(-8, 8), rng.randint(-8, 8)
    while True:
        a1, b1, a2, b2 = [rng.choice([-4, -3, -2, -1, 1, 2, 3, 4]) for _ in range(4)]
        det = a1 * b2 - a2 * b1
        if det != 0:
            break
    c1, c2 = a1 * x0 + b1 * y0, a2 * x0 + b2 * y0
    e1, e2 = f"{_t(a1, 'x', True)}{_t(b1, 'y')} = {c1}", f"{_t(a2, 'x', True)}{_t(b2, 'y')} = {c2}"
    ans = f"(x, y) = ({x0}, {y0})"
    return MathProblem(
        "linear-system", f"Solve:\n1) `{e1}`\n2) `{e2}`", f"\\begin{{cases}} {e1} \\\\ {e2} \\end{{cases}}",
        [f"D = {det}", ans], [f"D = {det}", ans], ans, {"coeffs": (a1, b1, c1, a2, b2, c2), "solution": (x0, y0)},
    )


def generate_arithmetic_sequence(rng: random.Random) -> MathProblem:
    a1, d, n = rng.randint(-15, 20), rng.choice([-5, -4, -3, -2, 2, 3, 4, 5]), rng.randint(8, 25)
    an, sn = a1 + (n - 1) * d, n * (2 * a1 + (n - 1) * d) // 2
    ans = f"a_{n} = {an}, S_{n} = {sn}"
    return MathProblem(
        "sequence", f"Sequence `a_1={a1}, d={d}`: find `a_{n}` and `S_{n}`.",
        f"a_1={a1},\\; d={d} \\implies a_{{{n}}},\\; S_{{{n}}}",
        [f"a_{n} = {an}", f"S_{n} = {sn}"], [f"a_{{{n}}} = {an}", f"S_{{{n}}} = {sn}"],
        ans, {"a1": a1, "d": d, "n": n, "an": an, "sn": sn},
    )
