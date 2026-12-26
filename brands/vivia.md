# vivia. — 世界を感じる方法をひらく

**規格版：0.16.0。基準版：vivia-v0.4.18。** `brand: vivia` に適用する。

<section class="reference-example" aria-labelledby="ex-brand-vivia">
<p class="sample-label">表現見本 · マスターブランド</p>
<h2 class="example-heading" id="ex-brand-vivia">深緑と余白で、思考への入口をつくる</h2>
<div class="example-grid">
<div class="specimen" data-brand="vivia" style="background:#192822;color:#F1EEE5;--sample-muted:#B9C8AE;padding:32px">
<p class="sample-meta" style="color:#B9C8AE">CONCEPT / 静止見本</p>
<img src="../assets/brand/concept-symbol-ivory.svg" alt="B01-R1原本。五つの点と、大きな第六点" width="96" height="96" style="display:block;margin:24px 0">
<p class="sample-wordmark" style="font:52px/1.2 Georgia,serif;margin:0">vivia.</p>
<p class="sample-title" style="color:inherit;font-family:Georgia,'Yu Mincho',serif;font-size:26px">五感の、その先へ。</p>
<p class="sample-note" style="color:#B9C8AE">morethan5</p>
</div>
<div class="specimen">
<p class="sample-label">見本の読み方</p>
<p><strong>① 大きく描くのは思想の入口。</strong> B01-R1を原本のまま配置。点は項目数や進捗を表していない。</p>
<p><strong>② 文字と図形の周囲を空ける。</strong> 内容を詰め込まず、シンボル→名称→コピーの順に読める。</p>
<p><strong>③ 背景と本文を対で選ぶ。</strong> Forestの上にIvoryを置く。薄い注記は役割別のMutedを使う。</p>
<div class="sample-palette" aria-label="見本の色"><span style="display:block;background:#192822;color:#F1EEE5;padding:12px">Forest · #192822</span><span style="display:block;background:#F1EEE5;color:#192822;padding:12px">Ivory · #F1EEE5</span></div>
</div>
</div>
<p class="example-reading"><strong>避ける例：</strong>六つの点へ機能名を割り当てる、接続線を足す、サブブランドの画面をすべて深緑にする。ブランドの思想・説明図・媒体の用途を混同しない。</p>
<p><a href="../examples/04-vivia-cover/cover.svg">実際の表紙SVGを開く</a> · 対応する規則：VDS-VIV-001〜003。</p>
</section>

## VDS-VIV-001 — ブランドの思想と表記を維持する

必須：正式表記を`vivia.`、公開コンセプトを`morethan5`、日本語コピーを「五感の、その先へ。」とする。知性を世界を感じ取る新しい器官として扱い、観測・遊戯・表現の可能性をひらく。`morethan5`は身体機能についての科学的主張ではなく、認識可能性を表す比喩である。

世界観は、美術館・独立出版社・書斎・工房が共存する「知性のための文化施設」。AI、効率化、機能数をブランドの主題にしない。森は成長・関係・未知の比喩として使う。

## VDS-VIV-002 — マスターの空間をつくる

必須：Forest `#192822`とIvory `#F1EEE5`を基礎に、深緑の階調、写真、余白、固定したワードマークを中心に構成する。Home/Concept/Aboutの基準を、サブブランドへ強制しない。

推奨：光、葉脈、水面、影、日常の物体にある構造と時間を選ぶ。低彩度、自然な陰影、非対称の構図を用い、写真と文字を別レイヤーにする。写真を背景として使う場合も、何を伝える場かを本文から把握できるようにする。

文書・印刷で明色の紙面を用いる場合は、その媒体用の組合せとして記録する。基準サイトのHomeを白へ置換したことにはしない。

## VDS-VIV-003 — 採用済みのアイデンティティを配置する

| 資産 | 用途 | 維持条件 |
| --- | --- | --- |
| A01 / Serif v. | favicon、プロフィール、署名、奥付、アプリアイコン | 原本のパス・比率・余白を維持 |
| B01-R1 / Open Arc | Home、Concept、思想を伝える表紙・ブランド表現。vivia-reader の favicon とヘッダーの識別マーク | 五つの等径の点と、大きな第六点の配置を維持 |
| vivia.ワードマーク | ブランド名の表示 | 小文字、末尾ピリオド、セリフ体 |

必須：`assets/brand/`の原本を参照し、ロゴを生成AIへ描き直させない。二つの資産を競合するロゴとして並列表示しない。点の追加・接続、星や＋記号への置換、変形、発光、影、グラデーションを加えない。

A01のfaviconは16px以上、通常使用は24px以上。B01-R1は通常48px以上。vivia-reader では B01-R1 を favicon（16px以上）とヘッダーの識別マーク（36px以上）に使う（2026-12-25の所有者決定）。この場合、同じ画面で A01 を識別に使わない。原本は concept-symbol の dark / light / ivory をそのまま使い、配色違いの選択だけを行う。16pxで五点と第六点が分離して見えることを実表示で確認する。他の制作物の識別は A01 のままとする。128×128のviewBoxと内側余白を保ち、外側に表示幅の0.125倍以上を初期基準とする。背景とのコントラストと実際のトリミングを確認する。モーションは[現行仕様](../foundations/motion.md)に従う。

**正例**：採用済みのB01-R1と編集可能なタイトルを思想表紙へ配置する。**反例**：任意の六点グリッドをB01-R1の代わりに使う。

**基準版の根拠**：`rules/01-brand.md`、`03-art-direction.md`、`08-logo-identity.md`、`assets/brand/`。独立した新ロゴや写真シリーズの生成は本規格の同梱資産には含めない。

## 世界の連続性

世界観のモチーフは[World Continuity](../foundations/world-continuity.md)に従う。島、散策、波際、投瓶は同じ世界を異なる距離・時間・身体から観測する例である。既存の文化施設・森の比喩を置き換えず、自然と人工物の共存、物語を強制しない独立した体験を認める。
