import check50


@check50.check()
def exists():
    """variations.R exists"""
    check50.exists("variations.R")


@check50.check(exists)
def variations():
    """variations.R prints random sequences of 20 characters"""
    run = check50.run("Rscript -e \"source('variations.R')\"")
    out = run.stdout(timeout=6).strip()

    if run.exitcode != 0:
        raise check50.Failure(out or f"variations.R exited with status {run.exitcode}")

    if (length := len(out)) != 20:
        raise check50.Failure(f"variations.R printed a sequence of {length} characters")
