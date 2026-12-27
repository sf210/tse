# tse - terminal spreadsheet editor

tse (terminal spreadsheet editor) is a spreadsheet for the terminal that is
mostly compatible with xlsx files.

```
tse budget.xlsx          # open a workbook
tse new.xlsx             # start a new one (created on first Ctrl+S)
tse data.csv             # CSV/TSV work too
tse --vi budget.xlsx     # vi-style keys
```

## About

- Should be compatible with most excel workbooks
- vi style keybindings (optional).
- Undo-tree style undo
- Reasonably fast
- Runs in the terminal

## Installation

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/). From a clone of this repository:

```
uv tool install .
```

This installs the `tse` command in its own isolated environment. If your shell can't find `tse`
afterwards, run `uv tool update-shell` and open a new terminal.

To work on tse itself, install it with `uv tool install --editable .` so that source changes take
effect the next time it starts.

To uninstall:

```
uv tool uninstall termse
```

## Screenshot

![Demo image so there is a picture of the app](screenshots/table.webp)

## License

[Mozilla Public License 2.0](LICENSE)
