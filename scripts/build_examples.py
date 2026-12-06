#!/usr/bin/env python3
"""Regenerate examples from the shared story, exact brand original and pinned FIG CLI."""
from __future__ import annotations

import argparse
import base64
import hashlib
import html
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples"


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def validate_story(story: dict) -> None:
    if story.get("status") != "fictional-teaching-material":
        raise ValueError("Examples require explicitly fictional teaching material.")
    notes = story["notes"]
    ids = [note["id"] for note in notes]
    if ids != ["N01", "N02", "N03", "N04"]:
        raise ValueError("The four reference notes must keep their stable IDs and order.")
    for note in notes:
        for key in ("title", "kind", "domain", "text", "lens", "retained", "background", "reflection"):
            if not isinstance(note.get(key), str) or not note[key].strip():
                raise ValueError(f"{note['id']} requires a nonempty {key}.")
        if not isinstance(note.get("tags"), list) or not all(isinstance(tag, str) for tag in note["tags"]):
            raise ValueError(f"{note['id']} requires string tags.")
    for relation in story["relations"]:
        if relation["type"] != "association" or relation["source"] not in ids or relation["target"] not in ids:
            raise ValueError("A note relation must be an undirected association between known notes.")
    hypothesis = story["hypothesis"]
    if hypothesis["id"] != "H01" or hypothesis["status"] != "unverified" or set(hypothesis["basis"]) != set(ids):
        raise ValueError("H01 must remain an unverified hypothesis based on the four notes.")
    # The reading and projection versions are hand-edited native text. Guard the
    # shared quotations and hypothesis against an accidental editorial drift.
    from html.parser import HTMLParser

    class Text(HTMLParser):
        def __init__(self):
            super().__init__()
            self.parts: list[str] = []
        def handle_data(self, data: str) -> None:
            self.parts.append(data)

    for relative in ("02-play-article/index.html", "03-studio-slides/index.html"):
        parser = Text()
        parser.feed((EXAMPLES / relative).read_text(encoding="utf-8"))
        text = "".join(part.strip() for part in parser.parts)
        for note in notes[1:3]:
            for key in ("title", "text", "lens", "retained", "background"):
                if note[key] not in text:
                    raise ValueError(f"{relative} must preserve {note['id']}.{key}: {note[key]}")
        if hypothesis["text"] not in text:
            raise ValueError(f"{relative} must preserve H01 text.")


def build_story(story: dict) -> Path:
    data = json.dumps(story, ensure_ascii=False, indent=2).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    (EXAMPLES / "story-data.js").write_text("// Generated from story.json. Edit the JSON, then run scripts/build_examples.py.\n'use strict';\nwindow.VIVIA_STORY = " + data + ";\n", encoding="utf-8")
    graph = {
        "spec_version": "0.1.0", "id": "notes-associations",
        "title": "ノートを比較の観点で結ぶ",
        "question": "どのノートを、何の観点で比べるか。",
        "takeaway": "関係線は編集上の比較対象を示し、因果関係や類似度を示さない。",
        "alt": "街路樹の影と舞台の照明は光の向きで比較する。地図の縮尺と舞台の照明は残す情報で比較する。比較のための問いを街路樹の影と地図の縮尺へ関係付ける。すべて方向のない編集上の関連である。",
        "caption": "教材用の架空ノートを探索するために定義した関連。UIではノートを操作ボタンとして表示する。位置と線の長さに数量的な意味はない。",
        "pattern": "network", "representation": "conceptual", "profile": "default", "layout": {"direction": "LR"},
        "epistemic": {"claim": "definition", "status": "not_applicable", "sources": []},
        "nodes": [{"id": note["id"].lower(), "label": note["title"], "kind": "artifact"} for note in story["notes"]],
        "relations": [{"id": f"association-{i}", "source": relation["source"].lower(), "target": relation["target"].lower(), "type": "association", "label": relation["label"]} for i, relation in enumerate(story["relations"], 1)],
        "sources": [],
        "notes": ["原文と関係の正本は examples/story.json。ノートの ID は FIG-IR の文字規則に合わせて小文字に写像する。", "UIのボタン形状と選択色は操作状態を示す。情報を述べる関連は FIG の association を保持する。"]
    }
    target = EXAMPLES / "01-atlas-ui/relations.fig.json"
    write_json(target, graph)
    return target


def build_cover(story: dict) -> None:
    source = ROOT / "assets/brand/concept-symbol-ivory.svg"
    raw = source.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    embedded = base64.b64encode(raw).decode("ascii")
    # Exact vector layout: the original B01-R1 is embedded byte for byte. Its
    # six points are not redrawn, reordered, connected, cropped or animated.
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="cover-title cover-desc">
<title id="cover-title">{html.escape(story["title"])} — vivia.</title>
<desc id="cover-desc">濃いForestの背景に、断片のあいだに、問いを置く。という見出し。右側に採用済みB01-R1思想シンボル。ノートを観測し比較して表現する教材の表紙。シンボルの点はデータを表さない。</desc>
<metadata>vivia Design System 0.1.0; brand baseline vivia-v0.4.18; story notes-to-expression; original assets/brand/concept-symbol-ivory.svg; sha256 {digest}; size 1200x630; safe area 64px.</metadata>
<rect width="1200" height="630" fill="#192822"/>
<g fill="none" stroke="#526050" stroke-width="1" opacity="0.40" aria-hidden="true">
<ellipse cx="1138" cy="361" rx="270" ry="362" transform="rotate(21 1138 361)"/>
<ellipse cx="1138" cy="361" rx="322" ry="414" transform="rotate(21 1138 361)"/>
</g>
<path d="M64 104H1136" stroke="#7B8577" stroke-opacity=".55" stroke-width="1"/>
<text x="64" y="70" fill="#F1EEE5" font-family="Georgia, 'Times New Roman', serif" font-size="40" letter-spacing="-1.8">vivia.</text>
<text x="1136" y="67" fill="#BBC4B3" font-family="'Noto Sans CJK JP', 'Hiragino Kaku Gothic ProN', sans-serif" font-size="12" letter-spacing="2" text-anchor="end">NOTES TO EXPRESSION</text>
<g fill="#F1EEE5" font-family="'Noto Serif CJK JP', 'Yu Mincho', 'Hiragino Mincho ProN', serif" font-size="62" font-weight="400" letter-spacing="1.5">
<text x="64" y="267">断片のあいだに、</text>
<text x="64" y="365">問いを置く。</text>
</g>
<text x="67" y="438" fill="#BBC4B3" font-family="'Noto Sans CJK JP', 'Hiragino Kaku Gothic ProN', sans-serif" font-size="17" letter-spacing="1.1">観測する。比べる。伝える形をつくる。</text>
<rect x="869" y="188" width="222" height="222" fill="#192822"/>
<image x="894" y="213" width="172" height="172" href="data:image/svg+xml;base64,{embedded}"/>
<text x="980" y="448" text-anchor="middle" fill="#F1EEE5" font-family="Georgia, 'Times New Roman', serif" font-size="19" letter-spacing="1.2">morethan5</text>
<path d="M64 533H1136" stroke="#7B8577" stroke-opacity=".55" stroke-width="1"/>
<text x="64" y="576" fill="#BBC4B3" font-family="'Noto Sans CJK JP', 'Hiragino Kaku Gothic ProN', sans-serif" font-size="13" letter-spacing="1">五感の、その先へ。</text>
<text x="1136" y="576" fill="#BBC4B3" font-family="'Noto Sans CJK JP', 'Hiragino Kaku Gothic ProN', sans-serif" font-size="11" text-anchor="end" letter-spacing="1.2">ONE STORY / FIVE EXPRESSIONS</text>
</svg>
'''
    (EXAMPLES / "04-vivia-cover/cover.svg").write_text(svg, encoding="utf-8")
    write_json(EXAMPLES / "04-vivia-cover/source.json", {
        "title": story["title"], "story_id": story["id"], "purpose": "concept-cover",
        "size": {"width": 1200, "height": 630, "unit": "px", "safe_area": 64},
        "background": "#192822", "foreground": "#F1EEE5",
        "identity": {"symbol": "B01-R1", "source": "../../assets/brand/concept-symbol-ivory.svg", "sha256": digest, "embedding": "unchanged-bytes-base64"},
        "atmosphere": "二つの軌道は雰囲気表現。関係・数値・因果を表さない。シンボルには接続しない。",
        "fonts": ["Noto Serif CJK JP", "Noto Sans CJK JP", "Georgia"],
        "content": "教材用の架空ストーリーを紹介する表紙。効果・成果の実証値を含まない。",
        "print": "RGB SVG。商業印刷用のCMYK・塗り足し・色校正は本作例の対象外。"
    })


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fig-cli", type=Path, default=ROOT / "integrations/fig/vendor/scripts/fig.py")
    args = parser.parse_args()
    story = json.loads((EXAMPLES / "story.json").read_text(encoding="utf-8"))
    validate_story(story)
    graph = build_story(story)
    build_cover(story)
    fig = EXAMPLES / "05-figure/example.fig.json"
    for source in (graph, fig):
        subprocess.run([sys.executable, str(args.fig_cli), "validate", str(source)], check=True, cwd=ROOT)
    for format_, filename in (("svg", "figure.svg"), ("table", "figure.table.md")):
        subprocess.run([sys.executable, str(args.fig_cli), "render", str(fig), "--format", format_, "--output", str(fig.parent / filename)], check=True, cwd=ROOT)
    print("Examples: shared story, UI relation model, original-asset cover, validated FIG SVG and relation table regenerated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
