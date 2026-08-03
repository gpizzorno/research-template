# research-template

A starter template for Python-based research projects: a consistent folder
layout, linting/type-checking config, and editor settings so a new project
can begin with `git clone` instead of boilerplate setup.

## Structure

```
data/    Datasets (gitignored contents; tracked via .gitkeep)
source/  Project source code (gitignored contents; tracked via .gitkeep)
```

`data/` and `source/` are checked in empty (via `.gitkeep`) so the layout is
present from the start, but their contents are meant to stay untracked or be
added deliberately per project — check `.gitignore` before assuming
otherwise.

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

The project is licensed under the [MIT License](https://github.com/gpizzorno/course-scheduling-optimization/blob/main/LICENSE), allowing free use, modification, and distribution.
