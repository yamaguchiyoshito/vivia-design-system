# Webサイトを制作する

**規格版：0.13.0。指定：`artifact: website`。** ブランドを体験し、記事・機能・詳細へ進むサイトに適用する。長文の読解は[記事](article.md)、継続的な操作は[UI](ui.md)も参照する。

<section class="reference-example" aria-labelledby="ex-media-website">
<p class="sample-label">構成見本 · Webの入口</p>
<h2 class="example-heading" id="ex-media-website">世界観と、次に進む場所を同時に見せる</h2>
<div class="example-grid">
<div class="specimen good" style="background:#192822;color:#F1EEE5;--sample-muted:#B9C8AE">
<p class="sample-label" style="color:#B9C8AE">正例 · レイアウトの静止見本</p>
<div style="display:flex;align-items:center;justify-content:space-between;gap:16px;border-bottom:1px solid #465A4B;padding-bottom:16px"><span style="font:30px Georgia,serif">vivia.</span><span style="font-size:14px">思想 / 記事 / 制作</span></div>
<img src="../assets/brand/concept-symbol-ivory.svg" alt="B01-R1の原本" width="64" height="64" style="display:block;margin:28px 0 20px">
<p style="font:28px/1.6 Georgia,'Yu Mincho',serif;margin:0 0 20px">五感の、<br>その先へ。</p>
<p style="color:#B9C8AE">観測する。遊ぶ。形にする。</p>
<a href="../examples/index.md" style="display:inline-block;background:#F1EEE5;color:#192822;padding:12px 16px;text-decoration:none">制作の作例を見る →</a>
</div>
<div class="specimen">
<p class="sample-label">① 名称 → ② 思想 → ③ 行動</p>
<p><strong>名称：</strong>ヘッダーは現在いる場所を示す。</p>
<p><strong>思想：</strong>コピーと原本シンボルで入口の性質を伝える。文字は画像に焼き込まない。</p>
<p><strong>行動：</strong>作例へのリンクを最初から読める位置へ置く。動きの終了を待たせない。</p>
<p class="sample-note">写真はこの配布に含めていないため、見本は色面で構成している。写真を追加する場合も名称と導線は独立した文字として残す。</p>
</div>
</div>
<p class="example-reading"><strong>誤用例：</strong>画面全体をイントロ映像だけにして、演出終了後にナビゲーションを出す。ブランドを体験する前に、目的の情報へ進めなくなる。</p>
<p>対応する規則：VDS-WEB-001〜003。上の「制作の作例を見る」は実際に移動できるリンク。</p>
</section>

## VDS-WEB-001 — ページの役割と導線を定める

必須：Home、Concept、About、記事一覧、個別記事、制作紹介などの役割を分ける。目的の内容へ進むナビゲーションを最初から利用できるようにする。ブランド演出を通過するクリックや、演出完了までの待機を強制しない。

既存viviaサイトの改修では、Homeの感性的な入口から世界観、発見体験、プロジェクト、記事へ続く流れと既存ルート・戻る操作を維持する。この条件は、別用途のドキュメントサイトへ元サイトの全機能を複製する指示ではない。

## VDS-WEB-002 — ブランドと内容を結びつける

必須：vivia.のHomeでは深緑・写真・余白・固定したロゴを入口の中心に置く。atlas./play./studio.の遷移先は、それぞれのブランド配色と造形を使用する。写真、タイトル、コピーは別要素とし、画像の読み込みに失敗しても名称・導線を失わない。

## VDS-WEB-003 — 公開環境の状態を確認する

必須：390px、768px、1440pxで主要情報・リンク・操作を確認する。ページ全体の横オーバーフロー、リンク切れ、画像欠落、戻る操作、読み込み中の表示変化を確認する。停止・軽減モーションも確認する。不要な外部解析、外部フォント、CDNを必須にしない。

**制作物**：編集可能なHTML/CSS/JS、必要なローカル資産、ページ構成、適用版、実表示の確認記録。

**正例**：ロゴの出現中でも記事一覧へ進める。**反例**：長いイントロの終了後にだけナビゲーションが表示される。

**基準版の根拠**：`rules/02-website.md`、`03-art-direction.md`、`06-review.md`。新規制作の成果物構成は本規格で追加した。

## VDS-WEB-101 — Editorial System / LPの造形

必須：LPは思想を体験する空間としてブランドの写真、色面、編集的書体と構図を扱う。UIの曲率や密度をLP全体へ強制しない。操作機能には局所的に[Interface System](ui.md)を適用する。専用トークンは systems.editorial。ブランド原本、動きの停止、最初から使える導線を保持する。
