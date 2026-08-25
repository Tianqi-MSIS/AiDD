"""
Environment verification script — AiDD, Session 1.

Run this from a terminal after cloning the repo:

    python3 setup_check.py

No external packages required. If this prints a confirmation message below,
your Python installation and this clone are both working.
"""

import sys


def main():
    version = sys.version_info
    print("=" * 50)
    print("AiDD environment check")
    print("=" * 50)
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")

    if version.major < 3:
        print("\nThis course requires Python 3. Please reinstall a current version.")
        sys.exit(1)

    print("\nYou're set up. Welcome to the course.")


if __name__ == "__main__":
    main()
