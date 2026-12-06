# Layer — 詳細と文脈を重ねる

**指定：`intent: layer`。** 概要、詳細、根拠、時間、異なる文脈を分けて理解する制作に使う。


<section class="reference-example">
<p class="sample-label">図で理解する · 架空の教材</p>
<h2>原文・解釈・仮説を、名前のある層にする</h2>
<p>上から下は読む順序。濃さや奥行きで、確かさ・古さ・重要度を兼用しない。</p>
<div class="specimen"><p class="sample-label">同じ教材を、三つの層で読む</p><div style="padding:16px;border-left:4px solid #46614C;background:#F5F5ED"><p class="sample-chip">1 · 原文 / N01</p><p>同じ道でも、朝と夕方では木の影が異なる形に見える。</p></div><div style="padding:16px;margin-top:16px;border-left:4px solid #46614C;background:#F5F5ED"><p class="sample-chip">2 · 解釈 / N01の編集メモ</p><p>対象を固定し、観察する条件を変えて比べる。</p></div><div style="padding:16px;margin-top:16px;border-left:4px solid #46614C;background:#F5F5ED"><p class="sample-chip">3 · 接続仮説 / H01・未確認</p><p>対象そのものを変えず、注目する軸を変えると、別の関係に気づけるかもしれない。</p><p class="sample-note">この仮説はN01〜N04を材料に編集したもの。効果を実証した結果ではない。</p></div></div>
<p class="example-reading"><strong>正例：</strong>何の層かを見出しで示し、未確認という制約を見える位置に置く。<strong>誤読例：</strong>「未確認」を閉じた補足だけに置く。この見本は全層を開いた静止形なので、印刷でも読む順と制約が残る。</p>
<p class="sample-meta">対応する規則：<code>VDS-LYR-001</code>。下の規範本文で適用条件を確認する。</p>
</section>

## VDS-LYR-001 — 重なりが表す軸を明示する

必須：重なる層が何を表すかを示す。時間、詳細度、所属、確かさを同じ視覚軸へ混在させない。主要な結論や重大な制約を閉じた補足の中にだけ置かない。

## 制作手順

1. 最初に必要な情報と、必要時に読む情報を分ける。
2. 各層へ名前を付け、元の対象との対応を保つ。
3. 展開・切替の状態と戻る操作を用意する。
4. 印刷・静止表示では必要な層を展開する。

| 媒体 | 表現 |
| --- | --- |
| UI | 詳細展開、履歴、対象を保ったタブ |
| 記事・文書 | 本文、補足、方法、出典の階層 |
| スライド | 概要ページと詳細ページ、段階表示の完成形 |
| FIG | 所属と時間を区別し、階層または時系列の規則を選ぶ |

**正例**：ノート本文と編集理由を別の層として読む。**反例**：透明度の薄さが「古い」「重要でない」「未確認」のすべてを意味する。

参照：[情報設計](../foundations/information.md)、[レイアウト](../foundations/layout.md)。
