#!/usr/bin/env python3
"""Build the local, dependency-free documentation reader with Pandoc."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import re
import shutil
import subprocess
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/yamaguchiyoshito/vivia-design-system"
SOURCE_DIRS = ("foundations", "brands", "media", "recipes", "assets", "tokens", "schema", "integrations", "examples", "governance", "docs", "skills", "adapters", "scripts", "designlib", "tests")
NAV = [
    ("はじめる", [("index.html", "vivia Design System"), ("docs/visual-guide.html", "図で学ぶデザイン規則"), ("docs/preview.html", "画面幅で見比べる"), ("docs/getting-started.html", "利用開始"), ("examples/index.html", "5媒体の基準作例"), ("docs/visual-dictionary.html", "視覚言語の辞書")]),
    ("制作条件", [("brands/vivia.html", "vivia."), ("brands/atlas.html", "atlas."), ("brands/play.html", "play."), ("brands/studio.html", "studio."), ("recipes/index.html", "認識を変える6つの操作")]),
    ("媒体から読む", [("media/website.html", "Webサイト"), ("media/ui.html", "製品UI"), ("media/article.html", "記事"), ("media/document.html", "文書"), ("media/slides.html", "スライド"), ("media/brand-asset.html", "ブランド素材"), ("media/figure.html", "図解")]),
    ("基盤を読む", [("foundations/visual-roles.html", "表現の4つの役割"), ("foundations/color.html", "色とトークン"), ("foundations/typography.html", "文字"), ("foundations/layout.html", "レイアウト"), ("foundations/motion.html", "モーション"), ("foundations/world-continuity.html", "世界の連続性"), ("media/world-motifs.html", "邂逅の形式"), ("docs/wandering-landscape-implementation.html", "散策の実装計画"), ("docs/shoreline-spatial-implementation.html", "波際の空間設計"), ("docs/shoreline-dynamic-implementation.html", "波際の時間設計"), ("docs/shoreline-memory-implementation.html", "波際の記憶"), ("docs/shoreline-liminal-implementation.html", "波際の実装計画"), ("foundations/accessibility.html", "アクセシビリティ"), ("assets/README.html", "原本資産")]),
    ("AIと運用", [("AGENTS.html", "AIの入口"), ("adapters/README.html", "AIへの導入"), ("skills/design-create/SKILL.html", "design-create"), ("skills/design-review/SKILL.html", "design-review"), ("integrations/fig/README.html", "FIGの固定版連携"), ("governance/current-spec.html", "現在有効な仕様"), ("governance/baseline-audit.html", "基準版の監査"), ("docs/verification.html", "検証記録"), ("CHANGELOG.html", "変更履歴")]),
]


def page_path(path: Path) -> Path:
    relative = path.relative_to(ROOT)
    return Path("index.html") if relative.as_posix() == "README.md" else relative.with_suffix(".html")


def document_source(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return re.sub(r"\A---\n.*?\n---\n", "", text, count=1, flags=re.S)


def title_of(source: str, default: str) -> str:
    match = re.search(r"^#\s+(.+)$", source, re.M)
    return re.sub(r"[*`_]", "", match.group(1)).strip() if match else default


def rewrite_links(fragment: str, source: Path) -> str:
    def link(match: re.Match) -> str:
        attr, quote, target = match.groups()
        parsed = urlsplit(html.unescape(target))
        if parsed.scheme or parsed.netloc or not parsed.path or parsed.path.startswith("/"):
            return match.group(0)
        path = parsed.path
        if path.endswith(".md"):
            resolved = (source.parent / path).resolve()
            if resolved == ROOT / "README.md":
                path = path[:-len("README.md")] + "index.html"
            elif resolved.is_file() and resolved.is_relative_to(ROOT):
                path = path[:-3] + ".html"
        suffix = ("?" + parsed.query if parsed.query else "") + ("#" + parsed.fragment if parsed.fragment else "")
        return f'{attr}={quote}{html.escape(path + suffix, quote=True)}{quote}'
    result = re.sub(r'(href|src)=([\"\'])([^\"\']+)\2', link, fragment)
    result = re.sub(r"(<table(?:\s[^>]*)?>.*?</table>)", r'<div class="table-scroll" tabindex="0" aria-label="表。必要に応じて横方向へスクロールできます">\1</div>', result, flags=re.S)
    result = re.sub(r"<p>(\s*<img\b[^>]*>\s*)</p>", r'<div class="diagram-scroll" tabindex="0" aria-label="図。横方向へスクロールできます">\1</div>', result)
    return result


def navigation(prefix: str, current: str) -> str:
    pieces = []
    for heading, items in NAV:
        links = ''.join(f'<a href="{prefix}{path}"'+(' aria-current="page"' if path == current else '')+f'>{html.escape(name)}</a>' for path, name in items)
        pieces.append(f'<section><p class="nav-group">{heading}</p>{links}</section>')
    return ''.join(pieces)


def home_hero(prefix: str, version: str) -> str:
    brands = [("vivia", "感覚をひらく", "FOREST"), ("atlas", "観測と接続", "PERCEPTION"), ("play", "知性で遊ぶ", "EXPERIENCE"), ("studio", "思考に形を", "CREATION")]
    strip = ''.join(f'<a class="brand-sample" data-brand="{brand}" href="brands/{brand}.html"><span class="micro">{label}</span><strong>{brand}.</strong><span>{description}</span></a>' for brand, description, label in brands)
    rows = [
        ("01", "ATLAS / INTERFACE", "断片を、観測する。", "検索し、並べ、関係をたどる。", "examples/01-atlas-ui/index.html"),
        ("02", "PLAY / ARTICLE", "並べると、違いが見える。", "比較から新しい問いへ進む記事。", "examples/02-play-article/index.html"),
        ("03", "STUDIO / SLIDES", "接続を、人に伝える。", "読む順序を投影のリズムへ変える。", "examples/03-studio-slides/index.html"),
        ("04", "VIVIA / COVER", "思考への入口をつくる。", "原本のロゴと余白で構成する表紙。", "examples/04-vivia-cover/cover.svg"),
        ("05", "FIG / DIAGRAM", "関係の意味を、保つ。", "観測・接続・表現を定義モデルとして描く。", "examples/05-figure/README.html"),
    ]
    examples = ''.join(f'<a class="example-row" href="{href}"><span class="example-no">{number}</span><span><span class="micro">{kicker}</span><strong>{title}</strong><span class="example-description">{description}</span></span><span aria-hidden="true">↗</span></a>' for number, kicker, title, description, href in rows)
    return f'''<section class="hero" aria-labelledby="hero-title">
<div><p class="micro">VIVIA DESIGN SYSTEM / {version}</p><h1 id="hero-title">思考に、<br><em>形を与える。</em></h1><p class="hero-copy">Web、記事、スライド、図解。<br>見本を比べ、意味と表情を使い分ける。</p><div class="hero-actions"><a class="primary-link" href="docs/visual-guide.html">図で学ぶ <span>↗</span></a><a class="text-link" href="#examples">動く作例を試す →</a></div></div>
<div class="identity-field"><img src="{prefix}assets/brand/concept-symbol-ivory.svg" alt="viviaの思想シンボル。五つの点と、その先の大きな第六点" width="220" height="220"><p class="identity-wordmark">vivia.</p><p class="identity-concept">morethan5</p><p>五感の、その先へ。</p></div>
</section><section class="brand-strip" aria-label="4つのブランド">{strip}</section>
<section class="learning-entry" aria-labelledby="learning-title"><div><p class="micro">VISUAL REFERENCE</p><h2 id="learning-title">見て、比べて、<br>使い分ける。</h2><p>囲い、色、余白、動き。<br>各ルールを図説と具体例で確かめる。</p><a class="primary-link" href="docs/visual-guide.html">図説から読み始める →</a></div><div class="learning-preview" aria-label="同じ囲いを役割で読み分ける静止見本"><div><p>説明の囲い</p><strong>何に含まれるか</strong><div class="preview-boundary"><span>ノート集</span><span class="preview-note">ノートA</span></div><small>囲いが集合への所属を表す。</small></div><div><p>操作の囲い</p><strong>何を選んだか</strong><div class="preview-selected">✓ ノートA<br>選択中</div><small>枠と文字が現在の選択を表す。</small></div></div></section>
<section class="example-section" id="examples"><div class="section-lead"><p class="micro">ONE STORY / FIVE EXPRESSIONS</p><h2>同じ題材、<br>五つの表現。</h2><p>ノートの断片から接続を発見し、<br>他者に伝える。</p></div><div class="example-list">{examples}</div></section>'''


def template(source: Path, fragment: str, title: str, version: str) -> str:
    output = page_path(source)
    depth = len(output.parts) - 1
    prefix = '../' * depth if depth else './'
    home = source == ROOT / 'README.md'
    source_relative = source.relative_to(ROOT).as_posix()
    lead = home_hero(prefix, version) if home else ''
    if home:
        fragment = re.sub(r'<h1\b[^>]*>.*?</h1>', '', fragment, count=1, flags=re.S)
        fragment = re.sub(r'<p><strong>思考に、形を与える。</strong></p>', '', fragment, count=1)
    document_class = 'document home-document' if home else 'document'
    return f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark"><meta name="description" content="viviaのブランド・媒体・出力先をつなぐ、人間とAIの共通制作規格。"><title>{html.escape(title)} | vivia Design System</title><link rel="icon" href="{prefix}assets/brand/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/vds.css"><link rel="stylesheet" href="{prefix}assets/site.css"><link rel="stylesheet" href="{prefix}assets/reference.css"></head>
<body data-brand="vivia"><a class="skip" href="#content">本文へ移動</a><header class="site-header"><a href="{prefix}index.html" class="site-brand"><img src="{prefix}assets/brand/logo-icon-ivory.svg" width="32" height="32" alt=""><span>vivia.</span><small>DESIGN SYSTEM</small></a><div><span class="site-version">v{version}</span><a href="{REPO}">GitHub ↗</a></div></header>
<div class="site-shell"><aside class="sidebar"><details class="nav-disclosure" open><summary>参照ドキュメント</summary><div class="nav-inner"><label for="doc-search">文書を検索</label><input id="doc-search" type="search" placeholder="ロゴ、モーション、記事…" autocomplete="off"><div id="search-results" aria-live="polite"></div><nav aria-label="ドキュメント">{navigation(prefix, output.as_posix())}</nav></div></details></aside>
<main id="content" class="{'home-main' if home else 'reader-main'}">{lead}<article class="{document_class}">{fragment}</article><footer class="site-footer"><span>vivia Design System / {version}</span><a href="{REPO}/blob/main/{source_relative}">正本のMarkdown ↗</a></footer></main></div><script src="{prefix}assets/search-data.js"></script><script src="{prefix}assets/search.js" data-prefix="{prefix}"></script></body></html>'''


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', default='site')
    args = parser.parse_args()
    out = (ROOT / args.out).resolve()
    if not (out == ROOT / 'site' or out.is_relative_to(ROOT / 'build')):
        raise SystemExit('Site output must be site/ or a directory under build/.')
    if not shutil.which('pandoc'):
        raise SystemExit('Pandoc is required to build the documentation site.')
    css = ROOT / 'dist/vds.css'
    if not css.is_file():
        raise SystemExit('Build design tokens before the site: dist/vds.css is missing.')
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    version = (ROOT / 'VERSION').read_text().strip()
    sources = [ROOT / name for name in ['README.md', 'AGENTS.md', 'CLAUDE.md', 'CHANGELOG.md', 'CONTRIBUTING.md']]
    for directory in SOURCE_DIRS:
        parent = ROOT / directory
        if not parent.exists():
            continue
        for source in sorted(parent.rglob('*')):
            if not source.is_file() or any(part in {'__pycache__', '.git'} for part in source.parts):
                continue
            if source.suffix == '.md':
                sources.append(source)
            else:
                target = out / source.relative_to(ROOT)
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(source, target)
    for filename in ['LICENSE', 'VERSION', 'requirements.txt']:
        shutil.copyfile(ROOT / filename, out / filename)
    assets = out / 'assets'
    assets.mkdir(exist_ok=True)
    for source in (ROOT / 'web/assets').glob('*'):
        if source.is_file():
            shutil.copyfile(source, assets / source.name)
    shutil.copyfile(css, assets / 'vds.css')
    searches = []
    for source in sorted(set(sources)):
        if not source.is_file():
            continue
        markdown = document_source(source)
        title = title_of(markdown, source.stem)
        result = subprocess.run(['pandoc', '--from=gfm', '--to=html5', '--wrap=none'], input=markdown, text=True, check=True, capture_output=True)
        fragment = rewrite_links(result.stdout, source)
        destination = out / page_path(source)
        if destination.exists() and source.name == 'index.md':
            raise SystemExit(f'Markdown page would overwrite an example: {destination}')
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(template(source, fragment, title, version), encoding='utf-8')
        plain = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', fragment))
        searches.append({'title':title, 'path':page_path(source).as_posix(), 'text':html.unescape(plain)})
    script = 'window.VDS_SEARCH=' + json.dumps(searches, ensure_ascii=False).replace('<', '\\u003c') + ';\n'
    (assets / 'search-data.js').write_text(script, encoding='utf-8')
    (out / '.nojekyll').write_text('')
    print(f'Site: {len(searches)} documentation pages plus five interactive/vector examples; local assets and offline search')


if __name__ == '__main__':
    main()
