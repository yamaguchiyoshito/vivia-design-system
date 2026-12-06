# Connect — 接続する

**指定：`intent: connect`。** 離れた対象の関係、対応、前提を理解する制作に使う。


<section class="reference-example">
<p class="sample-label">図で理解する · 架空の教材</p>
<h2>線を引く前に、関係を一文にする</h2>
<p>共通題材にある関係 R1 を見本にする。二つの記録を「光の向き」という比較軸でつないでいる。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 関係を読める線</p><svg class="example-diagram" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 266" role="img" aria-labelledby="rc-connect-title rc-connect-desc"><title id="rc-connect-title">光の向きという比較軸で二つのノートを結ぶ</title><desc id="rc-connect-desc">上はN01街路樹の影、下はN03舞台の照明。両者を光の向きで比べる無向の線で結ぶ。原因や時間順は表さない。</desc><g font-family="system-ui,sans-serif" font-size="18" fill="#24332C"><path d="M20 12H278L300 34V90H20Z" fill="#EEF3EE" stroke="#46614C" stroke-width="1.5"/><path d="M278 12V34H300" fill="none" stroke="#46614C"/><text x="38" y="42">N01 · 街路樹の影</text><text x="38" y="69">時刻と光の向き</text><path d="M160 90V176" fill="none" stroke="#46614C" stroke-width="2"/><rect x="58" y="113" width="204" height="38" fill="#FFFFFF"/><text x="160" y="137" text-anchor="middle">光の向きで比べる</text><path d="M20 176H278L300 198V254H20Z" fill="#EEF3EE" stroke="#46614C" stroke-width="1.5"/><path d="M278 176V198H300" fill="none" stroke="#46614C"/><text x="38" y="207">N03 · 舞台の照明</text><text x="38" y="234">照明を向ける場所</text></g></svg></div><div class="specimen "><p class="sample-label">線の読み方</p><p class="sample-title">比較のための関連</p><p><strong>対象</strong><br>N01 と N03</p><p><strong>関係</strong><br>光の向きで比べる</p><p><strong>方向</strong><br>なし。原因・結果を表さない。</p><p><strong>根拠</strong><br>両ノートに「光の向き」に関わる記述がある。</p><p class="sample-note">異なる現象が同じ仕組みだと証明した関係ではない。</p></div></div>
<p class="example-reading"><strong>誤読例：</strong>二つのノートを矢印で結び、「街路樹の影が舞台の照明を生む」と読む。元データにない原因や順番を足さない。FIGへ展開する場合も、ラベルと関係型を保持する。</p>
<p class="sample-meta">対応する規則：<code>VDS-CON-001</code>。下の規範本文で適用条件を確認する。</p>
</section>

## VDS-CON-001 — 関係を言葉にしてから線を引く

必須：対象を特定し、関係の種類、方向、根拠を定義する。共通リンク、時間順、類似、依存、因果を区別する。候補接続には候補であることを示し、関連があるだけで同一・因果としない。

## 制作手順

1. 接続する対象と共通の観測軸を列挙する。
2. 関係を動詞または短い説明で書く。
3. 関係の根拠と未確認の部分を残す。
4. 図、対応表、参照リンクのうち、関係を追いやすい手段を選ぶ。

| 媒体 | 表現 |
| --- | --- |
| UI | 候補と確認済み関係の区別、元のノートへのリンク |
| 記事・文書 | 対応表、接続の理由、相違点 |
| スライド | 少数の対象と関係を段階的に説明 |
| FIG | 関係型・方向・根拠をFIG-IRへ記述 |

**正例**：共通する比較軸を示して二つのノートを接続する。**反例**：装飾ネットワークを増やし、すべての線に同じ意味があるように見せる。

参照：[図解](../media/figure.md)、[表現の役割](../foundations/visual-roles.md)。
