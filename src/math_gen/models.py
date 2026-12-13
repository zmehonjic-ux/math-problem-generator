from dataclasses import dataclass, field
from typing import Any


@dataclass
class MathProblem:
    topic: str
    prompt_md: str
    prompt_latex: str
    steps_md: list[str]
    steps_latex: list[str]
    answer: str
    metadata: dict[str, Any] = field(default_factory=dict)
