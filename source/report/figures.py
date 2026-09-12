r"""Generate the paper's figures from the repository's own data.

    python -m source.report.figures             # build into build/figures/
    python -m source.report.figures --install   # and copy into tex/figures/
    python -m source.report.figures --check     # fail if the paper is behind the data
    python -m source.report.figures --list      # what is registered

Each figure is named after the '\label' the paper cites it as. Drift detection compares the bytes
an emitter produces against the file installed in the paper, which is why an emitter returns the
image rather than writing it.
"""

from __future__ import annotations

import matplotlib.pyplot as plt
from research_helpers.build import FIGURES, Registry
from research_helpers.figures import apply_style, render

figures = Registry(FIGURES)


@figures.register('fig:example')
def example() -> bytes:
    """Draw the worked example. Replace it with the paper's first real figure."""
    # 'print' sizes the figure to \textwidth and uses paper font sizes
    apply_style(profile='print')

    figure, axes = plt.subplots()
    axes.plot([1, 2, 3, 4], [0.71, 0.78, 0.82, 0.85], marker='o')
    axes.set_xlabel('Iteration')
    axes.set_ylabel('Accuracy')

    try:
        return render(figure)
    finally:
        plt.close(figure)


if __name__ == '__main__':
    raise SystemExit(figures.main())
