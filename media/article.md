# 記事を制作する

**規格版：0.11.0。指定：`artifact: article`。** 解説、比較、発見、読み物に適用する。

<section class="reference-example" aria-labelledby="ex-media-article">
<p class="sample-label">紙面の見本 · 比較から発見へ</p>
<h2 class="example-heading" id="ex-media-article">具体的な二つの対象から、共通の問いへ進む</h2>
<div class="example-grid">
<div class="specimen" style="background:#FAF1D8;color:#382F24;--sample-muted:#70552E">
<p class="sample-meta">play. / 教材用の短い記事見本</p>
<p style="font:28px/1.6 Georgia,'Yu Mincho',serif;margin:12px 0">地図と照明は、<br>何を残すのか。</p>
<p>地図では、目的に使わない情報を省く。照明では、注目させる場所へ光を向ける。</p>
<div style="border-top:2px solid #70552E;border-bottom:1px solid #AA8D54;padding:16px 0;margin:20px 0"><p style="margin:0"><strong>同じ問い：</strong>何を前景に残す？</p><p style="margin-bottom:0"><strong>残る違い：</strong>情報を省く操作と、光を向ける操作。</p></div>
<p><span class="sample-chip">未確認の仮説</span></p>
<p>見る軸を変えることで、別の関係に気づけるかもしれない。</p>
<p class="sample-note">架空教材N02・N03を基にした編集例。共通する物理的な仕組みを実証するものではない。</p>
</div>
<div class="specimen">
<p class="sample-label">読む順序をつくる3点</p>
<p><strong>① 題名は具体的な問い。</strong> 「比較の重要性」という総論から始めず、読者が対象を思い浮かべられるようにする。</p>
<p><strong>② 比較は同じ欄で行う。</strong> 共通点と違いを並べる。片側だけ説明を省かない。</p>
<p><strong>③ 発見の確かさを添える。</strong> 面白い接続でも、元の記述・編集上の解釈・未確認の仮説を分ける。</p>
<p class="sample-note">この見本は読み順を示す短縮版。引用を使うときは、引用部分と要約を分け、原文へ戻れる参照を添える。</p>
</div>
</div>
<p class="example-reading"><strong>誤用例：</strong>タイトルを「地図と照明は同じ仕組みだった」と断定する。並置から得られる見方を、実証済みの因果へ変えてしまう。</p>
<p><a href="../examples/02-play-article/index.html">本文とFIGを含む完成作例を読む</a> · 対応する規則：VDS-ART-001〜003。</p>
</section>

## VDS-ART-001 — 読むことで何が変わるかを定める

必須：題材と読者の問いを先に定め、主張・比較軸・重要な条件を本文へ置く。play.では違和感から発見、概念化、再認識への流れを基本にする。結論を強めるために対立案や条件を省かない。

推奨：導入は具体的な対象や違いから始める。長い総論や制作手順の説明を、読者が求める内容より前へ置かない。

## VDS-ART-002 — 文章・図・写真を役割分担する

必須：文章は解釈と条件、図は関係や比較、写真は観察の入口という役割を明示する。図に書かれた内容をそのまま長文で重複させない。図だけで意味が完結しない条件や根拠は本文とキャプションへ補う。

数値チャートは単位、期間、比較の分母、尺度を示す。面積や軸の省略によって差を誇張しない。関係を説明するFIGは[図解規格](figure.md)を適用する。

## VDS-ART-003 — 出力先を変えても読めるようにする

必須：ブラウザでは見出し階層、本文幅、画像の代替文、キーボード操作を確認する。チャットでは埋め込み機能に依存せず、本文・図・リンクの順で渡す。印刷では主要な比較内容を展開し、不要な操作UIを除き、図とキャプションの分断を確認する。

**制作物**：構造化本文、編集可能なHTMLまたはMarkdown、図・素材、出典、適用版、未確認の主張。

**正例**：切替で見せる二つの比較を印刷時には並べて載せる。**反例**：印刷版に「ボタンを押すと分かる」とだけ残す。

**基準版の根拠**：`rules/03-art-direction.md`、`07-content.md`。媒体変換の条件は本規格で追加した。
