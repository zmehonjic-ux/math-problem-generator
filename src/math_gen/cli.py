"""Command-line interface.

Example:  math-gen --topic all --count 6 --seed 42 --solutions
"""

import argparse
import random
from pathlib import Path

from .generators import GENERATORS
from .models import MathProblem
from .render import render_latex, render_markdown


def build_problem_set(topic: str, count: int, seed: int | None) -> list[MathProblem]:
    """Generate `count` problems; with topic "all" the topics take turns."""
    rng = random.Random(seed)  # the same seed always gives the same problem set
    topics = list(GENERATORS) if topic == "all" else [topic]
    return [GENERATORS[topics[i % len(topics)]](rng) for i in range(count)]


def positive_int(text: str) -> int:
    """argparse type: accept only whole numbers greater than zero."""
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be a whole number greater than 0")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="math-gen",
        description="Generate high-school math problems with step-by-step solutions.",
    )
    parser.add_argument("--topic", choices=[*GENERATORS, "all"], default="all")
    parser.add_argument("--count", type=positive_int, default=5)
    parser.add_argument("--seed", type=int, default=None, help="same seed = same problems")
    parser.add_argument("--format", choices=["markdown", "latex"], default="markdown")
    parser.add_argument("--solutions", action="store_true", help="add step-by-step solutions")
    parser.add_argument("--output", type=Path, default=None, help="write to this file")
    args = parser.parse_args(argv)

    problems = build_problem_set(args.topic, args.count, args.seed)
    render = render_latex if args.format == "latex" else render_markdown
    text = render(problems, args.solutions)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
