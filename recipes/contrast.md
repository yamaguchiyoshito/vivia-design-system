# Contrast — 比較する

**指定：`intent: contrast`。** 同じ点と違う点を、共通する軸で読み取る制作に使う。


<section class="reference-example">
<p class="sample-label">図で理解する · 架空の教材</p>
<h2>「何が違うか」を、同じ欄で比べる</h2>
<p>N02「地図の縮尺」と N03「舞台の照明」を、変える条件・残す対象・背景に置く情報の三つで並べる。ここでは優劣を決めない。</p>
<div class="example-grid"><div class="specimen "><p class="sample-label">比較対象 N02</p><p class="sample-title">地図の縮尺</p><p><span class="sample-chip">① 変える条件</span><br>移動の目的</p><p><span class="sample-chip">② 残す対象</span><br>同じ街</p><p><span class="sample-chip">③ 背景に置く情報</span><br>その目的に使わない情報</p></div><div class="specimen "><p class="sample-label">比較対象 N03</p><p class="sample-title">舞台の照明</p><p><span class="sample-chip">① 変える条件</span><br>照明を向ける場所</p><p><span class="sample-chip">② 残す対象</span><br>同じ場面</p><p><span class="sample-chip">③ 背景に置く情報</span><br>暗がりに残る部分</p></div></div><p class="sample-note">見本は同じ見出し・順序・説明量で揃える。対象も現象も異なるため、同じ原因で起きるとは結論しない。</p>
<p class="example-reading"><strong>正例：</strong>①と①、②と②、③と③を往復して読む。<strong>誤読例：</strong>地図には目的・機能・効果を詳しく書き、照明には名称だけを書く。その並べ方では、内容の差と説明量の差が混ざる。</p>
<p class="sample-meta">対応する規則：<code>VDS-CMP-001</code>。下の規範本文で適用条件を確認する。</p>
</section>

## VDS-CMP-001 — 比較条件を揃える

必須：比較軸、対象期間、尺度、単位、分母を揃える。揃えられない条件は明示する。片側だけに有利な説明量や強調を与えない。差があることと優劣があることを区別する。

## 制作手順

1. 読者が判断したい違いを一文で書く。
2. 共通する比較軸を先に置く。
3. 並置、表、切替表示から、往復して照合しやすい構図を選ぶ。
4. 共通点、差異、比較できない項目を分ける。
5. 静的出力でも両側を読める状態を用意する。

| 媒体 | 表現 |
| --- | --- |
| UI | 比較対象を保持する並置、同じラベル・位置 |
| 記事・文書 | 同じ観測軸の表、差の解釈 |
| スライド | 比較軸を絞った二列、同じ尺度の図 |
| FIG | 比較パターンの制作ガイドを使う。未対応の自動SVG変換はしない |

**正例**：同じ三つのノートを「題材」と「問い」で並べ直す。**反例**：要素数が異なる二つの図の面積から、優劣を読み取らせる。

参照：[記事](../media/article.md)、[情報設計](../foundations/information.md)。
