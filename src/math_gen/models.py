"""Data model shared by all problem generators."""

from dataclasses import dataclass, field
from typing import Any


@dataclass
class MathProblem:
    """One generated problem with its solution in two output formats.

    prompt_md and steps_md are plain text for Markdown worksheets.
    prompt_latex is LaTeX text with the math already inside \\( ... \\) or \\[ ... \\];
    steps_latex are math-mode lines for an align* environment.
    """

    topic: str
    prompt_md: str
    prompt_latex: str
    steps_md: list[str]
    steps_latex: list[str]
    answer: str
    metadata: dict[str, Any] = field(default_factory=dict)
