"""PyInstaller entrypoint for the `caffeine` standalone binary."""

from __future__ import annotations

import sys

from aslash.caffeine import main

if __name__ == "__main__":
    sys.exit(main())
