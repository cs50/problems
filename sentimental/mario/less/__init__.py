import check50

@check50.check()
def exists():
    """mario.py exists."""
    check50.exists("mario.py")
    check50.include("1.txt", "2.txt", "8.txt")

@check50.check(exists)
def test_reject_negative():
    """rejects a height of -1"""
    check50.run("python3 mario.py").stdin("-1").reject()

@check50.check(exists)
def test0():
    """rejects a height of 0"""
    check50.run("python3 mario.py").stdin("0").reject()

@check50.check(exists)
def test1():
    """handles a height of 1 correctly"""
    out = check50.run("python3 mario.py").stdin("1").stdout()
    check_pyramid(out, open("1.txt").read())

@check50.check(exists)
def test2():
    """handles a height of 2 correctly"""
    out = check50.run("python3 mario.py").stdin("2").stdout()
    check_pyramid(out, open("2.txt").read())

@check50.check(exists)
def test23():
    """handles a height of 8 correctly"""
    out = check50.run("python3 mario.py").stdin("8").stdout()
    check_pyramid(out, open("8.txt").read())

@check50.check(exists)
def test24():
    """rejects a height of 9, and then accepts a height of 2"""
    (check50.run("python3 mario.py").stdin("9").reject()
            .stdin("2").stdout(open("2.txt")).exit(0))

@check50.check(exists)
def test_reject_foo():
    """rejects a non-numeric height of "foo" """
    check50.run("python3 mario.py").stdin("foo").reject()

@check50.check(exists)
def test_reject_empty():
    """rejects a non-numeric height of "" """
    check50.run("python3 mario.py").stdin("").reject()


def check_pyramid(output, correct):
    if output == correct:
        return

    # Use lines only for hints. The diff needs the original line endings.
    actual_lines = output.splitlines()
    expected_lines = correct.splitlines()

    help = None
    if output + "\n" == correct:
        help = "Did you forget the newline at the end of your pyramid?"
    elif "" in actual_lines:
        help = "Did you print an extra blank line in your pyramid?"
    elif len(actual_lines) == len(expected_lines):
        if all(ol.rstrip() == cl for ol, cl in zip(actual_lines, expected_lines)):
            help = "Did you add too much trailing whitespace to the end of your pyramid?"
        elif all(ol[1:] == cl for ol, cl in zip(actual_lines, expected_lines)):
            help = "Are you printing an additional character at the beginning of each line?"

    raise check50.Mismatch(correct, output, help=help)
