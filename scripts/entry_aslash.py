"""PyInstaller entrypoint for the `aslash` standalone binary."""

from __future__ import annotations

import sys

from aslash.cli import main

if __name__ == "__main__":
    sys.exit(main())
