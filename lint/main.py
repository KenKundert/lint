#!/usr/bin/env python3
# Usage {{{1
"""
Lint

Pipes the output of the linter to Vim quickfix.

Usage:
    lint [options] [<file>...]

Options:
    -s, --summarize     summarize the errors without opening editor

Key mappings:
    ❬C-n❭  move quickly to next nit
    ❬C-p❭  move quickly to previous nit
    S      save any changes and quit
    Q      quit without saving
"""

# Imports {{{1
from inform import Error, display, done, terminate
from shlib import Run, set_prefs
from docopt import docopt
from tempfile import NamedTemporaryFile
import json
import os


# Globals {{{1
set_prefs(use_inform=True)
win_height = 5
# lint_cmd = ["ruff", "check", "--output-format=concise"]
vim_cmd = [
    "vimx",
    "+set aw",               # set autowrite to move quickly between files
    f"+:cope {win_height}",  # open quickfix window and set to height of 5
    "+map <C-n> :cn<CR>",    # keymap to move quickly to next nit
    "+map <C-p> :cp<CR>",    # keymap to move quickly to previous nit
    "+map S :wqa<CR>",       # Save any changes and quit
    "+map Q :qa!<CR>",       # Quit without saving
    "-q",                    # indicate next argument is quickfix nit list
]
__released__ = "2026-06-07"
__version__ = "1.0"


# Parse ruff {{{1
def parse_ruff(ruff_stdout):
    # run was configured to output json, this function visits every error 
    # message and formats each into a single line that vim can interpret.
    lines = []
    ruff_msgs = json.loads(ruff_stdout)
    for msg in ruff_msgs:
        fn = msg['filename']
        r = msg['location']['row']
        c = msg['location']['column']
        m = msg['message']
        c = msg['code']
        lines.append(f"{fn}:{r}:{c}:{m} [{c}]")
    return '\n'.join(lines)

# main {{{1
def main():
    cmdline = docopt(__doc__, version=f"{__version__} ({__released__})")
    paths = cmdline["<file>"]

    exit_status = 0
    try:
        lint_cmd = ["ruff", "check"] + paths
        env = dict(RUFF_FORMAT="json", RUFF_OUTPUT_FORMAT="json")
        if cmdline["--summarize"]:
            lint = Run(lint_cmd, "soEW1")
        else:
            with NamedTemporaryFile() as f:
                lint = Run(lint_cmd, modes="sOEW1", env=os.environ|env)
                if not lint.status:
                    done()
                quickfix = parse_ruff(lint.stdout)
                f.write(quickfix.encode("utf-8"))
                f.flush()
                Run(vim_cmd + [f.name], modes="soeW")
    except Error as e:
        e.terminate()
    except KeyboardInterrupt:
        terminate(0)
    terminate(lint.status)
