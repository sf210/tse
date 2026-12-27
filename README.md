# tse - terminal spreadsheet editor

tse (terminal spreadsheet editor) is a spreadsheet for the terminal that is
mostly compatible with xlsx files.

```
tse budget.xlsx          # open a workbook
tse new.xlsx             # start a new one (created on first Ctrl+S)
tse data.csv             # CSV/TSV work too
tse --normie budget.xlsx # Excel-style keys instead of vi-style
```

## About

- Should be compatible with most excel workbooks
- vi style keybindings by default. `--normie` uses Excel-style keys for one session; `:set novi`
  switches to them for good (`Ctrl+P`, "Use vi keys" switches back).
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

### Windows (PowerShell)

Install uv, open a new PowerShell window, then install tse from a clone of this repository:

```powershell
winget install --id=astral-sh.uv -e
uv tool install .
tse budget.xlsx
```

If PowerShell can't find `tse`, run `uv tool update-shell` and open a new window. Windows Terminal is
recommended over the older console window.

Differences on Windows:

- `Ctrl+G` while editing opens the formula in Notepad unless `$env:VISUAL` or `$env:EDITOR` names
  another editor (for example `code -w`). The side-by-side editor pane isn't available.
- `:pipe` and `:!` commands run through `cmd.exe`, not PowerShell.
- A workbook that is open in Excel can't be saved over until Excel closes it.
- Windows Terminal uses some shortcuts itself (such as `Ctrl+V` and `Alt+arrows`). Unbind them in its
  settings if you want tse to receive them.

### Uninstalling

```
uv tool uninstall termse
```

## Configuration

Settings are read from `~/.config/tse/settings.json` (`$XDG_CONFIG_HOME/tse/settings.json` if that is
set; `C:\Users\<you>\.config\tse\settings.json` on Windows). tse creates the file when it first saves
a preference, or you can create it yourself. Every setting is optional:

```json
{
  "keys": "vi",
  "format_cycle": ["$#,##0.00", "0%", "#,##0"],
  "keymap": {
    "leader": "<space>",
    "normal": {"<leader>ff": "Go to sheet", "<leader>w": ":w"},
    "visual": {"<leader>b": "Bold"},
    "excel": {"<A-s>": "Sort descending"}
  }
}
```

- `keys`: `"vi"` (the default) or `"excel"`. `:set novi`, `:set vi` and the command palette (`Ctrl+P`)
  save this for you; `--vi` and `--normie` override it for one session.
- `format_cycle`: the Excel number formats that `Alt+F` cycles through.
- `keymap`: your own shortcuts.
  - `normal` and `visual` are for vi keys, and take key sequences in Vim notation (`<C-g>`, `<A-s>`,
    `<leader>ff`). `leader` is `\` unless you set it.
  - `excel` is for Excel-style keys, and takes single keys such as `<A-s>` or `ctrl+alt+g`.
  - Each shortcut runs a command from the `Ctrl+P` palette, by its title. `normal` and `visual` can also
    run a `:` command.

After changing `keymap`, restart tse or run "Reload key mappings" from the palette. If the file isn't
valid JSON, tse ignores all of it without a warning.

## Pulling upstream changes

This is a fork of [NFiete/tse](https://github.com/NFiete/tse). `master` is an unmodified copy of the
upstream `master`; this fork's own changes are on `custom`.

In a fresh clone, add the upstream remote once:

```
git remote add upstream https://github.com/NFiete/tse.git
```

Then, to update:

```
git fetch upstream
git switch master
git merge --ff-only upstream/master
git push origin master
git switch custom
git merge master
git push origin custom
```

If the update changed the dependencies in `pyproject.toml`, reinstall with
`uv tool install --editable --reinstall .` (leave out `--editable` for a regular install). A regular
install needs this after every update, since it doesn't run from the source tree.

## Screenshot

![Demo image so there is a picture of the app](screenshots/table.webp)

## License

[Mozilla Public License 2.0](LICENSE)
