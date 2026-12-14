"""Helpers that turn numbers and polynomial terms into readable text."""

from fractions import Fraction

_SUBSCRIPT_DIGITS = str.maketrans("0123456789-", "₀₁₂₃₄₅₆₇₈₉₋")


def term(coef: int, var: str, first: bool = False) -> str:
    """Format one term of a polynomial.

    term(3, "x²", first=True) -> "3x²"
    term(-1, "x")             -> " - x"
    term(5, "")               -> " + 5"
    """
    if coef == 0:
        return ""
    number = "" if abs(coef) == 1 and var else str(abs(coef))
    if first:
        sign = "-" if coef < 0 else ""
        return f"{sign}{number}{var}"
    sign = "-" if coef < 0 else "+"
    return f" {sign} {number}{var}"


def paren(n: int) -> str:
    """Put a negative number in parentheses: paren(-2) -> "(-2)", paren(5) -> "5"."""
    return f"({n})" if n < 0 else str(n)


def sub(n: int) -> str:
    """Write a whole number as a plain-text subscript: sub(13) -> "₁₃"."""
    return str(n).translate(_SUBSCRIPT_DIGITS)


def frac_text(q: Fraction) -> str:
    """Plain-text fraction: "3/2", "-5/4", or a whole number such as "7"."""
    if q.denominator == 1:
        return str(q.numerator)
    return f"{q.numerator}/{q.denominator}"


def frac_latex(q: Fraction) -> str:
    r"""LaTeX fraction: "\frac{3}{2}", "-\frac{5}{4}", or a whole number such as "7"."""
    if q.denominator == 1:
        return str(q.numerator)
    sign = "-" if q < 0 else ""
    return sign + rf"\frac{{{abs(q.numerator)}}}{{{q.denominator}}}"
