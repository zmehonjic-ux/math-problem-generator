"""Parameterized high-school mathematics problem generator."""

from .generators import (
    GENERATORS,
    generate_arithmetic_sequence,
    generate_linear_system,
    generate_quadratic,
)
from .models import MathProblem

__version__ = "0.2.0"

__all__ = [
    "GENERATORS",
    "MathProblem",
    "generate_arithmetic_sequence",
    "generate_linear_system",
    "generate_quadratic",
]
