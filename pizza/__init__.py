import check50
from re import escape


@check50.check()
def exists():
    """pizza.py exists"""
    check50.exists("pizza.py")


@check50.check(exists)
def test_no_arguments():
    """pizza.py exits given no command-line arguments"""
    check_invalid_args("pizza.py")


@check50.check(exists)
def test_not_exist():
    """pizza.py exits given non-existent file"""
    check_invalid_args("pizza.py non_existent.csv")


@check50.check(exists)
def test_non_csv():
    """pizza.py exits given non-csv file"""
    check50.include("sicilian.txt")
    check_invalid_args("pizza.py sicilian.txt")


@check50.check(exists)
def test_too_many_arguments():
    """pizza.py exits given too many command-line arguments"""
    check50.include("regular.csv")
    check50.include("sicilian.csv")
    check_invalid_args("pizza.py regular.csv sicilian.csv")


@check50.check(exists)
def test_sicilian():
    """pizza.py renders prices from sicilian.csv"""
    check_table_rendering("sicilian")


@check50.check(exists)
def test_regular():
    """pizza.py renders prices from regular.csv"""
    check_table_rendering("regular")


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


def regex(text):
    """match case-sensitively with any characters preceding and only whitespace after"""
    return fr'^.*{escape(text)}\s*$'


def check_table_rendering(pizza):
    check50.include(f"{pizza}.txt")
    check50.include(f"{pizza}.csv")
    with open(f"{pizza}.txt", "r") as file:
        lines = file.readlines()
        output = ""
        for line in lines:
            output += line
        check50.run(f"python3 pizza.py {pizza}.csv").stdout(regex(output), output, regex=True).exit(0)
