#!/usr/bin/env python3
"""Versioned brief validation and scope resolution, with no online access."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from designlib import DesignError, load_brief, resolve_brief, validate_brief


def write_atomic(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(dir=path.parent, prefix=".vds-", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="vivia Design System: 制作ブリーフの検査と参照の解決")
    sub = parser.add_subparsers(dest="command", required=True)
    validate = sub.add_parser("validate", help="形式、媒体の組合せ、参照、原本ハッシュを検査")
    validate.add_argument("brief")
    validate.add_argument("--json", action="store_true")
    resolve = sub.add_parser("resolve", help="読むべき規則、使う資産、トークン、制作・レビュー手順を出力")
    resolve.add_argument("brief")
    resolve.add_argument("--output", help="JSON出力先。省略または - は標準出力")
    args = parser.parse_args(argv)
    try:
        brief = load_brief(args.brief)
        if args.command == "validate":
            issues = validate_brief(brief)
            report = {"path": str(args.brief), "valid": not issues, "issues": [issue.to_dict() for issue in issues],
                      "scope": "構造・組合せ・参照・原本。内容の真偽と視覚品質は別途レビュー。"}
            if args.json:
                print(json.dumps(report, ensure_ascii=False, indent=2))
            else:
                print(("PASS " if not issues else "FAIL ") + str(args.brief))
                for issue in issues:
                    print(f"{issue.code} {issue.path}: {issue.message}")
            return int(bool(issues))
        result = json.dumps(resolve_brief(brief), ensure_ascii=False, indent=2) + "\n"
        if not args.output or args.output == "-":
            print(result, end="")
        else:
            write_atomic(Path(args.output), result)
        return 0
    except (DesignError, OSError, ValueError) as exc:
        if args.command == "validate" and args.json:
            print(json.dumps({"valid": False, "issues": [{"code": "VD-PARSE-001", "path": "$", "message": str(exc)}]}, ensure_ascii=False, indent=2))
        else:
            print(str(exc), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
