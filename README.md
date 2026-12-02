# Research Template

A starter template for Python-based research projects that provides a consistent folder
layout, linting/type-checking config, editor settings, shared figure styling, LaTeX table 
generation and rendering, a build pipeline that keeps a paper's generated tables and figures 
from drifting out of date, submission packaging, and more.

## Structure

```
data/           Datasets (tracked via .gitkeep)
source/         Project source code
  report/       Emitters for the paper's generated tables and figures
tex/            LaTeX paper template (paper.tex)
  tables/       Generated .tex tables, written by --install
  figures/      Generated .png figures, written by --install
build/          Scratch space for generated artefacts (gitignored)
```

`data/` and `source/` are checked in empty (via `.gitkeep`) so the layout is
present from the start, but their contents are meant to stay untracked or be
added deliberately per project — check `.gitignore` before assuming
otherwise.

`tex/paper.tex` is a starting point for writing up results: a two-column article template (title/author/affiliation, abstract and keywords, a data and code availability section, *biblatex* references, custom fonts and captions) meant to be adapted per paper. It ships with one generated table and one generated figure already included, so the pipeline below works on a fresh clone.

The paper builds with XeLaTeX: `cd tex && latexmk -g paper.tex` writes `tex/out_dir/paper.pdf`, with the options set in `tex/.latexmkrc`. The bibliography is read from `tex/references.biblatex`, which a reference manager's export can overwrite.

By default, `tex/` syncs with the repo. If you'd rather keep it local-only (*e.g.*, per-paper drafts you don't want to publish), uncomment the corresponding line in `.gitignore`.

## Getting started

1. Use this repository as a template (or clone it) to start a new project.
2. Rename the project in the `[project]` section of `pyproject.toml`.
3. Create and activate a virtual environment, then install the project and its
   dependencies:
   ```
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .[notebooks,dev]
   ```
4. If using VS Code, copy `vscode/settings.json` into `.vscode/settings.json`
   and update the `.venv` and `pyproject.toml` paths for your machine.

## Generated tables and figures

Every number in the paper is generated from data in the repository, by code in
the repository, and a build check fails when the paper falls behind. This comes
from [research-helpers](https://gpizzorno.github.io/research-helpers/), wired up
in the `[tool.research-helpers]` section of `pyproject.toml`.

An emitter is a function that returns a table or a figure and is registered
under the `\label` the paper cites it as, so `tab:example` is written to
`tables/example.tex` and the paper reads it with `\input{tables/example}`:

```bash
python -m source.report.tables --list      # what is registered
python -m source.report.tables             # build into build/tables/
python -m source.report.tables --install   # and copy into tex/tables/
python -m source.report.tables --check     # fail if the paper is behind the data
```

Maths in a generated table is set in the table's own typeface by `tex/rhtextmath.sty`, which `research-helpers sty` installs and `research-helpers sty --check` compares with the pinned release. research-helpers is pinned exactly, since its version is an input to every generated table and figure.

## Tooling

- **Dependencies** (`pyproject.toml`): [numpy](https://numpy.org), [pandas](https://pandas.pydata.org), [matplotlib](https://matplotlib.org), [seaborn](https://seaborn.pydata.org),
  [tqdm](https://tqdm.github.io), [regex](https://github.com/mrabarnett/mrab-regex), and [research-helpers](https://github.com/gpizzorno/research-helpers). Two extras:
  `notebooks` ([ipython](https://ipython.org), [ipywidgets](https://jupyter.org), [notebook](https://jupyter.org)) and `dev` ([ruff](https://docs.astral.sh/ruff/), [ty](https://docs.astral.sh/ty/)).
- **Linting & formatting**: [Ruff](https://github.com/astral-sh/ruff),
  configured in `pyproject.toml` (line length 120, single quotes, isort-style
  import ordering).
- **Type checking**: [ty](https://github.com/astral-sh/ty), also configured in
  `pyproject.toml`.

## License

The project is licensed under the [MIT License](LICENSE), allowing free use, modification, and distribution.
