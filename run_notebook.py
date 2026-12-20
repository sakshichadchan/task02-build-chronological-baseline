"""Run baseline_notebook.ipynb from top to bottom and save its results.

The analysis is in the notebook. This file only executes it, in a fresh Python
process, without a Jupyter server. It also writes an HTML copy for a browser.
"""

import base64
import os
import sys
from pathlib import Path

import nbformat
from IPython.core.displayhook import DisplayHook
from IPython.core.interactiveshell import InteractiveShell
from IPython.display import display
from IPython.utils.capture import capture_output
from nbconvert import HTMLExporter

PROJECT = Path(__file__).resolve().parent
NOTEBOOK = PROJECT / "baseline_notebook.ipynb"
HTML = PROJECT / "output" / "baseline_notebook.html"


class NotebookDisplayHook(DisplayHook):
    def __call__(self, result=None):
        """Show the last value of a cell as a formatted table, as Jupyter does."""
        if result is not None:
            display(result)


class NotebookShell(InteractiveShell):
    displayhook_class = NotebookDisplayHook

    def enable_gui(self, gui=None):
        """Charts are saved in the notebook, so no window system is needed."""


def to_output(rich):
    """Convert one displayed table or chart to the notebook file format."""
    data = {kind: base64.b64encode(value).decode() if isinstance(value, bytes) else value
            for kind, value in rich.data.items()}
    return nbformat.v4.new_output("display_data", data=data)


def main():
    os.chdir(PROJECT)
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    shell = NotebookShell.instance()
    shell.run_line_magic("matplotlib", "inline")
    code_cells = [cell for cell in notebook.cells if cell.cell_type == "code"]
    for cell in code_cells:
        cell.outputs, cell.execution_count = [], None

    for number, cell in enumerate(code_cells, start=1):
        with capture_output() as captured:
            result = shell.run_cell(cell.source, store_history=True)
        cell.execution_count = number
        if captured.stdout:
            cell.outputs.append(nbformat.v4.new_output("stream", name="stdout", text=captured.stdout))
        cell.outputs += [to_output(rich) for rich in captured.outputs]
        if not result.success:
            error = result.error_before_exec or result.error_in_exec
            cell.outputs.append(nbformat.v4.new_output(
                "error", ename=type(error).__name__, evalue=str(error), traceback=[]))
            nbformat.write(notebook, NOTEBOOK)
            print(captured.stdout, captured.stderr, sep="\n")
            print(f"Code cell {number} failed: {type(error).__name__}: {error}")
            return 1
        print(f"  code cell {number} of {len(code_cells)} done")

    nbformat.write(notebook, NOTEBOOK)
    html, _ = HTMLExporter().from_filename(str(NOTEBOOK))
    HTML.write_text(html, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
