"""Parameterized high-school mathematics problem generator."""

from .generators import (
    generate_arithmetic_sequence,
    generate_linear_system,
    generate_quadratic,
)
from .models import MathProblem

__all__ = [
    "MathProblem",
    "generate_quadratic",
    "generate_linear_system",
    "generate_arithmetic_sequence",
]
