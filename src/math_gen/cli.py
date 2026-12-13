import argparse, random
from pathlib import Path
from .generators import generate_arithmetic_sequence, generate_linear_system, generate_quadratic
from .models import MathProblem

GENERATORS = {
    "quadratic": generate_quadratic,
    "linear-system": generate_linear_system,
    "sequence": generate_arithmetic_sequence,
}


def render_markdown(problems: list[MathProblem], solutions: bool) -> str:
    out = ["# Practice Problem Set", ""]
    for i, p in enumerate(problems, 1):
        out += [f"## Problem {i} ({p.topic})", p.prompt_md]
        if solutions:
            out += ["", "**Solution:**"] + [f"- {s}" for s in p.steps_md]
        out.append("")
    return "\n".join(out).strip() + "\n"


def render_latex(problems: list[MathProblem], solutions: bool) -> str:
    out = [r"\documentclass[11pt]{article}", r"\usepackage{amsmath,amssymb}", r"\begin{document}", r"\begin{enumerate}"]
    for p in problems:
        out.append(f"  \\item {p.prompt_latex}")
        if solutions:
            out += [r"  \begin{align*}"] + [f"    & {s} \\\\" for s in p.steps_latex] + [r"  \end{align*}"]
    return "\n".join(out + [r"\end{enumerate}", r"\end{document}", ""])


def build_problem_set(topic: str, count: int, seed: int | None) -> list[MathProblem]:
    rng = random.Random(seed)
    keys = list(GENERATORS) if topic == "all" else [topic]
    return [GENERATORS[keys[i % len(keys)]](rng) for i in range(count)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--topic", choices=["quadratic", "linear-system", "sequence", "all"], default="all")
    ap.add_argument("--count", type=int, default=5)
    ap.add_argument("--seed", type=int, default=None)
    ap.add_argument("--format", choices=["markdown", "latex"], default="markdown")
    ap.add_argument("--solutions", action="store_true")
    ap.add_argument("--output", type=Path, default=None)
    args = ap.parse_args(argv)
    probs = build_problem_set(args.topic, args.count, args.seed)
    text = render_latex(probs, args.solutions) if args.format == "latex" else render_markdown(probs, args.solutions)
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    else:
        print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
