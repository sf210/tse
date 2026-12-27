"""Windows code paths, simulated: no Unix-only modules, no /bin/sh."""
import subprocess
import sys

from termse.ui import editorpane


def test_imports_without_unix_modules():
    code = ("import sys\n"
            "for m in ('fcntl', 'termios', 'pty', 'tty', 'resource', 'pwd', 'grp'): sys.modules[m] = None\n"
            "import termse.formula.functions, termse.io.xlsx, termse.io.csv_io, termse.io.drawings\n"
            "from termse.ui import editorpane, pipe\n"
            "assert editorpane.pyte is None\n")
    subprocess.run([sys.executable, "-c", code], check=True)


def test_editor_runs_through_cmd(monkeypatch):
    calls = []
    monkeypatch.setattr(editorpane, "WINDOWS", True)
    monkeypatch.setattr(editorpane.subprocess, "call", lambda cmd, **kw: calls.append((cmd, kw)) or 0)
    monkeypatch.delenv("VISUAL", raising=False)
    monkeypatch.delenv("EDITOR", raising=False)
    editorpane.run_editor(r"C:\Users\a b\t.txt")
    monkeypatch.setenv("EDITOR", "code -w")
    editorpane.run_editor(r"C:\t.txt")
    assert calls == [(r'notepad "C:\Users\a b\t.txt"', {"shell": True}), (r'code -w "C:\t.txt"', {"shell": True})]


def test_read_temp_drops_bom(tmp_path):
    p = tmp_path / "t.txt"
    p.write_bytes(b"\xef\xbb\xbf=A1+1\r\n")
    assert editorpane.read_temp(str(p)) == "=A1+1"
