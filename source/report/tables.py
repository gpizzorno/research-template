r"""LaTeX emitters for the paper's tables.

Each table the paper reports is generated from data in this repository, so a number in the PDF
can always be traced back to the code that produced it:

    python -m source.report.tables             # build into build/tables/
    python -m source.report.tables --install   # and copy into tex/tables/
    python -m source.report.tables --check     # fail if the paper is behind the data
    python -m source.report.tables --list      # what is registered

The file is named after the '\label', so 'tab:example' is written to 'example.tex' and the paper
reads it with '\input{tables/example}'.
"""

from __future__ import annotations

from research_helpers.build import TABLES, Registry
from research_helpers.latex import half_up, header, table

tables = Registry(TABLES)


@tables.register('tab:example')
def example() -> str:
    """Build the example. Replace it with the paper's first real table."""
    measurements = {'baseline': 0.7123, 'ours': 0.8456}

    return table(
        spec='lr',
        header_rows=[[header('System'), header('Accuracy')]],
        # half_up, not round
        body_rows=[[name.title(), half_up(value * 100)] for name, value in measurements.items()],
        caption='Accuracy on the held-out set, in percent.',
        label='tab:example',
    )


if __name__ == '__main__':
    raise SystemExit(tables.main())
