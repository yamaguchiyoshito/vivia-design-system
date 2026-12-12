# studio. — 思考に、形を与える

**規格版：0.11.0。基準版：vivia-v0.4.18。** `brand: studio` に適用する。

<section class="reference-example" aria-labelledby="ex-brand-studio">
<p class="sample-label">表現見本 · 制作と再利用</p>
<h2 class="example-heading" id="ex-brand-studio">部品と完成形を、対応が分かる並びにする</h2>
<div class="example-grid">
<div class="specimen" data-brand="studio" style="background:#252E39;color:#F1EEE5;--sample-muted:#B9CBD8">
<p class="sample-wordmark" style="font:42px/1.2 Georgia,serif;margin:8px 0">studio.</p>
<p class="sample-title" style="color:inherit">思考に、形を与える。</p>
<p class="sample-meta" style="color:#B9CBD8">静止見本 · 1つの記事を組み立てる</p>
<div style="display:grid;gap:8px;border-top:1px solid #657B8E;padding-top:16px">
<p style="margin:0;padding:12px;background:#303D4A"><span style="color:#B9CBD8">01 / 元の記述</span><br>地図・照明のノート</p>
<p style="margin:0;padding:12px;background:#303D4A"><span style="color:#B9CBD8">02 / 比較の軸</span><br>何を前景に残すか</p>
<p style="margin:0;padding:12px;background:#303D4A"><span style="color:#B9CBD8">03 / 編集可能な構成</span><br>見出し・比較表・未確認の仮説</p>
</div>
<p class="sample-note" style="color:#B9CBD8">成果物と一緒に、元データと編集ソースを渡す。</p>
</div>
<div class="specimen">
<p class="sample-label">見本の読み方</p>
<p><strong>① 部品の役割を揃えて並べる。</strong> 同じ左端・同じ間隔を使い、読む順序をつくる。格子を本文の上へ描かなくても、整列は示せる。</p>
<p><strong>② 何を編集できるかを具体化する。</strong> 「編集可能」だけで済ませず、見出し・表・図・元データを区別する。</p>
<p><strong>③ 暗い面でも注記を読めるようにする。</strong> 本文はIvory、補足はMuted。細い装飾線を文字色に流用しない。</p>
<div class="sample-palette" aria-label="studioの基調と本文"><span style="display:block;background:#303943;color:#F1EEE5;padding:12px">Blue-gray · #303943</span><span style="display:block;background:#F1EEE5;color:#252E39;padding:12px">Ivory · #F1EEE5</span></div>
</div>
</div>
<p class="example-reading"><strong>避ける例：</strong>完成画面を1枚の画像にして、元データ・編集ソース・適用版を渡さない。再制作に必要な構成が残らない。</p>
<p><a href="../examples/03-studio-slides/index.html">編集可能なHTMLスライドを見る</a> · 対応する規則：VDS-STD-001〜003。</p>
</section>

## VDS-STD-001 — 制作に必要な判断を見えるようにする

必須：表記を`studio.`、概念をCREATION、コピーを「思考に、形を与える。」とする。思考から表現までの距離を縮め、選択理由、編集可能な素材、次に再利用できる構造を提供する。

AIやツールは制作手段として扱う。未実装の自動生成・公開・連携を機能一覧へ載せて利用可能と見せない。

## VDS-STD-002 — 工房と設計室の表現を使う

必須：ブルーグレーの基調`#303943`、暗い背景、アイボリーの文字を組み合わせる。製図、グリッド、分解と組立を表現語彙とする。成果物を理解する助けにならない3D、発光、過度な影を追加しない。

推奨：部品、対応関係、制作前後を編集的に配置する。グリッドは整列を支えるために使い、本文の上を細線で覆わない。

## VDS-STD-003 — 再利用できる成果物を渡す

必須：最終出力に加え、編集可能なソース、適用したブランド・媒体・規格版、素材の由来、確認結果を残す。複数媒体へ展開するときは、内容の正本と各媒体の構成を区別する。

カードモーションは外側部品と中央部品の変化を分ける。[現行モーション](../foundations/motion.md)の値はブランド演出用であり、一般UIの反応速度を規定しない。

**正例**：同じ内容から記事・スライド・図解を作り、出典と主張を対応させる。**反例**：編集不能な画像だけを渡し、制作を再現できると説明する。

**基準版の根拠**：`rules/01-brand.md`、`03-art-direction.md`、`04-design-system.md`、`05-motion.md`、`07-content.md`。GitHub上の共通制作体系は本規格で具体化した。
