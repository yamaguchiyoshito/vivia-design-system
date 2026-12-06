# 文字と読める大きさ

**規格版：0.1.1。適用：全媒体。**


<section class="reference-example" aria-labelledby="fnd-type-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-type-heading">見出し・本文・注記を、実際の文字で比べる</h2>
<p>この見本の数値はCSS pxです。ブラウザ向けの出発点であり、印刷や投影へそのまま換算する値ではありません。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 役割に合わせて階層をつくる</p><p style="font-family:Georgia,serif;font-size:32px;margin:0 0 18px">vivia.</p><h3 class="sample-title" style="font-family:Georgia,'Yu Mincho',serif;font-size:28px;line-height:1.5">見え方が変わる、<br>小さな比較。</h3><p class="sample-body" style="font-size:18px;line-height:1.8">同じ問いでノートを並べると、共通点と差異を読み比べられます。</p><p style="font-size:14px;line-height:1.7;color:#46614C">見本の条件：本文18px、補足14px。架空の教材です。</p><p class="sample-note">見出し28px、本文18px、補足14px。この見本の指定値です。重要な条件は本文と一緒に読める位置へ置きます。</p></div><div class="specimen bad"><p class="sample-label">誤読例 · 全部を同じ強さにする</p><div style="font:600 18px/1.8 system-ui,sans-serif"><p>vivia.</p><p>見え方が変わる、小さな比較。</p><p>同じ問いでノートを並べると、共通点と差異を読み比べられます。</p><p>見本の条件：本文18px、補足14px。架空の教材です。</p></div><p class="sample-note">すべて18px・同じ太さで、見出しと補足の役割が追いにくくなっています。ワードマークの書体も維持されていません。</p></div></div>
<p class="example-reading"><strong>読み方：</strong>文字サイズの差だけでなく、書体・行送り・余白を見ます。見本の文字はHTMLで保持しているため、選択してコピーできます。実装では、見た目に加えて見出し要素の階層も合わせます（VDS-TYP-001〜003）。</p>
</section>

## VDS-TYP-001 — 文字の役割と書体を選ぶ

必須：`vivia.`ワードマークの小文字・末尾ピリオド・セリフ体を維持する。一般本文はシステムゴシック、日本語の編集的見出しは明朝フォールバックを基本とする。外部フォントを必須の依存にしない。特定書体を使用する場合は代替書体と配布条件を確認する。

ブランドのワードマークと、全本文のフォント選択は別の判断である。見出しの書体をUIの細かな入力ラベルへ一律展開しない。

## VDS-TYP-002 — 最終表示条件で読めることを確認する

必須：日本語欠け、文字切れ、重なり、孤立した短い行を実表示で確認する。狭い画面へ収めるために全体を一括縮小しない。媒体を変えるときは、文字階層を維持してサイズ・行長・行送りを再設計する。

推奨：ブラウザ本文は16〜18px、本文幅は720〜820pxを初期目安とする。注記は11〜14pxを基準版の目安として扱い、意味の理解に必要な文を小さな注記へ追いやらない。これらは基準版の全箇所の実測値ではない。

## VDS-TYP-003 — 文字を編集・選択できる形で残す

必須：本文、見出し、操作文字を写真へ焼き込まない。SVG、HTML、スライドでは文字を別の要素として保持する。画像にしか置けない内容には代替説明を付ける。成果物とともに編集可能なソースを渡す。

**正例**：写真とHTML見出しを別レイヤーにする。**反例**：紙面全体を画像化して、文字が読めることだけを適合条件にする。

**基準版の根拠**：`rules/03-art-direction.md`、`04-design-system.md`。投影・印刷の具体条件は[スライド](../media/slides.md)と[文書](../media/document.md)へ進む。
