#!/usr/bin/env python3
"""Install one generated skill into an explicitly selected skills directory."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def install(skill: str, target: Path) -> Path:
    if skill not in {"design-create", "design-review"}:
        raise ValueError("Unknown skill")
    destination = target.expanduser().resolve() / skill
    if destination.exists() or destination.is_symlink():
        raise FileExistsError(f"Existing skill was preserved: {destination}")
    archive = ROOT / "dist" / f"{skill}.skill.zip"
    if not archive.is_file():
        subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--bundle"], cwd=ROOT, check=True)
    # Validate snapshot and portable execution before copying into a chosen host.
    subprocess.run([sys.executable, str(ROOT / "scripts/verify_bundle.py"), "--skill", skill], cwd=ROOT, check=True)
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="vds-install-") as temporary:
        with zipfile.ZipFile(archive) as package:
            package.extractall(temporary)
        shutil.copytree(Path(temporary) / skill, destination)
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description="Install a self-contained design skill without overwriting an existing one")
    parser.add_argument("--skill", choices=["design-create", "design-review"], required=True)
    parser.add_argument("--target", type=Path, required=True, help="e.g. /project/.claude/skills or /project/.agents/skills")
    args = parser.parse_args()
    try:
        print(f"Installed: {install(args.skill, args.target)}")
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
