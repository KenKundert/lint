Lint
=====

:Author: Ken Kundert
:Version: 0.0.0
:Released: 2022-06-19


Runs *Ruff* (a Python linter) on specified files, or if no files are specified, 
all interesting Python files in the current directory and all sub-directories.
The files that contain lint nits are opened in *Vim*.  The process is under 
control of a settings file that specifies which Python files are uninteresting 
and which warnings should be shown.


Usage
-----

``lint`` [options] [<file1>...]

Options:

-e, --edit        Use vim (rather than default).
-v, --verbose     Use gvim (rather than default).

If ``--edit`` is specified, the Python files are edited in ‘quickfix’ mode with 
the following tailored keymaps::

    ctrl-n, :cn    move to next nit
    ctrl-p, :cp    move to previous nit

If ``--verbose`` is specified, the actual nits in each file are shown.

Otherwise the number of nits in each file is shown.

The program terminates with an exit status of 1 if any nits were found.


Configuration
-------------

A NestedText configuration file must exist at ~/.config/lint/settings.nt with
the following structure::

    files:
        include:
            - *.py
        exclude:
            - *.*.py
            - *-*.py
            - test_*.py
            - *Lextab.py
            - *Parsetab.py

    ignore rules:
        all files:
            - C901
            - E116
            - E131 — continuation line unaligned for hanging indent
        ~/src/verif/mim2/generators/inform.py:
            - E231 — missing whitespace
            - E272 — multiple spaces before keyword
        ~/src/verif/mim2/generators/messenger.py:
            - W0611 — imported but unused
            - W0404 — redefinition of unused
        ~/src/verif/mim2/generators/quantity.py:
            - W0611 — imported but unused
        ~/src/verif/mim2/generators/params.py:
            - E201 — whitespace after
            - E202 — whitespace before
            - E272 — multiple spaces before keyword

The first section, *files*, defines the interesting and uninteresting file 
names.

The second section defines which rules to ignore.  The rules must contain 
a *pylama* code and may be optionally be followed with text which is ignored.  
The ``all files`` sub-section is required and contains the default rules to 
ignore.  It may be followed with sub-sections for individual files, which must 
be specified using absolute paths.
