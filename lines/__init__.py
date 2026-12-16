import check50
from re import escape


@check50.check()
def exists():
    """lines.py exists"""
    check50.exists("lines.py")


@check50.check(exists)
def test_fewer_arguments():
    """lines.py exits given zero command-line arguments"""
    check_invalid_args("lines.py")


@check50.check(exists)
def test_invalid_file():
    """lines.py exits given a file without a .py extension"""
    check50.include("invalid_extension.txt")
    check_invalid_args("lines.py invalid_extension.txt")


@check50.check(exists)
def test_non_existent_file():
    """lines.py exits given a non-existent file"""
    check_invalid_args("lines.py non_existent_file.py")


@check50.check(exists)
def test_more_arguments():
    """lines.py exits given more than one command-line argument"""
    check50.include("four.py")
    check50.include("two-thousand-fifty-eight.py")
    check_invalid_args("lines.py four.py two-thousand-fifty-eight.py")


@check50.check(exists)
def test_plain():
    """lines.py yields 3 given a file with 3 lines of code"""
    check50.include(f"three.py")
    check50.run(f"python3 lines.py three.py").stdout(regex(3), "3", regex=True).exit(0)


@check50.check(test_plain)
def test_whitespace():
    """lines.py yields 4 given a file with 4 lines and whitespace"""
    check50.include(f"four.py")
    check50.run(f"python3 lines.py four.py").stdout(regex(4), "4", regex=True).exit(0)


@check50.check(test_whitespace)
def test_comment():
    """lines.py yields 5 given a file with 5 lines, whitespace, and comments"""
    check50.include(f"five.py")
    check50.run(f"python3 lines.py five.py").stdout(regex(5), "5", regex=True).exit(0)


@check50.check(test_comment)
def test_docstring():
    """lines.py yields 9 given a file with 9 lines, whitespace, comments, and docstrings"""
    check50.include(f"nine.py")
    check50.run(f"python3 lines.py nine.py").stdout(regex(9), "9", regex=True).exit(0)


@check50.check(test_docstring)
def test_open_source():
    """lines.py yields 2058 given 2058 lines of code in an open-source library file"""
    check50.include(f"two-thousand-fifty-eight.py")
    check50.run(f"python3 lines.py two-thousand-fifty-eight.py").stdout(regex(2058), "2058", regex=True).exit(0)


def check_invalid_args(command):
    check50.include("../check_exit.py")
    process = check50.run(f"python3 check_exit.py {command}")
    output = process.stdout(timeout=5)
    if process.exitcode == 2:
        raise check50.Failure(
            "Expected a non-zero exit status for invalid arguments.",
            help="Did you call sys.exit with an error message?",
        )
    if process.exitcode != 0:
        raise check50.Failure("Expected the program to call sys.exit for invalid arguments.")
    if not output.strip():
        raise check50.Failure("Expected an error message for invalid arguments.")


def regex(lines):
    """accept line number without digits before or after"""
    return fr'^\D*{escape(str(lines))}\D*$'