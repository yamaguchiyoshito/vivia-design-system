# 図で学ぶデザイン規則

**規格版：0.17.0。所要の目安：5分。** 最初に見本を見て、どこを読むかを確かめる。詳しい条件は各節の正本へ進む。このページのノートはすべて教材用の架空データである。

[画面幅で見比べる](preview.html)：320・390・768・1440pxの枠で、図説の並び方を切り替えて確認できる。

## 1. 同じ四角でも、読む約束が違う

<section class="reference-example">
<p>囲いを描く前に「関係を説明するのか」「操作する対象なのか」を決める。形だけでは役割は決まらない。</p>
<div class="example-grid">
<div class="specimen"><p class="sample-label">説明 · 所属を読む構図見本</p><div style="padding:16px;border:2px solid #46614C"><p class="sample-title">編集に使うノート</p><div style="padding:12px;margin-bottom:12px;border:1px solid #849889">N02 · 地図の縮尺</div><div style="padding:12px;border:1px solid #849889">N03 · 舞台の照明</div></div><p class="sample-note">外の囲いは、この図で選んだ集合の範囲。中の二つが属する。</p></div>
<div class="specimen"><p class="sample-label">操作 · UIの静止見本</p><div style="padding:16px;border:2px solid #46614C"><p class="sample-meta">選択中 · N02</p><p class="sample-title">地図の縮尺</p><p>同じ街も、歩くための地図と路線図では残す情報が違う。</p><span class="sample-button">詳細を読む</span></div><p class="sample-note">枠は選択した操作対象を示す。中の文章が「地図の構成部品」という意味ではない。</p></div>
</div>
<p class="example-reading">見分ける手掛かりは、見出し・状態名・図の説明。このUI見本は操作できない静止表示。ブランドロゴには識別の規則、背景には雰囲気の規則を別に適用する。</p>
</section>

詳しい条件：[表現の4つの役割](../foundations/visual-roles.md) · [形・線・色の辞書](visual-dictionary.md)

## 2. ブランドの表情と、情報の役割を分ける

同じ見出しを四つの基準色で見比べる。下は背景と文字の色見本で、成功・警告・根拠の強さを表していない。

<section class="reference-example">
<div class="example-grid">
<div class="specimen" style="background:#192822;color:#F1EEE5"><p class="sample-label" style="color:#B9C8AE">VIVIA / FOREST</p><p style="font-family:Georgia,serif;font-size:42px;line-height:1.2">vivia.</p><p class="sample-title">断片のあいだに、問いを置く。</p><p>静かな入口、写真、余白。</p></div>
<div class="specimen" style="background:#DCE4D4;color:#263D30"><p class="sample-label" style="color:#46614C">ATLAS / SAGE</p><p style="font-family:Georgia,serif;font-size:42px;line-height:1.2">atlas.</p><p class="sample-title">断片のあいだに、問いを置く。</p><p>観測、地図、関係の探索。</p></div>
<div class="specimen" style="background:#E9CF87;color:#382F24"><p class="sample-label" style="color:#70552E">PLAY / OCHRE</p><p style="font-family:Georgia,serif;font-size:42px;line-height:1.2">play.</p><p class="sample-title">断片のあいだに、問いを置く。</p><p>並置、幾何学、比較の遊び。</p></div>
<div class="specimen" style="background:#303943;color:#F1EEE5"><p class="sample-label" style="color:#B9CBD8">STUDIO / BLUE-GRAY</p><p style="font-family:Georgia,serif;font-size:42px;line-height:1.2">studio.</p><p class="sample-title">断片のあいだに、問いを置く。</p><p>製図、グリッド、分解と組立。</p></div>
</div>
<p class="example-reading">背景の基準色は変わっても、文字は読める組合せを選ぶ。「playの黄だから警告」「atlasの緑だから確認済み」という読み替えはしない。</p>
</section>

詳しい条件：[vivia](../brands/vivia.md) · [atlas](../brands/atlas.md) · [play](../brands/play.md) · [studio](../brands/studio.md) · [色とトークン](../foundations/color.md)

## 3. 正例と誤読例を、同じ内容で比べる

H01は「注目する軸を変えると別の関係に気づけるかもしれない」という接続仮説。レイアウトを整えるときも、未確認という条件を残す。

<section class="reference-example">
<div class="example-grid">
<div class="specimen bad"><p class="sample-label">誤読例 · 確実さを足してしまう</p><p class="sample-title">視点を変えれば、必ず発見できる。</p><p>ノートから導いた結論を、読みやすくまとめました。</p><p class="sample-note">どのノートか、仮説か実証かが分からない。「必ず」は元の内容にない。</p></div>
<div class="specimen good"><p class="sample-label">正例 · 条件を残して伝える</p><p class="sample-title">見る軸を変えると、関係はどう見えるか。</p><p><span class="sample-chip">接続仮説 H01 · 未確認</span></p><p>対象そのものを変えず、注目する軸を変えると、別の関係に気づけるかもしれない。</p><p class="sample-note">材料：架空のN01〜N04。異なる現象が同じ仕組みで起きると証明したものではない。</p></div>
</div>
<p class="example-reading">比較するのは装飾の好みではなく、①主張の強さ、②出どころ、③未確認の条件。見出し・本文・注記の三か所を読む。</p>
</section>

詳しい条件：[情報設計](../foundations/information.md) · [表現を変換する](../recipes/transform.md) · [記事](../media/article.md)

## 4. やりたいことから、作例を開く

- **原文を探し、選んで比べたい**：[atlas UI](../examples/01-atlas-ui/index.html)。N03を選んで比較へ切り替え、対象が保持されることを見る。
- **違いから問いを作りたい**：[play記事](../examples/02-play-article/index.html)。「同じ問いで見る」へ切り替え、共通の比較欄を見る。
- **読む順を人に伝えたい**：[studioスライド](../examples/03-studio-slides/index.html)。全5枚で主題がどう進むかを見る。
- **ブランドの入口を作りたい**：[vivia表紙](../examples/04-vivia-cover/cover.svg)。原本シンボル、見出し、余白の関係を見る。
- **対象の関係を正確に説明したい**：[FIG作例](../examples/05-figure/README.md)。入力・生成という線のラベルと、関係表を照合する。

作り始めるときは、[制作条件を具体例から決める](getting-started.md)へ。見せ方を迷うときは、[6つの制作操作の図説](../recipes/index.md)へ進む。規則の正本には、それぞれの図説に続いて適用条件と規範IDを記載している。

## 5. 異なる風景が、一つの世界に存在する

[World Continuityの四つの概念見本](../foundations/world-continuity.md)では島・散策・波際・投瓶を並べて見る。遠景、身体的視点、局所、個物を同じ尺度や順序にしない。

<section class="reference-example"><div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 共存</p><p class="sample-title">島　散策　波際　投瓶</p><p>どの風景からでも独立して体験でき、記事の出典は変わらない。静かな線と余白は共有しても、景色は異なる。</p></div><div class="specimen bad"><p class="sample-label">反例 · 物語の強制</p><p class="sample-title">島 → 散策 → 波際 → 投瓶</p><p>順番に訪れなければ次へ進めない。瓶の位置から記事の関連度を断定する。</p></div></div><p class="example-reading">世界の連続性は体験順序やデータの因果を意味しない。具体的な風景がない通常の成果物には適用しない。</p></section>

## 邂逅の形式

[散策・波際・投瓶の図説](../media/world-motifs.md)を見比べる。移動するのは自分か、環境か、物体か。世界の共存を物語や関連記事の意味に変換しない。

## 先在する世界の散策

[分岐する道の概念見本と規則](../media/world-motifs.md)を参照。一本道の記事列を風景にするのではなく、先に存在する道を歩いて異なる記事に出会う。視線は歩行とは独立し、空白と目印を残す。

## 選択を要求しない散策

[主経路と小径の図説](../media/world-motifs.md)を参照。分岐は立ち止まって判断するための場所ではない。歩き続けるだけで進め、気が向いたときだけ小径に入る。

## 風景の連続性

[分岐が風景の奥に消える図説](../media/world-motifs.md)を参照。地形と植生は道を自然に遮り、近づいたときだけ次の風景が開く。[実装計画](wandering-landscape-implementation.md)はReader向けの未実施手順。

## 波際の知覚品質

[泡と水際の図説](../media/world-motifs.md)を参照。個別の泡は残し、密集した閉曲線の反復は色面へ統合する。[実装計画](shoreline-liminal-implementation.md)は検証手順も含む。
