"""Check for an intentional error exit without matching the student's wording."""

import runpy
import sys


# Give the program the same argv and __name__ as a direct invocation.
sys.argv.pop(0)
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as exc:
    if exc.code is not None and exc.code != 0:
        sys.exit(0)

# Returning normally or exiting successfully is incorrect for invalid arguments.
# Uncaught exceptions also fail this check, even if tracebacks are disabled.
sys.exit(1)
