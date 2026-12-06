#!/usr/bin/env python3
"""Check source integrity, scoped references, examples, contrast and site links."""

from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from designlib.core import BASELINE, VERSION, contrast_report, fig_integrity_issues, generate_css, load_brief, read_json, registry_issues, sha256, validate_brief


class Page(HTMLParser):
    def __init__(self, html: str):
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.feed(html)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        for name in ("href", "src"):
            if values.get(name):
                self.links.append(values[name])


def source_links(root: Path) -> list[str]:
    errors = []
    ignored = {"site", "dist", "build", ".git", "node_modules"}
    for path in root.rglob("*.md"):
        if any(part in ignored for part in path.relative_to(root).parts):
            continue
        text = re.sub(r"```[\s\S]*?```", "", path.read_text(encoding="utf-8"))
        targets = re.findall(r"!?\[[^\]]*\]\(([^)]+)\)", text)
        targets += [html.unescape(value) for _, value in re.findall(r'\b(?:href|src)\s*=\s*([\"\'])(.*?)\1', text)]
        for target in targets:
            parts = urlsplit(target)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            destination = (path.parent / unquote(parts.path)).resolve()
            if not destination.is_relative_to(root.resolve()) or not destination.exists():
                errors.append(f"Broken reference: {path.relative_to(root)} -> {target}")
    return errors


def site_links(site: Path) -> list[str]:
    if not site.is_dir():
        return ["Missing site; run scripts/build.py --all"]
    pages = {path.resolve(): Page(path.read_text(encoding="utf-8")) for path in site.rglob("*.html")}
    errors = []
    for path, page in pages.items():
        for target in page.links:
            parts = urlsplit(target)
            if parts.scheme or parts.netloc:
                continue
            destination = (path.parent / unquote(parts.path)).resolve() if parts.path else path
            if destination.is_dir():
                destination /= "index.html"
            if not destination.is_relative_to(site.resolve()) or not destination.exists():
                errors.append(f"Site link missing: {path.relative_to(site)} -> {target}")
            elif parts.fragment and destination in pages and unquote(parts.fragment) not in pages[destination].ids:
                errors.append(f"Site anchor missing: {path.relative_to(site)} -> {target}")
    return errors


def rule_ids(root: Path) -> tuple[dict[str, Path], list[str]]:
    definitions: dict[str, Path] = {}
    errors = []
    paths = [p for folder in ["foundations", "brands", "media", "recipes", "governance"] for p in (root / folder).rglob("*.md")]
    paths += [root / "integrations/fig/README.md"]
    for path in paths:
        if not path.is_file():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("#"):
                continue
            for rule in re.findall(r"\bVDS-[A-Z]+-\d{3}\b", line):
                if rule in definitions:
                    errors.append(f"Duplicate rule {rule}: {definitions[rule]} and {path}")
                definitions[rule] = path
    if not definitions:
        errors.append("No normative rule definitions")
    return definitions, errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", action="store_true")
    args = parser.parse_args()
    errors: list[str] = []
    if (ROOT / "VERSION").read_text().strip() != VERSION:
        errors.append("VERSION differs from runtime")
    tokens = read_json(ROOT / "tokens/design-tokens.json")
    baseline = read_json(ROOT / "tokens/baseline-v0.4.18.json")
    if tokens["version"] != VERSION or tokens["brand_baseline"] != BASELINE:
        errors.append("Token version/baseline differs")
    if tokens["primitives"]["brands"] != baseline["brands"]:
        errors.append("Baseline brand primitive values changed")
    if sha256(ROOT / "tokens/baseline-v0.4.18.json") != tokens["baseline_tokens_sha256"]:
        errors.append("Baseline token snapshot hash mismatch")
    if read_json(ROOT / "schema/routing.json")["version"] != VERSION:
        errors.append("Routing version differs")
    errors += [f"{issue.code} {issue.path}: {issue.message}" for issue in registry_issues() + fig_integrity_issues()]
    errors += source_links(ROOT)
    rules, rule_errors = rule_ids(ROOT)
    errors += rule_errors
    contrast = contrast_report()
    errors += [f"Contrast failed: {row}" for row in contrast if not row["pass"]]
    briefs = sorted((ROOT / "examples").rglob("brief.json")) + sorted((ROOT / "examples").rglob("brief.yaml"))
    for path in briefs:
        errors += [f"{path.relative_to(ROOT)}: {issue.code} {issue.message}" for issue in validate_brief(load_brief(path))]
    figures = sorted((ROOT / "examples").rglob("*.fig.json"))
    for path in figures:
        result = subprocess.run([sys.executable, str(ROOT / "integrations/fig/vendor/scripts/fig.py"), "validate", str(path)], text=True, capture_output=True)
        if result.returncode:
            errors.append(result.stdout + result.stderr)
    css = ROOT / "dist/vds.css"
    if css.exists() and css.read_text() != generate_css():
        errors.append("Generated CSS is stale")
    if args.site:
        errors += site_links(ROOT / "site")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"PASS: {len(rules)} normative rule IDs, {len(briefs)} briefs, {len(figures)} FIG inputs, {len(contrast)} contrast pairs")
    print("PASS: baseline primitives, approved assets, pinned FIG runtime, versions and reference links" + (", site links" if args.site else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
