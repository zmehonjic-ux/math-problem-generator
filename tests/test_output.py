"""Tests for the command line and the Markdown / LaTeX output."""

import shutil
import subprocess
from pathlib import Path

import pytest

from math_gen.cli import build_problem_set, main


def test_same_seed_gives_the_same_problem_set():
    first = build_problem_set("all", 6, seed=123)
    second = build_problem_set("all", 6, seed=123)
    assert [p.prompt_md for p in first] == [p.prompt_md for p in second]


def test_topic_all_takes_turns():
    topics = [p.topic for p in build_problem_set("all", 6, seed=1)]
    assert topics == ["quadratic", "linear-system", "sequence"] * 2


def test_markdown_output_with_solutions(tmp_path: Path):
    out = tmp_path / "problems.md"
    assert main(["--count", "3", "--seed", "4", "--solutions", "--output", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert text.startswith("# Practice Problem Set")
    assert text.count("**Solution:**") == 3


def test_count_must_be_positive():
    with pytest.raises(SystemExit):
        main(["--count", "0"])


@pytest.mark.skipif(shutil.which("pdflatex") is None, reason="pdflatex is not installed")
def test_latex_output_compiles(tmp_path: Path):
    tex = tmp_path / "problems.tex"
    args = ["--topic", "all", "--count", "9", "--seed", "5", "--format", "latex", "--solutions"]
    assert main(args + ["--output", str(tex)]) == 0
    result = subprocess.run(
        ["pdflatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
        cwd=tmp_path,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout[-2000:]
    assert (tmp_path / "problems.pdf").exists()
