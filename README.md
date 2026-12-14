# Math Problem Generator

[![tests](https://github.com/zmehonjic-ux/math-problem-generator/actions/workflows/tests.yml/badge.svg)](https://github.com/zmehonjic-ux/math-problem-generator/actions/workflows/tests.yml)

Generates high-school math problems with **step-by-step solutions**, as Markdown or as a
LaTeX document that compiles to PDF. Every problem is built backwards from a known answer,
so the answers are exact, and the tests check each one independently.

Built by a mathematics teacher (MSc in Mathematics) to create practice sets with reliable answer keys.

## Topics

| Topic | What the solution shows |
|---|---|
| `quadratic` | Discriminant with the values substituted, the quadratic formula and both roots (rational, so fractions are possible) |
| `linear-system` | Cramer's rule (D, Dx, Dy), the solution and a check in both equations |
| `sequence` | Arithmetic sequence: the formulas for aₙ and Sₙ with the values substituted |

## Example

The LaTeX output compiled with `pdflatex`:

![Three problems with step-by-step solutions](examples/problem-set.png)

The same problems as Markdown:

```text
## Problem 1 (quadratic)

Solve the equation: 2x² + 9x - 18 = 0

**Solution:**

- a = 2, b = 9, c = -18
- D = b² - 4ac = 9² - 4·2·(-18) = 81 - (-144) = 225
- x = (-b ± √D) / (2a) = (-9 ± 15) / 4
- x₁ = (-9 - 15) / 4 = -6, x₂ = (-9 + 15) / 4 = 3/2
```

Full examples: [problem-set.md](examples/problem-set.md) ·
[problem-set.tex](examples/problem-set.tex) · [problem-set.pdf](examples/problem-set.pdf)

## Installation

Python 3.10 or newer. The generator uses only the standard library.

```bash
git clone https://github.com/zmehonjic-ux/math-problem-generator.git
cd math-problem-generator
pip install -e ".[dev]"
```

## Usage

```bash
# six problems (the topics take turns) with solutions, printed as Markdown
math-gen --topic all --count 6 --seed 4 --solutions

# ten quadratic equations as a LaTeX file, then a PDF
math-gen --topic quadratic --count 10 --seed 7 --format latex --solutions --output quadratics.tex
pdflatex quadratics.tex
```

Run the same command with the same `--seed` once without and once with `--solutions` to get a
student sheet and the matching answer key.

Without installing: `PYTHONPATH=src python3 -m math_gen.cli --count 6 --seed 4 --solutions`

## Tests

```bash
pytest -v
```

The tests do not trust the generator: roots are substituted back into the equation, the
solution of a system into both equations, and the sum of a sequence is compared with the
terms written out one by one. One test compiles the LaTeX output with `pdflatex` (it is
skipped when `pdflatex` is not installed). GitHub Actions runs `ruff` and the tests on
every push.

## Project structure

```text
src/math_gen/
    generators.py   problem generators (each builds the problem from a known answer)
    formatting.py   helpers for signs, fractions and subscripts
    render.py       Markdown and LaTeX output
    cli.py          command-line interface
    models.py       the MathProblem data class
tests/              pytest tests
examples/           generated sample output
```

## License

[MIT](LICENSE)
