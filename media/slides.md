# スライドを制作する

**規格版：0.12.0。指定：`artifact: slides`。** 提案、解説、発表、制作事例に適用する。v0.1.0の基準作例は編集可能なHTMLデッキと印刷CSSである。

<section class="reference-example" aria-labelledby="ex-media-slides">
<p class="sample-label">スライドの見本 · 1ページの役割</p>
<h2 class="example-heading" id="ex-media-slides">伝えることを一つに絞り、根拠を近くへ置く</h2>
<div class="example-grid">
<div class="specimen" style="background:#252E39;color:#F1EEE5;--sample-muted:#B9CBD8;padding:28px">
<p class="sample-meta" style="color:#B9CBD8">STUDIO / 03 · 静止した構成見本</p>
<p style="font:26px/1.65 Georgia,'Yu Mincho',serif;margin:28px 0">共通点と違いを、<br>同じ問いで見る。</p>
<div style="border-top:1px solid #657B8E;padding-top:18px;margin-top:20px"><p style="margin:0 0 16px"><span style="color:#B9CBD8">問い</span><br>何を前景に残すか？</p><p style="margin:0"><span style="color:#B9CBD8">比較する対象</span><br>地図の縮尺 / 舞台の照明</p></div>
<p class="sample-note" style="color:#B9CBD8;margin-top:28px">教材用の比較。仕組みの同一性は未確認。</p>
</div>
<div class="specimen">
<p class="sample-label">このページの役割は「比較軸の提示」</p>
<p><strong>① タイトルが読む問いを示す。</strong> 本文より強い成果を先に言わない。</p>
<p><strong>② 主役の文字を大きくする。</strong> 補足を含む文章を全部同じサイズで詰めず、タイトル・対象・条件に階層をつくる。</p>
<p><strong>③ 次のページへ役割を分ける。</strong> このページで比較軸を定め、次のページで共通点と相違点を示す。</p>
<p class="sample-note">上はHTMLで読める見本。投影用の文字サイズは最終キャンバスで確認する。WebのpxをPowerPointのptへそのまま換算しない。</p>
</div>
</div>
<p class="example-reading"><strong>誤用例：</strong>タイトル・原文4件・比較表・結論・操作説明を同じ1枚へ詰め込み、縮小して収める。読む順と確認条件をページへ割り当て直す。</p>
<p><a href="../examples/03-studio-slides/index.html">5枚のHTMLスライドを送って確かめる</a> · 対応する規則：VDS-SLD-001〜003。</p>
</section>

## VDS-SLD-001 — ページごとの役割を決める

必須：表紙、問い・主張、根拠、比較、次の判断など、各ページの役割を定める。タイトルはそのページが扱う対象や、根拠で支えられる主張を表す。本文にない成果・定量効果をタイトルへ追加しない。

推奨：短いデッキでは不要な目次を挟まず、表紙から主題へ進む。ページ間の名称と用語を揃え、同じ主張を表現だけ変えて繰り返さない。

## VDS-SLD-002 — 投影と固定キャンバスで読めるようにする

必須：制作キャンバス、縦横比、閲覧条件を記録する。投影用は文章量を絞り、図・比較・見出しを主役にする。本文、注記、図中文字を最終サイズで確認する。WebのpxをPowerPointのptへ機械的に読み替えない。

狭いブラウザでは、ページ送り、縦読み、領域内スクロールなどを用意する。全体縮小だけを唯一の読解手段にしない。ページ移動はキーボードと画面上の操作で行えるようにする。

## VDS-SLD-003 — 編集と静止出力を成立させる

必須：文字・表・図の構成を編集可能な形で残す。ブランド資産は原本を使い、内容や主張は別の文字要素にする。印刷時は全ページと必須内容を出力し、操作ボタンを除き、順序と改ページを確認する。発表時の段階表示でしか存在しない重要情報を作らない。

**制作物**：ページ構成、編集可能なソース、使用資産、出典、表示・印刷条件、確認記録。PowerPointや映像への自動変換は本版のツール対象外。HTMLの編集可能性と、PPTXの編集可能性を同一視しない。

**正例**：HTMLデッキをソースとして公開し、印刷時は各セクションを1ページにする。**反例**：全スライドを1枚の画像として渡し、編集可能と説明する。

**基準版の根拠**：`rules/03-art-direction.md`、`04-design-system.md`、`06-review.md`。スライド固有の条件は本規格で追加した。
