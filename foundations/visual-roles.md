# 視覚表現の4つの役割

**規格版：0.14.0。適用：全媒体。** 見た目が同じでも、担う役割によって適用規則が変わる。


<section class="reference-example" aria-labelledby="fnd-roles-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-roles-heading">同じ線でも、約束することは違う</h2>
<p>線・枠・点を見つけたら、最初にその役割を読みます。4つの見本は、同じ規則で評価する対象ではありません。</p>
<div class="example-grid"><div class="specimen "><p class="sample-label">01 · 説明</p><svg class="example-diagram" xmlns="http://www.w3.org/2000/svg" width="320" viewBox="0 0 320 148" role="img" aria-labelledby="fnd-roles-relation-title fnd-roles-relation-desc" style="font-family:system-ui,sans-serif;font-size:16px;color:#192822"><title id="fnd-roles-relation-title">説明の線：二つのノートがタグを共有する</title><desc id="fnd-roles-relation-desc">架空ノートN01とN03は光のタグを共有する。実線に矢じりはなく、因果を表さない。</desc><text x="160" y="29" font-size="18" text-anchor="middle" fill="#192822" font-weight="400">「光」のタグを共有する</text><path d="M8 57H100L112 69V127H8Z M100 57V69H112" fill="#F0F4EF" stroke="#46614C" stroke-width="1.5"/><text x="60.0" y="83" font-size="18" text-anchor="middle" fill="#192822" font-weight="400">成果物</text><text x="60.0" y="108" font-size="20" text-anchor="middle" fill="#192822" font-weight="400">N01</text><path d="M208 57H300L312 69V127H208Z M300 57V69H312" fill="#F0F4EF" stroke="#46614C" stroke-width="1.5"/><text x="260.0" y="83" font-size="18" text-anchor="middle" fill="#192822" font-weight="400">成果物</text><text x="260.0" y="108" font-size="20" text-anchor="middle" fill="#192822" font-weight="400">N03</text><path d="M112 92H208" fill="none" stroke="#46614C" stroke-width="2"/></svg><p class="sample-note">正例：関係を線のラベルで明示。誤読例：この線だけで「N01がN03の原因」と読む。</p></div><div class="specimen "><p class="sample-label">02 · 操作 · 静止見本</p><h3 class="sample-title">ノートの表示</h3><p><span class="sample-button">カード</span> <span class="sample-button" style="background:#354C3D;color:#FFFFFF;border:2px solid #354C3D">✓ 比較（選択中）</span></p><p class="sample-body">枠と文字で、現在の表示を示す。</p><p class="sample-note">正例：選択枠はUIの状態。誤読例：枠内の情報が現実世界でも同じ組織に属すると読む。</p></div><div class="specimen "><p class="sample-label">03 · 識別・思想</p><p><img src="../assets/brand/logo-icon-light.svg" alt="viviaの識別用アイコンA01" width="96" height="96"> <img src="../assets/brand/concept-symbol-light.svg" alt="viviaの思想シンボルB01-R1" width="96" height="96"></p><p class="sample-body">A01は識別。B01-R1は思想表現。</p><p class="sample-note">正例：採用済み原本を使う。誤読例：B01-R1の大きな点を、件数が多い項目と読む。</p></div><div class="specimen "><p class="sample-label">04 · 雰囲気</p><svg class="example-diagram" xmlns="http://www.w3.org/2000/svg" width="320" viewBox="0 0 320 148" role="img" aria-labelledby="fnd-roles-atmosphere-title fnd-roles-atmosphere-desc" style="font-family:system-ui,sans-serif;font-size:16px;color:#192822"><title id="fnd-roles-atmosphere-title">雰囲気の線：背景の曲線</title><desc id="fnd-roles-atmosphere-desc">曲線は装飾であり、対象間の関係や実測値を表さない。見出しの読解を妨げない薄さで背面に置く。</desc><rect width="320" height="148" fill="#E9EEE3"/><path d="M-20 130C80 140 120 10 340 38M-25 102C80 112 160 -2 334 20" fill="none" stroke="#849889" stroke-width="1.5" opacity="0.35"/><text x="24" y="70" font-size="20" text-anchor="start" fill="#192822" font-weight="400">まだ知らない、つながりへ。</text><text x="24" y="103" font-size="18" text-anchor="start" fill="#192822" font-weight="400">読む場を整える背景</text></svg><p class="sample-note">正例：背景の曲線は読む場の表情。誤読例：曲線の交点を、実在する重要人物と説明する。</p></div></div>
<p class="example-reading"><strong>読み方：</strong>説明には関係の根拠、操作には状態、識別には資産の原本、雰囲気には読解への影響を確かめます。説明図の二つのノートとタグは教材用の設定です（VDS-ROL-001〜003）。</p>
</section>

## VDS-ROL-001 — 表現の役割を分類する

| 役割 | 何を伝えるか | 適用規則 |
| --- | --- | --- |
| 説明 | 主張、関係、数量、根拠 | FIGまたは数値表現の意味・出典・尺度 |
| 操作 | 何ができるか、何が変わったか | 入力、選択、処理、フォーカス、エラー |
| 識別・思想 | ブランドの識別、世界観 | 採用済み資産、用途、余白、固有の演出 |
| 雰囲気 | 読む場・感じ取る場の性質 | 写真、質感、背景、読解を妨げない動き |

必須：同じ表現に複数の役割がある場合は、読者が誤解しないか確認する。意味のある図を、装飾という指定だけで根拠確認から除外しない。

## VDS-ROL-002 — FIGの意味規則を適用範囲内で使う

必須：FIGの囲いは所属、関係線は明示した関係を示す。UIカードの枠、ブランドシンボルの点、背景の軌道へ同じ規則を自動適用しない。逆に、実在する対象を結ぶ説明図をブランドモチーフとして扱い、関係の意味を省略しない。

## VDS-ROL-003 — 説明と装飾の境界を可視化する

必須：ブランドの星座や組立モチーフを実測ネットワークと誤認させない。教材用・概念的な図はキャプションでその範囲を示す。実データを扱う図では、位置・面積・色・線の強さが何を表すかを定義する。

**正例**：概念紹介の幾何学コラージュと、本文の因果図を別の役割で作る。**反例**：装飾ネットワークの中心を「最重要」と呼ぶ。

**基準版の根拠**：`rules/03-art-direction.md`、`08-logo-identity.md`。4分類は媒体横断化に伴う本規格の追加。
