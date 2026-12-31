"""This module contains repository functions."""

import os
import subprocess
import sys
from pylint.lint import Run
import pytest


def main():
    print("Hello from python-functions!")


def install():
    if os.path.exists(os.path.join(".venv")):
        print("Virtual environment is already installed.")
    else:
        print("Setting up virtual environment...")
        subprocess.run(
            ["uv", "venv", "--clear", "--python", "3.10"], check=False
        )
        subprocess.run(["uv", "pip", "install", "--group", "dev"], check=False)


def test():
    return pytest.main(["--verbose", "--strict-config", "--strict-markers", "--capture=no", "tests/"])


def lint():
    rcfile = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "pylintrc")
    )
    return Run(
        [
            f"--rcfile={rcfile}",
            "main.py",
            "src/pyfunctions/",
            "tests/",
        ],
        exit=False,
    ).linter.msg_status


def fix():
    files = ["main.py", "src/pyfunctions/", "tests/"]
    docformatter = [
        sys.executable,
        "-m",
        "docformatter",
        "--black",
        "--in-place",
        "--wrap-summaries",
        "80",
        "--wrap-descriptions",
        "80",
        "--force-wrap",
    ]
    for targets in [
        ["--recursive", "src/pyfunctions/", "tests/"],
        ["main.py"],
    ]:
        result = subprocess.run([*docformatter, *targets], check=False)
        # docformatter returns 3 when it reformats files, even with --in-place.
        if result.returncode not in (0, 3):
            result.check_returncode()

    subprocess.run(
        [
            sys.executable,
            "-m",
            "black",
            "--line-length",
            "80",
            "--target-version",
            "py310",
            *files,
        ],
        check=True,
    )


def lint_fix():
    fix()
    return lint()


if __name__ == "__main__":
    main()
