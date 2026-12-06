#!/usr/bin/env python3
"""Run the self-contained vivia Design System resolver."""
from pathlib import Path
import runpy
import sys
base = Path(__file__).resolve().parents[1]
packaged = base / "references" / "system" / "scripts" / "design.py"
repo = base.parents[1] / "scripts" / "design.py"
target = packaged if packaged.is_file() else repo
if not target.is_file():
    raise SystemExit("The design-system runtime is missing. Install the complete versioned skill bundle.")
sys.argv[0] = str(target)
runpy.run_path(str(target), run_name="__main__")
