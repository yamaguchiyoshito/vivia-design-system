#!/usr/bin/env python3
"""Build design tokens, reference documents and self-contained skill snapshots."""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from designlib.core import BASELINE, VERSION, generate_css, sha256

REPO_URL = "https://github.com/yamaguchiyoshito/vivia-design-system"
SKILLS = ("design-create", "design-review")
SNAPSHOT_DIRS = ("foundations", "brands", "media", "recipes", "governance", "tokens", "schema", "designlib", "assets", "integrations")
EXTRA_FILES = ("VERSION", "LICENSE", "requirements.txt", "scripts/design.py")
LINK = re.compile(r'(?<!!)\[([^\]]+)\]\(([^)]+)\)|!\[([^\]]*)\]\(([^)]+)\)')
HTML_LINK = re.compile(r'\b(href|src)\s*=\s*([\"\'])([^\"\']*)\2')


def json_text(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def source_files() -> list[Path]:
    files: set[Path] = set()
    for folder in SNAPSHOT_DIRS:
        files.update(path for path in (ROOT / folder).rglob("*") if path.is_file())
    for name in EXTRA_FILES:
        path = ROOT / name
        if path.is_file():
            files.add(path)
    for folder in ("docs", "adapters"):
        files.update(path for path in (ROOT / folder).rglob("*.md") if path.is_file())
    # Research samples are included as optional references, not normative routes.
    lab = ROOT / "examples/morphology-lab"
    if lab.is_dir():
        files.update(path for path in lab.iterdir() if path.is_file())
    forms = ROOT / "examples/form-studies"
    if forms.is_dir():
        files.update(path for path in forms.iterdir() if path.is_file())
    figure_example = ROOT / "examples/05-figure"
    if figure_example.is_dir():
        files.update(path for path in figure_example.iterdir() if path.is_file())
    return sorted(path for path in files if "__pycache__" not in path.parts and path.suffix != ".pyc" and path.name != "SKILL.md")


def external_link(source: Path, target: str) -> str:
    file, separator, fragment = target.partition("#")
    absolute = (source.parent / file).resolve()
    try:
        relative = absolute.relative_to(ROOT).as_posix()
    except ValueError:
        raise ValueError(f"Reference outside repository: {source}: {target}")
    return f"{REPO_URL}/blob/v{VERSION}/{relative}" + (f"#{fragment}" if separator else "")


def rewrite_links(content: str, source: Path, included: set[Path], *, skill: bool = False) -> str:
    def resolve(target: str) -> str:
        if not target or target.startswith(("#", "//")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
            return target
        file, separator, fragment = target.partition("#")
        destination = (source.parent / file).resolve()
        if skill and destination.is_relative_to(source.parent) and destination.is_file():
            return target
        if destination in included:
            if skill:
                return "references/system/" + destination.relative_to(ROOT).as_posix() + (f"#{fragment}" if separator else "")
            return target
        return external_link(source, target)

    def replace(match: re.Match) -> str:
        image = match.group(3) is not None
        label, target = (match.group(3), match.group(4)) if image else (match.group(1), match.group(2))
        new = resolve(target)
        return ("!" if image else "") + f"[{label}]({new})"
    def replace_html(match: re.Match) -> str:
        attr, quote, target = match.groups()
        return f'{attr}={quote}{html.escape(resolve(html.unescape(target)), quote=True)}{quote}'
    return HTML_LINK.sub(replace_html, LINK.sub(replace, content))


def build_reference(files: list[Path], dist: Path) -> None:
    documents = [path for path in files if path.suffix == ".md"]
    anchors = {path.resolve(): "doc-" + re.sub(r"[^a-z0-9]+", "-", path.relative_to(ROOT).with_suffix("").as_posix().lower()).strip("-") for path in documents}
    lines = ["# vivia Design System — Portable Reference", "",
             f"規格版: {VERSION} / ブランド基準: {BASELINE} / FIG: 0.1.0", "",
             "この資料は正本から生成した参照用の写しです。現行規則・適用範囲と履歴を区別し、必要なブランドと媒体を選んでください。", "",
             "## 目次", ""]
    for path in documents:
        relative = path.relative_to(ROOT).as_posix()
        lines.append(f"- [{relative}](#{anchors[path.resolve()]})")
    for path in documents:
        def replace(match: re.Match) -> str:
            image = match.group(3) is not None
            label, target = (match.group(3), match.group(4)) if image else (match.group(1), match.group(2))
            if target.startswith(("#", "//")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                return match.group(0)
            destination = (path.parent / target.partition("#")[0]).resolve()
            new = "#" + anchors[destination] if destination in anchors else external_link(path, target)
            return ("!" if image else "") + f"[{label}]({new})"
        relative = path.relative_to(ROOT).as_posix()
        def replace_html(match: re.Match) -> str:
            attr, quote, target = match.groups()
            target = html.unescape(target)
            if not target or target.startswith(("#", "//")) or re.match(r"^[A-Za-z][A-Za-z0-9+.-]*:", target):
                return match.group(0)
            destination = (path.parent / target.partition("#")[0]).resolve()
            new = "#" + anchors[destination] if destination in anchors else external_link(path, target)
            if attr == "src":
                new = new.replace("https://github.com/yamaguchiyoshito/vivia-design-system/blob/", "https://raw.githubusercontent.com/yamaguchiyoshito/vivia-design-system/")
            return f'{attr}={quote}{html.escape(new, quote=True)}{quote}'
        body = HTML_LINK.sub(replace_html, LINK.sub(replace, path.read_text(encoding="utf-8")))
        lines += ["", "---", "", f'<a id="{anchors[path.resolve()]}"></a>', "", f"## Source: {relative}", "", body]
    (dist / "vivia-reference.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def zip_deterministic(folder: Path, destination: Path) -> None:
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in sorted(folder.rglob("*")):
            if not path.is_file():
                continue
            name = folder.name + "/" + path.relative_to(folder).as_posix()
            info = zipfile.ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            archive.writestr(info, path.read_bytes(), compresslevel=9)


def build_skill(name: str, files: list[Path], dist: Path) -> dict:
    source = ROOT / "skills" / name
    if not (source / "SKILL.md").is_file():
        raise FileNotFoundError(f"Missing skill source: skills/{name}/SKILL.md")
    destination = dist / name
    if destination.exists():
        shutil.rmtree(destination)
    snapshot = destination / "references/system"
    snapshot.mkdir(parents=True)
    included = {path.resolve() for path in files}
    records = []
    for path in files:
        relative = path.relative_to(ROOT)
        output = snapshot / relative
        output.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix == ".md":
            output.write_text(rewrite_links(path.read_text(encoding="utf-8"), path, included), encoding="utf-8")
        else:
            output.write_bytes(path.read_bytes())
        records.append({"path": relative.as_posix(), "source_sha256": sha256(path), "sha256": sha256(output)})
    # Preserve the pinned FIG lock: its content already uses fixed upstream links.
    # No SKILL.md is part of the shared reference snapshot.
    (snapshot / "manifest.json").write_text(json_text({"version": VERSION, "brand_baseline": BASELINE,
        "source_repository": REPO_URL, "source_ref": f"v{VERSION}", "files": records}), encoding="utf-8")
    skill_file = source / "SKILL.md"
    (destination / "SKILL.md").write_text(rewrite_links(skill_file.read_text(encoding="utf-8"), skill_file, included, skill=True), encoding="utf-8")
    for folder in ("agents", "scripts"):
        if (source / folder).is_dir():
            shutil.copytree(source / folder, destination / folder, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if sum(1 for _ in destination.rglob("SKILL.md")) != 1:
        raise ValueError(f"{name}: distribution must have exactly one discoverable SKILL.md")
    zip_deterministic(destination, dist / f"{name}.skill.zip")
    entrypoints = []
    for path in sorted(source.rglob("*")):
        if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc":
            packaged = destination / path.relative_to(source)
            if packaged.is_file():
                entrypoints.append({"path": path.relative_to(source).as_posix(),
                                    "source_sha256": sha256(path), "sha256": sha256(packaged)})
    return {"skill": name, "snapshot_files": len(records), "path": f"{name}.skill.zip", "entrypoints": entrypoints}


def build_bundle(dist: Path) -> None:
    files = source_files()
    build_reference(files, dist)
    skills = [build_skill(name, files, dist) for name in SKILLS]
    outputs = ["vds.css", "vivia-reference.md"] + [f"{name}.skill.zip" for name in SKILLS]
    sources = files + [path for name in SKILLS for path in (ROOT / "skills" / name).rglob("*")
                       if path.is_file() and "__pycache__" not in path.parts and path.suffix != ".pyc"]
    manifest = {"version": VERSION, "brand_baseline": BASELINE, "figure_spec": "fig-design-system@0.1.0",
                "source_repository": REPO_URL, "source_ref": f"v{VERSION}", "skills": skills,
                "sources": [{"path": path.relative_to(ROOT).as_posix(), "sha256": sha256(path)} for path in sorted(sources)],
                "artifacts": [{"path": name, "sha256": sha256(dist / name), "bytes": (dist / name).stat().st_size} for name in outputs]}
    (dist / "manifest.json").write_text(json_text(manifest), encoding="utf-8")
    sums = "".join(f"{sha256(dist / name)}  {name}\n" for name in outputs + ["manifest.json"])
    (dist / "SHA256SUMS").write_text(sums, encoding="utf-8")
    print(f"Bundle: {len(files)} shared reference files; two isolated skills, Markdown, CSS and hashes")


def main() -> int:
    parser = argparse.ArgumentParser(description="Build vivia design distribution")
    parser.add_argument("--all", action="store_true")
    parser.add_argument("--tokens", action="store_true")
    parser.add_argument("--bundle", action="store_true")
    parser.add_argument("--site", action="store_true")
    args = parser.parse_args()
    if not any(vars(args).values()):
        parser.error("Choose --all, --tokens, --bundle or --site")
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    (dist / "vds.css").write_text(generate_css(), encoding="utf-8")
    print("Tokens: generated dist/vds.css from the four brand definitions")
    if args.all:
        example_builder = ROOT / "scripts/build_examples.py"
        if example_builder.is_file():
            subprocess.run([sys.executable, str(example_builder)], cwd=ROOT, check=True)
    if args.all or args.bundle:
        build_bundle(dist)
    if args.all or args.site:
        site_builder = ROOT / "scripts/build_site.py"
        if not site_builder.is_file():
            raise FileNotFoundError("scripts/build_site.py is required for site generation")
        subprocess.run([sys.executable, str(site_builder), "--out", "site"], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
