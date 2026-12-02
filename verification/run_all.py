"""Run reproducible finite checks for both channel families."""

from pathlib import Path
import subprocess
import sys


def main():
    directory = Path(__file__).resolve().parent
    for script in ("check_qutrit_pair.py", "check_cycle.py"):
        subprocess.run([sys.executable, str(directory / script)], check=True)


if __name__ == "__main__":
    main()
