# 共通原則

**規格版：0.13.0。適用：全ブランド・全媒体。** 必須（MUST）は満たす条件、推奨（SHOULD）は逸脱理由を記録する基準、任意（MAY）は条件内の選択肢を示す。ユーザーの明示的な指示を優先し、異なる仕様を採用した場合は制作記録に残す。


<section class="reference-example" aria-labelledby="fnd-principles-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-principles-heading">仮説は、記事にしても仮説のまま</h2>
<p>同じメモを記事へ編集する場面で比べます。以下は、このページのために作った架空の記録です。</p>
<blockquote><p><strong>元のメモ：</strong>今日、散歩中に別の記事を思い出した。歩くと連想が広がるのかもしれない。記録は1回で、比較はしていない。</p></blockquote><div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 条件を保って編集</p><p class="sample-meta">play. / 記事の見本</p><h3 class="sample-title">歩くと、連想は広がる？</h3><p class="sample-body">散歩中に別の記事を思い出した。歩行と連想の関係を、次の記録で確かめたい。</p><p class="sample-chip">仮説 · 1回の記録 · 未比較</p><p class="sample-note">問いを読みやすくしても、元の記録の確かさは変えません。</p></div><div class="specimen bad"><p class="sample-label">誤読例 · 仮説が断定へ変わる</p><p class="sample-meta">play. / 記事の見本</p><h3 class="sample-title">歩けば、発想力が上がる。</h3><p class="sample-body">散歩には発想力を高める効果がある。毎日の仕事に取り入れよう。</p><p class="sample-note">元のメモにない効果と一般化を追加しています。整った見た目でも、根拠は増えていません。</p></div></div>
<p class="example-reading"><strong>読み方：</strong>見出しの言い切り方と、条件の有無を見比べます。「1回・未比較・仮説」を落とさないことがVDS-PRI-002の適用です。</p>
</section>

## VDS-PRI-001 — 制作の目的と条件を決める

必須：読者・利用者、達成したいこと、ブランド、成果物、出力先を制作前に特定する。`brand`、`artifact`、`delivery`を別々に指定する。目的が依頼から分かる場合は繰り返し質問せず、採用した条件を短く示す。

一つの図が答える問いと、複数の行動を提供するUIの目的は異なる。「一画面に一つの問い」を全UIへ強制しない。

## VDS-PRI-002 — 元の意味を保つ

必須：要約・視覚化・媒体変換によって、主張、条件、数量、根拠の確かさを強めない。事実・解釈・仮説・教材用の設定を区別する。二つの出来事を並べただけで因果としない。数値の単位・分母・対象期間を省略しない。

## VDS-PRI-003 — ブランドを選び、役割を混同しない

必須：vivia.、atlas.、play.、studio.の固有の配色・造形・体験を維持する。共通化するのは表現の選択基準と品質条件である。[表現の役割](visual-roles.md)を用いて、説明・操作・識別・雰囲気を分類する。

## VDS-PRI-004 — 最終成果物で確認する

必須：ソースの検査と実表示の確認を分け、実施した条件を記録する。HTMLの存在はブラウザ表示の合格、SVGの生成は読解可能性の合格、規則の同梱はAIが参照した証拠ではない。未検証は未検証として残す。

## 正例と反例

| 正例 | 反例 |
| --- | --- |
| play.の記事を印刷するため、構成と根拠を維持し、紙面用のサイズへ調整する | Webのpx値をそのままPowerPointのptにする |
| atlas.の候補接続に「共通リンクによる候補」と添える | 候補を「意味的に同一」と表示する |
| 資料内の仮説を図と本文の両方に残す | 図だけ確定した因果として描く |

**基準版の根拠**：`vivia-v0.4.18/rules/01-brand.md`、`02-website.md`、`06-review.md`、`07-content.md`。媒体横断の分類と制作ブリーフは本規格で追加した。
