# ブランド資産を使う

[registry.json](registry.json)にA01、B01-R1、faviconの原本・用途・SHA-256を記録しています。原本はvivia-v0.4.18の採用済みSVGと同一です。変更や再描画を検出するため、ビルド時にハッシュを照合します。

<section class="reference-example" aria-labelledby="ex-assets-originals">
<p class="sample-label">原本を見て選ぶ · 背景と用途</p>
<h2 class="example-heading" id="ex-assets-originals">同じ資産を、背景に合う版で配置する</h2>
<div class="example-grid">
<div class="specimen" style="background:#192822;color:#F1EEE5;--sample-muted:#B9C8AE">
<p class="sample-label" style="color:#B9C8AE">暗い背景 / ivory透明版</p>
<div style="display:flex;flex-wrap:wrap;gap:24px;margin:24px 0"><div style="flex:1;min-width:120px"><img src="brand/logo-icon-ivory.svg" width="96" height="96" alt="A01 ivory版の原本" style="display:block;margin:12px"><p>A01 · 識別</p></div><div style="flex:1;min-width:120px"><img src="brand/concept-symbol-ivory.svg" width="96" height="96" alt="B01-R1 ivory版の原本" style="display:block;margin:12px"><p>B01-R1 · 思想</p></div></div>
<p class="sample-note" style="color:#B9C8AE">背景は#192822。SVG側に背景を足さず、配置先の面を使う。</p>
</div>
<div class="specimen" style="background:#F1EEE5;color:#192822;--sample-muted:#46614C">
<p class="sample-label">明るい背景 / mono透明版</p>
<div style="display:flex;flex-wrap:wrap;gap:24px;margin:24px 0"><div style="flex:1;min-width:120px"><img src="brand/logo-icon-mono.svg" width="96" height="96" alt="A01 mono版の原本" style="display:block;margin:12px"><p>A01 · 識別</p></div><div style="flex:1;min-width:120px"><img src="brand/concept-symbol-mono.svg" width="96" height="96" alt="B01-R1 mono版の原本" style="display:block;margin:12px"><p>B01-R1 · 思想</p></div></div>
<p class="sample-note">背景は#F1EEE5。dark/light版を使う場合はSVG自身の背景も含めて配置する。</p>
</div>
</div>
<p class="example-reading"><strong>① 用途を選ぶ：</strong>A01は識別、B01-R1は思想表現。上は資産を比較するための一覧であり、二つを競合するロゴとして同時表示する配置例ではない。</p>
<p class="example-reading"><strong>② 余白を保つ：</strong>上の原本は96×96pxで配置し、外側に12pxの余白を確保している。128×128のviewBoxと内側の位置・半径は変更していない。</p>
<p class="example-reading"><strong>③ ファイルを参照する：</strong>このページの画像は原本SVGそのもの。見た目をまねて描き直したものを同じ資産として登録しない。</p>
<p><a href="brand/logo-icon-ivory.svg">A01 ivory</a> · <a href="brand/logo-icon-mono.svg">A01 mono</a> · <a href="brand/concept-symbol-ivory.svg">B01-R1 ivory</a> · <a href="brand/concept-symbol-mono.svg">B01-R1 mono</a> · <a href="../brands/vivia.md">用途と最小サイズの規則</a></p>
<p>対応する規則：VDS-VIV-003、VDS-AST-001〜003。</p>
</section>

## 使用条件

- A01は識別・署名・アプリアイコン、B01-R1は思想表現に使います。vivia-reader だけは B01-R1 を favicon とヘッダーの識別マークに使います（[規則](../brands/vivia.md)）。
- B01-R1の五点と大きな第六点の位置、半径、余白、128×128のviewBoxを維持します。
- 写真や色面の上では透明版を選び、十分な明暗差を確保します。dark/lightは背景付き、ivory/monoは透明版です。
- 元の形状を維持する比例拡縮と配置を行います。歪み、点の追加、接続線、影、発光を加えません。
- 本公開はviviaの制作参照・作例再現のための配布です。第三者がviviaの公式活動であると表示する許諾や、商標上の権利の保証を含みません。

ブランド資産の著作権は原権利者に帰属します。コード・文書のMITライセンスと、ブランドの識別・用途に関する規則を区別してください。

基準版の試作写真はこの配布へ収録していません。新規写真を使用するときは由来、用途、トリミング、試作/採用状態を記録します。
