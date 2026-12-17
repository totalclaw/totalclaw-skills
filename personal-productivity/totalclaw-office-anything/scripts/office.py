#!/usr/bin/env python3
"""Entry point: python scripts/office.py <command> ...  (see SKILL.md)."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from officekit.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
