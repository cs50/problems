import check50
import check50.c

@check50.check()
def exists():
    """mario.c exists"""
    check50.exists("mario.c")
    check50.include("1.txt", "2.txt", "8.txt", "12.txt")

@check50.check(exists)
def compiles():
    """mario.c compiles"""
    check50.c.compile("mario.c", lcs50=True)

@check50.check(compiles)
def test_reject_negative():
    """rejects a height of -1"""
    check50.run("./mario").stdin("-1").reject()

@check50.check(compiles)
def test0():
    """rejects a height of 0"""
    check50.run("./mario").stdin("0").reject()

@check50.check(compiles)
def test1():
    """handles a height of 1 correctly"""
    out = check50.run("./mario").stdin("1").stdout()
    check_pyramid(out, open("1.txt").read())

@check50.check(compiles)
def test2():
    """handles a height of 2 correctly"""
    out = check50.run("./mario").stdin("2").stdout()
    check_pyramid(out, open("2.txt").read())

@check50.check(compiles)
def test8():
    """handles a height of 8 correctly"""
    out = check50.run("./mario").stdin("8").stdout()
    check_pyramid(out, open("8.txt").read())

@check50.check(compiles)
def test9():
    """rejects a height of -1, and then accepts a height of 2"""
    out = check50.run("./mario").stdin("-1").reject().stdin("2").stdout()
    check_pyramid(out, open("2.txt").read())

@check50.check(compiles)
def test_reject_foo():
    """rejects a non-numeric height of "foo" """
    check50.run("./mario").stdin("foo").reject()

@check50.check(compiles)
def test_reject_empty():
    """rejects a non-numeric height of "" """
    check50.run("./mario").stdin("").reject()


def check_pyramid(output, correct):
    if output == correct:
        return

    # Use lines only for hints. The diff needs the original line endings.
    actual_lines = output.splitlines()
    expected_lines = correct.splitlines()

    help = None
    if output + "\n" == correct:
        help = "did you forget the newline at the end of your pyramid?"
    elif "" in actual_lines:
        help = "did you print an extra blank line in your pyramid?"
    elif len(actual_lines) == len(expected_lines):
        if all(ol.rstrip() == cl for ol, cl in zip(actual_lines, expected_lines)):
            help = "did you add too much trailing whitespace to the end of your pyramid?"
        elif all(ol[1:] == cl for ol, cl in zip(actual_lines, expected_lines)):
            help = "are you printing an additional character at the beginning of each line?"

    raise check50.Mismatch(correct, output, help=help)
