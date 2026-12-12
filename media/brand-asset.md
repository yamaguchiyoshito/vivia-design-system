# ブランド素材を制作する

**規格版：0.12.0。指定：`artifact: brand-asset`。** 表紙、OGP、サムネイル、アイコン、ブランドの思想を伝える静止素材に適用する。

<section class="reference-example" aria-labelledby="ex-media-brand-asset">
<p class="sample-label">素材の見本 · 識別と思想表現</p>
<h2 class="example-heading" id="ex-media-brand-asset">置く場所に合わせて、原本を選ぶ</h2>
<div class="example-grid">
<div class="specimen">
<p class="sample-label">A01 · 一覧で誰の制作かを示す</p>
<div style="display:flex;align-items:center;gap:16px;border-top:1px solid #C6CEC0;border-bottom:1px solid #C6CEC0;padding:20px 0;margin:24px 0"><img src="../assets/brand/logo-icon-dark.svg" width="48" height="48" alt="A01の原本。セリフ体のvと点"><div><p style="font-size:20px;margin:0">vivia. 制作ノート</p><p class="sample-note" style="margin:4px 0 0">記事の発行元 / 静止見本</p></div></div>
<p><strong>見る場所：</strong>48pxの原本と名称を組にする。アイコンの内側余白を切り取らず、本文とは別に置く。</p>
</div>
<div class="specimen" style="background:#192822;color:#F1EEE5;--sample-muted:#B9C8AE">
<p class="sample-label" style="color:#B9C8AE">B01-R1 · 思想を伝える表紙</p>
<div style="padding:24px 12px;border:1px dashed #B9C8AE;margin:20px 0"><img src="../assets/brand/concept-symbol-ivory.svg" width="80" height="80" alt="B01-R1原本。五つの点と大きな第六点" style="display:block;margin-bottom:24px"><p style="font:26px/1.6 Georgia,'Yu Mincho',serif;margin:0">思考に、<br>形を与える。</p></div>
<p class="sample-note" style="color:#B9C8AE">破線は、タイトルとシンボルを収める編集用の安全領域。完成物には含めない。</p>
</div>
</div>
<p class="example-reading"><strong>①用途：</strong>識別か思想かを先に決める。<strong>②形：</strong>原本を比例拡縮する。<strong>③切抜き：</strong>比率が変わるときは、タイトルとシンボルを配置し直す。この見本の破線は所属を説明するFIGの囲いではない。</p>
<p><a href="../examples/04-vivia-cover/cover.svg">1200×630の完成表紙を開く</a> · <a href="../assets/README.md">背景別の原本見本を見る</a> · 対応する規則：VDS-AST-001〜003。</p>
</section>

## VDS-AST-001 — 識別と思想表現を使い分ける

必須：識別にはA01、思想を伝える場にはB01-R1を使う。[viviaのブランド規則](../brands/vivia.md)と`assets/registry.json`を参照し、原本の形・比率・内側余白を維持する。通常の制作は採用済み資産の配置であり、ロゴの再設計を含めない。

## VDS-AST-002 — 出力条件とトリミングを決める

必須：縦横比、制作寸法、用途、背景、文字を置く安全領域を記録する。比率違いは単純な中央切り抜きで済ませず、ロゴ・主題・タイトルが欠けないか確認する。小さいアイコンは実表示サイズで識別できるか確認する。

推奨：SVGなどの編集可能な原本と、用途に必要な書き出しを分けて保持する。文字は画像・写真と別の要素として配置する。

## VDS-AST-003 — 素材の来歴と採用状態を残す

必須：元素材、生成由来、利用条件、試作・採用済みの状態を記録する。基準版に含まれている写真や参考画像を、正式に採用した資産と自動的に扱わない。外部参考作品をそのまま転載しない。参照用スクリーンショットを実装画像として貼り付けない。

**制作物**：編集可能なSVG等、必要な書き出し、使用資産の記録、寸法・背景条件、確認結果。v0.1.0はロゴ原本と静止表紙の制作見本を扱い、新しい写真シリーズや商業印刷の入稿データを自動生成しない。

**正例**：原本SVGを正しい余白で表紙へ配置する。**反例**：B01-R1の第六点を見栄えのため星へ置き換える。

**基準版の根拠**：`rules/03-art-direction.md`、`08-logo-identity.md`。
