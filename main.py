# from site import venv
import subprocess
import black
from pylint.lint import Run
import pytest

def main():
    print("Hello from python-functions!")

def install():
    subprocess.run(["uv", "venv", "--clear", "--python", "3.10"])
    subprocess.run(["source", ".venv/bin/activate"])
    subprocess.run(["uv", "pip", "install", "--group", "dev"])


def test():
    pytest.main(['-v', 'tests/'])

def lint():
    Run(['src/pyfunctions/'])
def fix():
    black.main(['-v', '--verbose', '--line-length', '80', '--target-version', 'py310', 'src/pyfunctions/'])        

if __name__ == "__main__":
    main()
