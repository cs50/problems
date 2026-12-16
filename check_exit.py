"""Check for an intentional error exit without matching the student's wording."""

import runpy
import sys


# Give the program the same argv and __name__ as a direct invocation.
sys.argv.pop(0)
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
except SystemExit as exc:
    # A bare sys.exit() or sys.exit(0) reports success. A program that ignores
    # the invalid argument and finishes normally that way must not pass.
    if exc.code is None or exc.code == 0:
        sys.exit(2)

    # Python normally prints a message passed to sys.exit. Catching SystemExit
    # suppresses it, so forward it for the same check as a printed message.
    if not isinstance(exc.code, int):
        print(exc.code, file=sys.stderr)
    sys.exit(0)

# A normal return or an uncaught exception fails the check.
sys.exit(1)
