# 図解と数値表現を制作する

**規格版：0.14.0。指定：`artifact: figure`。** 他媒体内にFIGを置く場合も適用する。

<section class="reference-example" aria-labelledby="ex-media-figure">
<p class="sample-label">完成図の読み方 · 型と関係</p>
<h2 class="example-heading" id="ex-media-figure">形・矢印・ラベルを、別々に読む</h2>
<p>下は共通教材から生成した実際のFIG。狭い画面では図の領域を横に動かせる。図の意味は直後の説明からも読める。</p>
<div class="reference-scroll" tabindex="0" role="region" aria-label="FIGの完成図。必要に応じて横方向にスクロール" style="overflow-x:auto;max-width:100%;background:#FFFFFF;padding:16px">
<img src="../examples/05-figure/figure.svg" alt="元のノートを入力とし、比較し関係を記す活動が、接続仮説の記録と読む人に伝える記事を生成する。因果や効果量は表さない。" width="888" height="553" style="display:block;width:888px;max-width:none;height:auto">
</div>
<div class="example-grid">
<div class="specimen good">
<p class="sample-label">正しい読み取り</p>
<p><strong>① 形：</strong>元ノート・仮説の記録・記事は成果物。中央の角丸の形は活動。</p>
<p><strong>② 矢印：</strong>ノートを活動へ入力し、活動が二つの成果物を生成する。</p>
<p><strong>③ 条件：</strong>仮説を記録したことと、仮説の内容が正しいことは別。注記に未確認と記す。</p>
</div>
<div class="specimen bad">
<p class="sample-label">この図からは言えないこと</p>
<p>「活動したから仮説が正しい」</p>
<p>「右側にある成果物ほど重要」</p>
<p>「二本の線の長さが所要時間を表す」</p>
<p class="sample-note">因果、重要度、時間の尺度はこの図で定義していない。位置と線の長さから補わない。</p>
</div>
</div>
<p class="example-reading"><strong>文章で同じ関係を読む：</strong>元ノート →〈入力〉比較し関係を記す活動。活動 →〈生成〉接続仮説の記録。活動 →〈生成〉記事。矢印の向きとラベルを組で確かめる。</p>
<p><a href="../examples/05-figure/README.md">元データ・代替表・検査方法を確認する</a> · 対応する規則：VDS-MFG-001〜003。</p>
</section>

## VDS-MFG-001 — 図の意味はFIG規格へ接続する

必須：[FIG統合](../integrations/fig/README.md)に示す`fig-design-system v0.1.0`を固定参照する。ノード種別、関係の種類・向き、所属、主張と根拠を定義し、FIG-IRの検査を通す。ブランドの配色を適用しても意味を変更しない。

既存の`--profile vivia`はFIG用の白基調プロファイルであり、vivia-v0.4.18全体のブランド仕様ではない。既存プロファイルを黙って新しい値へ上書きしない。

## VDS-MFG-002 — 対応する描画方式を選ぶ

必須：FIG v0.1.0の自動SVG/Mermaid描画はグラフ系7パターンに限る。時系列・比較・マトリクスは対応ガイドに従い別に制作し、未対応の自動変換を成功したと報告しない。キャプション、根拠、代替説明または関係表を保持する。

## VDS-MFG-003 — 数量の意味を明示する

必須：数値チャートでは単位、分母、対象期間、尺度、欠測値を示す。図形の面積・色・位置を数量へ対応させる場合は対応を明記する。数量尺度を持たないFIG-IRへ、重要度や割合を描いたと推測させない。

vivia Design System v0.1.0は数値チャートの万能IRや自動レンダラーを追加しない。チャートを制作する場合は、元データと選択した描画手段の検証を別に残す。

**制作物**：FIG-IRまたは元データ、図、キャプション、出典、代替説明、適用版、検査と実表示の記録。

**正例**：二つの記録間の因果は仮説として関係側に明記する。**反例**：ノードに根拠があることから、両者を結ぶ矢印も実証済みとする。

**根拠**：`fig-design-system v0.1.0`の意味・視覚・主張と根拠・適合性規格、`vivia-v0.4.18/rules/03-art-direction.md`、`07-content.md`。
