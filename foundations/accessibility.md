# 読解と操作へのアクセス

**規格版：0.13.0。適用：全媒体。**


<section class="reference-example" aria-labelledby="fnd-access-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-access-heading">「色が変わった」以外にも、状態を伝える</h2>
<p>同じ表示切替を、視覚的な状態の伝え方で比べます。ここは静止見本です。実際に触る例はatlas UIにあります。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 文字・枠・状態を対応させる</p><p class="sample-meta">表示方法 · 静止見本</p><p><span class="sample-button">カード</span> <span class="sample-button" style="background:#354C3D;color:#FFFFFF;border:2px solid #354C3D;outline:3px solid #46614C;outline-offset:4px">✓ 比較（選択中）</span></p><p class="sample-body">N01とN03を比較中</p><p>✓ と「選択中」＝現在の選択<br>外側の枠＝キーボードのフォーカス</p><p class="sample-note">見た目で選択を伝え、実装でも選択状態を支援技術へ渡します。選択とフォーカスは別の状態です。</p></div><div class="specimen bad"><p class="sample-label">誤読例 · 色差だけで知らせる</p><p class="sample-meta">表示方法 · 静止見本</p><p><span class="sample-button" style="background:#E9EEE3;color:#263D30;border:1px solid #849889">カード</span> <span class="sample-button" style="background:#DCE4D4;color:#263D30;border:1px solid #849889">比較</span></p><p class="sample-body">N01とN03</p><p>選択を示す文言がない。<br>キーボードの現在位置も見えない。</p><p class="sample-note">見た目の変更だけでは、選択・到達位置・結果を十分に伝えられません。</p></div></div><p><a href="../examples/01-atlas-ui/index.html">操作できるatlas UIを開く</a>：Tabで表示ボタンへ移動し、Enterで切り替えて、選択表示と内容が一緒に変わることを確認します。</p>
<p class="example-reading"><strong>読み方：</strong>画像の代替説明、操作の名前、現在の選択、フォーカス、結果を別々に確かめます。この見本があること自体は、スクリーンリーダーや実機検証の合格を意味しません（VDS-ACC-001〜004）。</p>
</section>

## VDS-ACC-001 — 同じ情報へ別の手段で到達できるようにする

必須：意味のある画像には内容を説明する代替文を付ける。装飾画像は支援技術の読み上げを妨げないようにする。情報図はキャプションと、関係・数値を追える文章または表を提供する。ロゴの代替文は、その位置で必要なブランド名を伝える。

## VDS-ACC-002 — 操作と状態を認識できるようにする

必須：操作可能な要素には意味に合ったボタン・リンク・フォームを使い、キーボードで到達できるようにする。フォーカス表示を消さない。選択・展開・無効・処理結果を見た目とアクセシブルな状態の双方へ反映する。アイコンのみの操作には名前を付ける。

## VDS-ACC-003 — 閲覧条件に対応する

必須：色だけで情報を伝えず、[コントラスト条件](color.md)を満たす。文字の拡大、狭い画面、動きの軽減、印刷時にも主要な情報を失わない。印刷で背景を省略する場合は文字・境界の色も調整する。

## VDS-ACC-004 — 確認範囲を記録する

必須：自動検査、キーボード操作、実画面の確認を区別する。自動検査だけで全利用者への適合を宣言しない。未実施の支援技術・実機・印刷確認を合格として記載しない。

**正例**：タブをボタンとして実装し、選択状態と対象パネルを対応させる。**反例**：クリックイベントを持つ装飾図形だけで操作を成立させる。

**基準版の根拠**：`rules/04-design-system.md`、`05-motion.md`、`06-review.md`。媒体ごとの代替表現と検査記録は本規格で具体化した。
