# 余白と構図

**規格版：0.12.0。適用：全媒体。**


<section class="reference-example" aria-labelledby="fnd-layout-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-layout-heading">余白で「どこまでが一つか」を示す</h2>
<p>架空ノート2件の見出しと説明を並べます。箱を増やさなくても、項目内と項目間の間隔でまとまりを表せます。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 項目内は近く、項目間は広く</p><div style="padding:20px;background:#F5F5ED;border:1px solid #C6CEC0;display:grid;gap:32px"><div><p style="margin:0;font-weight:650">N02 · 地図の縮尺</p><p style="margin:8px 0 0">使う目的で情報を選ぶ。</p></div><div><p style="margin:0;font-weight:650">N03 · 舞台の照明</p><p style="margin:8px 0 0">照らす場所で注目を変える。</p></div></div><p class="sample-meta">同じ項目の中：8px<br>別の項目の間：32px</p><p class="sample-note">8pxと32pxは間隔トークンの値を使った見本です。ノートごとの見出しと説明を追えます。</p></div><div class="specimen bad"><p class="sample-label">誤読例 · すべての間隔を揃える</p><div style="padding:20px;background:#F5F5ED;border:1px solid #C6CEC0;display:grid;gap:20px"><p style="margin:0;font-weight:650">N02 · 地図の縮尺</p><p style="margin:0">使う目的で情報を選ぶ。</p><p style="margin:0;font-weight:650">N03 · 舞台の照明</p><p style="margin:0">照らす場所で注目を変える。</p></div><p class="sample-meta">すべての間隔：20px</p><p class="sample-note">タイトルと説明の結び付きが弱まり、どこで別のノートへ移るかが分かりにくくなります。20pxはこの反例の設定値です。</p></div></div><p class="sample-note">狭い画面では左右の見本が上下に並びます。本文を一括縮小せず、同じ内容を読める幅へ組み直します。</p>
<p class="example-reading"><strong>読み方：</strong>余白の大きさは、ここでは情報のまとまりを伝えます。32pxの間隔が8pxの4倍でも、「内容が4倍重要」という意味にはしません。位置や面積で数値を表す場合は別途尺度が必要です（VDS-LAY-001〜002）。</p>
</section>

## VDS-LAY-001 — 余白を情報のまとまりに使う

必須：同じ意味のまとまりは近づけ、別のまとまりは余白・見出し・罫線で区別する。図形の面積、距離、中央配置が数量や重要性を示す場合は、その読み方を明示する。文字量に合わせた箱の大きさへ数量の意味を持たせない。

推奨：大きな余白、細い罫線、図版番号、非対称の編集構図を活用する。繰り返しが一覧理解を助ける場合はカードを使用できるが、内容の違いを無視して全セクションを同じカードへ入れない。

## VDS-LAY-002 — 画面幅と出力面に適応する

必須：ページ全体に意図しない横オーバーフローを発生させない。大きな図表は領域内スクロール、分割、拡大表示、代替表を選び、利用者に操作を示す。本文・操作・重要条件を切り落とさない。

ブラウザの確認幅は390px、768px、1440pxを基準にする。固定サイズのSVGやスライドは、制作キャンバスでの確認と、配信先での表示を分けて記録する。

## VDS-LAY-003 — 動きと切替で基準位置を保つ

必須：ホバー演出でカード全体・文字・周辺レイアウトを動かさない。タブ切替で操作部の位置を不必要に変えない。読解途中の自動スクロールや、予告のない大幅なレイアウト変化を避ける。

**正例**：幅を超えるFIGだけを名前付きスクロール領域に収める。**反例**：本文ごと縮小して全内容を390pxへ押し込む。

**基準版の根拠**：`rules/03-art-direction.md`、`04-design-system.md`、`05-motion.md`、`06-review.md`。

## VDS-LAY-101 — Three Spaces / 余白の意味

必須：Micro（4〜12px、要素内の関連）、Structural（16〜48px、情報のまとまり）、Cognitive（内容と利用者の間に思索の余地をつくる可変空間）を区別する。LPの構図用余白は64〜128pxを目安とし、UIへ強制しない。思索型UIでは余白を未使用領域と扱わない。操作位置を安定させ、狭幅や文字拡大では余白を先に調整する。

## VDS-LAY-102 — Surface Semantics / 曲率の意味

必須：認識対象と操作点を区別する。紙面・図版・意味のある形状は内容に適した輪郭を保持。UIは入力8px、独立パネル16px、浮遊操作面24px、タブ・アイコンボタンはピル／円形を初期値とする。全要素をカードで囲まない。色面と余白を先に使い、機能境界・選択・フォーカスはコントラストを維持。角丸自体を操作可能性の唯一の手掛かりにしない。
