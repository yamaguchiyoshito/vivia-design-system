# 色の役割

**規格版：0.13.0。適用：全ブランド・全媒体。** 色の値は`tokens/`を正本とし、この文書は使い方を定義する。


<section class="reference-example" aria-labelledby="fnd-color-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-color-heading">色名を選ぶ前に、使う役割を決める</h2>
<p>同じatlas.の色でも、本文・補助文字・操作境界・選択状態では使い方が違います。以下は静止したUI見本です。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 背景・文字・選択を組にする</p><div style="background:#E9EEE3;color:#263D30;padding:20px;border:1px solid #46614C"><p class="sample-meta" style="color:#46614C">atlas. · 背景と文字を組にする</p><h3 class="sample-title" style="color:#263D30">光のノートを比べる</h3><p class="sample-body" style="color:#263D30">背景 #E9EEE3<br>本文 #263D30</p><p><span class="sample-button" style="background:#354C3D;color:#FFFFFF;border:2px solid #354C3D">✓ 比較（選択中）</span></p><p style="color:#46614C">補助文字 #46614C</p></div><p class="sample-note">選択は色だけでなく「✓」「選択中」と枠でも示します。値は正本トークンを使用しています。</p></div><div class="specimen bad"><p class="sample-label">誤読例 · わずかな色差だけで選択を示す</p><div style="background:#E9EEE3;color:#263D30;padding:20px;border:1px solid #849889"><p class="sample-meta" style="color:#46614C">atlas. · 色だけで状態を分ける</p><h3 class="sample-title" style="color:#263D30">光のノートを比べる</h3><p><span class="sample-button" style="background:#E9EEE3;color:#263D30;border:1px solid #849889">カード</span> <span class="sample-button" style="background:#DCE4D4;color:#263D30;border:1px solid #849889">比較</span></p><p class="sample-body" style="color:#263D30">どちらが選択中？</p></div><p class="sample-note">カードと比較の背景色だけが違います。選択の文言と状態の手掛かりを追加する必要があります。</p></div></div><p class="sample-note">上の組合せはこの背景上の見本です。別の背景、写真、透過を使う場合は、その合成結果を確認します。選択状態を実装する際は、見た目とアクセシブルな状態も対応させます。</p>
<p class="example-reading"><strong>読み方：</strong>まず文字が乗る面を決め、その面の本文色と補助色を選びます。次に選択・フォーカスの手掛かりを追加します。装飾罫線の色を操作境界へ流用しないこともVDS-COL-004の条件です。</p>
</section>

## VDS-COL-001 — 役割を指定して色を使う

必須：背景、本文、補助文字、面、境界、主操作、選択などの役割を指定する。ブランドの基礎色と、UIの操作色、図の主題色は別の役割として管理する。値が同じでも意味を統合しない。固定色の追加が必要な場合は用途と理由を記録する。

## VDS-COL-002 — ブランド内で背景と前景を組にする

必須：文字色だけ、背景だけを別ブランドから抜き出して合成しない。面ごとに文字・補助文字・境界を組み合わせ、実際の背景で読めることを確認する。マスターの深緑と、atlas.のセージ、play.の黄土、studio.のブルーグレーを維持する。

## VDS-COL-003 — 色だけを判断手掛かりにしない

必須：選択、無効、エラー、主張と根拠の状態を色だけで伝えない。文言、形、下線、枠、アイコン、アクセシブルな状態を併用する。主題色は正しさを、発見色は実証を意味しない。

## VDS-COL-004 — コントラストを用途別に確認する

必須：本文・通常の操作文字は4.5:1以上を受入条件とする。大きな文字は3:1以上を条件にできるが、実サイズを記録する。操作を識別するために必要な境界・フォーカスは背景に対して3:1以上を確認する。装飾罫線の値を、そのまま操作境界として使わない。

写真上の文字は画像の明暗変化とトリミングを含めて確認する。半透明色は合成後の色で確認する。合格した組合せを他の背景での合格へ読み替えない。

**正例**：選択タブに背景・下線・選択状態を付ける。**反例**：赤い文字だけでエラーを示し、何を直すか書かない。

**基準版の根拠**：`rules/04-design-system.md`。アクセントの規則値と最終CSSに差があるため、[基準版監査](../governance/baseline-audit.md)を参照する。
