#!/usr/bin/env python3
"""Verify checksums, references and execution outside the source repository."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from designlib.core import VERSION, BASELINE, sha256

SKILLS = ("design-create", "design-review")
SMOKE_BRIEF = {"version": VERSION, "brand_baseline": BASELINE, "brand": "atlas", "artifact": "ui",
               "delivery": "browser", "intent": "connect", "title": "参照の独立実行", "audience": "制作者",
               "goal": "必要な規則と原本資産をオフラインで特定する", "contains_figure": True}
SMOKE_FIGURE = {"spec_version": "0.1.0", "id": "portable-smoke", "title": "ノートから表現へ",
    "question": "断片をどのように編集して伝えるか。", "takeaway": "編集の入力と成果物を区別する。",
    "alt": "ノートの断片を編集へ入力し、編集が記事をつくる概念モデル。", "caption": "教材用の概念モデル。実測値を含まない。",
    "figure_number": 1, "pattern": "transformation", "representation": "conceptual", "profile": "default", "layout": {"direction": "LR"},
    "epistemic": {"claim": "definition", "status": "not_applicable", "sources": []},
    "nodes": [{"id": "notes", "label": "ノートの断片", "kind": "artifact"},
              {"id": "edit", "label": "関係を編集する", "kind": "activity"},
              {"id": "article", "label": "記事", "kind": "artifact"}],
    "relations": [{"id": "input", "source": "notes", "target": "edit", "type": "input", "label": "材料を渡す"},
                  {"id": "output", "source": "edit", "target": "article", "type": "produces", "label": "つくる"}],
    "sources": [], "groups": [], "notes": []}


def assert_safe(root: Path, relative: str) -> Path:
    path = Path(relative)
    target = (root / path).resolve()
    if path.is_absolute() or ".." in path.parts or not target.is_relative_to(root.resolve()):
        raise ValueError(f"Unsafe archive/reference path: {relative}")
    return target


def verify_sums(dist: Path) -> None:
    manifest = json.loads((dist / "manifest.json").read_text())
    if manifest["version"] != VERSION or manifest["brand_baseline"] != BASELINE:
        raise ValueError("Distribution version differs")
    sources = set()
    for entry in manifest["sources"]:
        if entry["path"] in sources or sha256(assert_safe(ROOT, entry["path"])) != entry["sha256"]:
            raise ValueError(f"Source changed after build: {entry['path']}")
        sources.add(entry["path"])
    artifact_names = [entry["path"] for entry in manifest["artifacts"]]
    if len(artifact_names) != len(set(artifact_names)) or set(artifact_names) != {"vds.css", "vivia-reference.md", *(f"{name}.skill.zip" for name in SKILLS)}:
        raise ValueError("Distribution artifact inventory differs")
    for artifact in manifest["artifacts"]:
        path = assert_safe(dist, artifact["path"])
        if sha256(path) != artifact["sha256"] or path.stat().st_size != artifact["bytes"]:
            raise ValueError(f"Artifact mismatch: {artifact['path']}")
    sums = (dist / "SHA256SUMS").read_text().splitlines()
    expected = {entry["path"] for entry in manifest["artifacts"]} | {"manifest.json"}
    found = set()
    for row in sums:
        digest, name = row.split("  ", 1)
        if name in found or sha256(assert_safe(dist, name)) != digest:
            raise ValueError(f"SHA256SUMS mismatch: {name}")
        found.add(name)
    if found != expected:
        raise ValueError("SHA256SUMS inventory differs")


def verify_markdown_links(package: Path) -> None:
    for path in package.rglob("*.md"):
        # Code samples are not executed or treated as reference hyperlinks.
        text = re.sub(r"```[\s\S]*?```", "", path.read_text(encoding="utf-8"))
        targets = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
        targets += [html.unescape(value) for _, value in re.findall(r'\b(?:href|src)\s*=\s*([\"\'])(.*?)\1', text)]
        for target in targets:
            if target.startswith(("#", "//")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                continue
            link = (path.parent / target.partition("#")[0]).resolve()
            if not link.is_relative_to(package.resolve()) or not link.exists():
                raise ValueError(f"Broken portable link: {path.relative_to(package)} -> {target}")


def verify_skill(name: str, dist: Path) -> dict:
    archive = dist / f"{name}.skill.zip"
    distribution = json.loads((dist / "manifest.json").read_text())
    source_hashes = {entry["path"]: entry["sha256"] for entry in distribution["sources"]}
    skill_record = next(entry for entry in distribution["skills"] if entry["skill"] == name)
    with tempfile.TemporaryDirectory(prefix="vds-bundle-") as temp:
        base = Path(temp)
        with zipfile.ZipFile(archive) as z:
            names = z.namelist()
            if len(names) != len(set(names)):
                raise ValueError("Duplicate ZIP entry")
            for member in z.infolist():
                assert_safe(base, member.filename)
                if member.file_size > 10 * 1024 * 1024 or member.is_dir():
                    raise ValueError("Unexpected ZIP member")
                if not member.filename.startswith(name + "/"):
                    raise ValueError("Unexpected ZIP root")
            z.extractall(base)
        package = base / name
        if len(list(package.rglob("SKILL.md"))) != 1:
            raise ValueError("Exactly one SKILL.md must be discoverable")
        snapshot = package / "references/system"
        manifest = json.loads((snapshot / "manifest.json").read_text())
        if manifest["version"] != VERSION or manifest["brand_baseline"] != BASELINE:
            raise ValueError("Snapshot version differs")
        snapshot_paths = set()
        for entry in manifest["files"]:
            path = assert_safe(snapshot, entry["path"])
            if entry["path"] in snapshot_paths or sha256(path) != entry["sha256"]:
                raise ValueError(f"Snapshot hash mismatch: {entry['path']}")
            if source_hashes.get(entry["path"]) != entry["source_sha256"]:
                raise ValueError(f"Snapshot source hash mismatch: {entry['path']}")
            snapshot_paths.add(entry["path"])
        actual_paths = {path.relative_to(snapshot).as_posix() for path in snapshot.rglob("*") if path.is_file()}
        if actual_paths != snapshot_paths | {"manifest.json"}:
            raise ValueError("Snapshot file inventory differs")
        entrypoint_paths = set()
        for entry in skill_record["entrypoints"]:
            path = assert_safe(package, entry["path"])
            if sha256(path) != entry["sha256"] or source_hashes.get(f"skills/{name}/{entry['path']}") != entry["source_sha256"]:
                raise ValueError(f"Skill entrypoint hash mismatch: {entry['path']}")
            entrypoint_paths.add(entry["path"])
        actual_outer = {path.relative_to(package).as_posix() for path in package.rglob("*") if path.is_file() and not path.is_relative_to(snapshot)}
        if actual_outer != entrypoint_paths:
            raise ValueError("Skill entrypoint inventory differs")
        verify_markdown_links(package)
        brief = base / "brief.json"
        brief.write_text(json.dumps(SMOKE_BRIEF, ensure_ascii=False), encoding="utf-8")
        environment = dict(os.environ)
        environment.pop("PYTHONPATH", None)
        environment["PYTHONDONTWRITEBYTECODE"] = "1"
        cli = package / "scripts/design.py"
        if not cli.is_file():
            raise ValueError("Portable entry CLI missing")
        def run(*args: str) -> str:
            process = subprocess.run([sys.executable, *map(str, args)], cwd=base, env=environment,
                                     text=True, capture_output=True)
            if process.returncode:
                raise ValueError(f"Portable command failed: {process.stderr or process.stdout}")
            return process.stdout
        report = json.loads(run(str(cli), "validate", str(brief), "--json"))
        if not report["valid"]:
            raise ValueError("Portable brief validation failed")
        resolved = json.loads(run(str(cli), "resolve", str(brief)))
        if resolved["brand_baseline"] != BASELINE or not resolved["assets"] or "figure" not in resolved:
            raise ValueError("Portable scope did not resolve its local dependencies")
        if Path(resolved["reference_root"]).resolve() != snapshot.resolve():
            raise ValueError("Portable resolver refers outside its snapshot")
        for asset in resolved["assets"]:
            if sha256(assert_safe(Path(resolved["reference_root"]), asset["path"])) != asset["sha256"]:
                raise ValueError("Portable original asset could not be used")
        figure = base / "smoke.fig.json"
        figure.write_text(json.dumps(SMOKE_FIGURE, ensure_ascii=False), encoding="utf-8")
        fig_cli = snapshot / resolved["figure"]["cli"]
        run(str(fig_cli), "validate", str(figure))
        output = base / "smoke.svg"
        run(str(fig_cli), "render", str(figure), "--format", "svg", "--output", str(output))
        if "<svg" not in output.read_text():
            raise ValueError("Portable SVG export missing")
        return {"skill": name, "snapshot_files": len(manifest["files"]), "outside_repository": True, "fig_svg": True}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skill", choices=SKILLS)
    args = parser.parse_args()
    try:
        verify_sums(ROOT / "dist")
        results = [verify_skill(name, ROOT / "dist") for name in ([args.skill] if args.skill else SKILLS)]
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        return 1
    print("PASS: checksums, portable references, local assets and SVG rendering outside repository")
    print(json.dumps(results, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
