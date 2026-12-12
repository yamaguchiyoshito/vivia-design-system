# atlas. — 認識を観測し、接続する

**規格版：0.13.0。基準版：vivia-v0.4.18。** `brand: atlas` に適用する。

<section class="reference-example" aria-labelledby="ex-brand-atlas">
<p class="sample-label">表現見本 · 観測と探索</p>
<h2 class="example-heading" id="ex-brand-atlas">対象を選び、比較する問いを見える位置へ置く</h2>
<div class="example-grid">
<div class="specimen" data-brand="atlas" style="background:#E9EEE3;color:#263D30;--sample-muted:#46614C">
<p class="sample-wordmark" style="font:42px/1.2 Georgia,serif;margin:8px 0">atlas.</p>
<p class="sample-title">自分だけの世界の地図。</p>
<p class="sample-meta">静止見本 · 共通教材のN01・N03</p>
<svg class="example-diagram" viewBox="0 0 320 236" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="ex-atlas-map-title ex-atlas-map-desc" style="display:block;width:100%;height:auto">
<title id="ex-atlas-map-title">二つのノートを比較の問いで結ぶ</title><desc id="ex-atlas-map-desc">街路樹の影と舞台の照明を、光の向きで比べる。上下の位置に重要度や類似度の尺度はない。</desc>
<rect x="36" y="12" width="248" height="58" rx="2" fill="#F5F5ED" stroke="#46614C"/><text x="160" y="47" text-anchor="middle" fill="#263D30" font-size="18">N01 街路樹の影</text>
<line x1="160" y1="70" x2="160" y2="164" stroke="#46614C" stroke-width="2"/><rect x="56" y="98" width="208" height="32" fill="#E9EEE3"/><text x="160" y="120" text-anchor="middle" fill="#263D30" font-size="17">光の向きで比べる</text>
<rect x="36" y="164" width="248" height="58" rx="2" fill="#354C3D" stroke="#354C3D"/><text x="160" y="199" text-anchor="middle" fill="#FFFFFF" font-size="18">N03 舞台の照明 · 選択中</text>
</svg>
<p class="sample-note">教材用の関係。距離・上下位置は尺度を持たない。</p>
</div>
<div class="specimen">
<p class="sample-label">見本の読み方</p>
<p><strong>① 紙に近い面を重ねる。</strong> 背景#E9EEE3、ノート面#F5F5ED、深緑の本文#263D30を組み合わせる。</p>
<p><strong>② 線の意味を言葉で付ける。</strong> 共通の「光」を因果と断定せず、比較する問いとして示す。</p>
<p><strong>③ 選択は色と文字で示す。</strong> N03を比較へ持ち越す。関係を見るたびに対象を選び直させない。</p>
<div class="sample-palette" aria-label="atlasの基調と本文"><span style="display:block;background:#DCE4D4;color:#263D30;padding:12px">Sage · #DCE4D4</span><span style="display:block;background:#263D30;color:#F5F5ED;padding:12px">本文 · #263D30</span></div>
</div>
</div>
<p class="example-reading"><strong>避ける例：</strong>中央に置いたノートを「最重要」、近いノートを「意味が近い」と説明する。尺度がなければ、位置からその結論は出せない。</p>
<p><a href="../examples/01-atlas-ui/index.html">検索・比較・関係表示を実際に操作する</a> · 対応する規則：VDS-ATL-001〜003。</p>
</section>

## VDS-ATL-001 — 探究者の観測を支える

必須：表記を`atlas.`、概念をPERCEPTION、コピーを「自分だけの世界の地図。」とする。蓄積・接続・再発見を支え、利用者が対象を選び、異なる視点で比較し、元の記述へ戻れるようにする。

量の多さだけを成功として示さず、新しい概念を再利用できるかを重視する。候補接続と確認済みの関係を区別する。

## VDS-ATL-002 — 地図室の表現を維持する

必須：セージの基調`#DCE4D4`、紙に近い背景、深緑の文字を用いる。背景・面・入力・選択状態をatlas.の役割トークンで組み合わせる。関係線、地図、地層を内容に対応させる。

推奨：一覧の整列と対象の比較を優先し、細い線と余白で構造を示す。星座の距離や中心位置に尺度がない場合、類似度・重要度の実測値として説明しない。

## VDS-ATL-003 — 候補とデータの扱いを明示する

必須：共通リンクによる候補を意味的同一性と呼ばない。検索対象、件数の対象範囲、表示上限が理解に影響する場合は明示する。取り込みや保存機能を実装する場合、既定の非永続化と明示選択時の保存を区別し、削除手段を用意する。実装していない連携やAI分析を利用可能と表示しない。

モーションでは接続→意味の出現→定着を表す。閃光・点滅を用いず、新しい面・中心・関係が残る状態を使う。演出の正確な値は[モーション](../foundations/motion.md)を参照する。

**正例**：検索結果の対象を保ちながらカードと比較表示を切り替える。**反例**：装飾ネットワークを根拠なしに「理解度の地図」と呼ぶ。

**基準版の根拠**：`rules/01-brand.md`、`02-website.md`、`04-design-system.md`、`05-motion.md`、`07-content.md`。v0.1.0の基準作例は架空のノートを用いた制作見本であり、Cosense連携製品の置換ではない。

## 世界の連続性

世界観モチーフを用いる知識探索UIには[World Continuity](../foundations/world-continuity.md)を適用する。世界の共存は実データの関係を意味しない。異なる視点でも記事の同一性を保持し、地図・路線・書架等の固有の表現を揃えない。
