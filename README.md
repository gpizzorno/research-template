# Research Template

A starter template for Python-based research projects: a consistent folder
layout, linting/type-checking config, and editor settings so a new project
can begin with `git clone` instead of boilerplate setup.

## Structure

```
data/    Datasets (gitignored contents; tracked via .gitkeep)
source/  Project source code (gitignored contents; tracked via .gitkeep)
tex/     LaTeX paper template (paper.tex)
TODO     Task list
```

`data/` and `source/` are checked in empty (via `.gitkeep`) so the layout is
present from the start, but their contents are meant to stay untracked or be
added deliberately per project — check `.gitignore` before assuming
otherwise.

`tex/paper.tex` is a starting point for writing up results: a two-column
article template (title/author/affiliation, abstract, biblatex references,
custom fonts and captions) meant to be adapted per paper.

`TODO` is a project task list formatted for the
[Todo+](https://marketplace.visualstudio.com/items?itemName=fabiospampinato.vscode-todo-plus)
VS Code extension (checkboxes, tags like `@critical`, keyboard shortcuts to
add/complete items).

By default `tex/` and `TODO*` sync with the repo. If you'd rather keep them
local-only (e.g. per-paper drafts or a personal task list you don't want to
publish), uncomment the corresponding lines in `.gitignore`.

## Getting started

1. Use this repository as a template (or clone it) to start a new project.
2. Create and activate a virtual environment, then install dependencies:
   ```
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. If using VS Code, copy `vscode/settings.json` into `.vscode/settings.json`
   and update the `.venv` and `pyproject.toml` paths for your machine.

## Tooling

- **Dependencies** (`requirements.txt`): numpy, pandas, matplotlib, seaborn,
  ipython/ipywidgets/notebook for interactive work, mypy, tqdm, regex.
- **Linting & formatting**: [Ruff](https://github.com/astral-sh/ruff),
  configured in `pyproject.toml` (line length 120, single quotes, isort-style
  import ordering).
- **Type checking**: [mypy](https://mypy-lang.org/), configured in strict
  mode in `pyproject.toml`.

## License

The project is licensed under the [MIT License](LICENSE), allowing free use, modification, and distribution.
