Lint
=====

:Author: Ken Kundert
:Version: 1.0
:Released: 2026-06-07


Runs *Ruff* (a Python linter) on specified files, or if no files are specified, 
all interesting Python files in the current directory and all sub-directories.
The files that contain lint nits are opened in *Vim*.  The process is under 
control of a settings file that specifies which Python files are uninteresting 
and which warnings should be shown.


Usage
-----

``lint`` [options] [<file1>...]

Options:

-s, --summarize     summarize the errors without opening editor

The Python files with nits are edited in Vim ‘quickfix’ mode with the following 
tailored keymaps:

Key mappings::

    ❬C-n❭  move quickly to next nit
    ❬C-p❭  move quickly to previous nit
    S      save any changes and quit
    Q      quit without saving


Configuration
-------------

Add the following to your pyproject.toml file::

    [tool.ruff]
    exclude = [".tox", "doc", ".diffs"]

    [tool.ruff.lint]
    select = ["F"]
    ignore = []

    [tool.ruff.lint.per-file-ignores]
    "nestedtext/__init__.py" = ["F401"]
    "examples/parametrize_from_file/test_misc.py" = ["F401"]
