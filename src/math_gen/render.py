"""Turn a list of problems into a Markdown or a LaTeX document."""

from .models import MathProblem


def render_markdown(problems: list[MathProblem], solutions: bool) -> str:
    """Markdown worksheet; with solutions=True every problem gets its steps."""
    lines = ["# Practice Problem Set", ""]
    for number, problem in enumerate(problems, start=1):
        lines += [f"## Problem {number} ({problem.topic})", "", problem.prompt_md, ""]
        if solutions:
            lines += ["**Solution:**", ""]
            lines += [f"- {step}" for step in problem.steps_md]
            lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def render_latex(problems: list[MathProblem], solutions: bool) -> str:
    """Complete .tex document that compiles with pdflatex (needs only amsmath and amssymb)."""
    lines = [
        r"\documentclass[11pt]{article}",
        r"\usepackage{amsmath,amssymb}",
        r"\begin{document}",
        r"\section*{Practice Problem Set}",
        r"\begin{enumerate}",
    ]
    for problem in problems:
        lines.append(rf"  \item {problem.prompt_latex}")
        if solutions:
            rows = [f"    & {step}" for step in problem.steps_latex]
            lines.append(r"  \par\textit{Solution:}")
            lines.append(r"  \begin{align*}")
            lines.append(" \\\\\n".join(rows))  # LaTeX row separator, none after the last row
            lines.append(r"  \end{align*}")
    lines += [r"\end{enumerate}", r"\end{document}", ""]
    return "\n".join(lines)
