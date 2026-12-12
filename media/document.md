# 文書・報告書を制作する

**規格版：0.14.0。指定：`artifact: document`。** 報告、提案、設計資料、比較資料、手順書に適用する。

<section class="reference-example" aria-labelledby="ex-media-document">
<p class="sample-label">文書の見本 · 判断と根拠</p>
<h2 class="example-heading" id="ex-media-document">結論のすぐ下に、成立する条件を置く</h2>
<div class="example-grid">
<div class="specimen good">
<p class="sample-label">正例 · 架空のレビュー記録</p>
<p style="font:25px/1.5 Georgia,'Yu Mincho',serif;margin:12px 0">検索画面の確認結果</p>
<p style="border-left:3px solid #46614C;padding:8px 14px"><strong>判断：</strong>ブラウザ上の探索操作は利用できる。印刷用途の判断は保留する。</p>
<dl style="margin:24px 0"><dt style="font-weight:650;border-bottom:1px solid #C6CEC0;padding:8px 0">確認したこと</dt><dd style="margin:8px 0 20px">検索語の入力、0件表示、条件の解除</dd><dt style="font-weight:650;border-bottom:1px solid #C6CEC0;padding:8px 0">未確認</dt><dd style="margin:8px 0">印刷時の改ページ・欠落</dd></dl>
<p class="sample-note">この枠は構成を示す架空例であり、実際の検証結果ではない。</p>
</div>
<div class="specimen bad">
<p class="sample-label">誤読例 · 根拠より広い結論</p>
<p style="font:25px/1.5 Georgia,'Yu Mincho',serif;margin:12px 0">全環境で利用可能</p>
<p style="border-left:3px solid #70552E;padding:8px 14px"><strong>判断：</strong>検査は完了。問題なし。</p>
<dl style="margin:24px 0"><dt style="font-weight:650;border-bottom:1px solid #C6CEC0;padding:8px 0">ブラウザ</dt><dd style="margin:8px 0 20px">確認済み</dd><dt style="font-weight:650;border-bottom:1px solid #C6CEC0;padding:8px 0">印刷</dt><dd style="margin:8px 0">—</dd></dl>
<p class="sample-note">「—」が未確認・対象外・問題なしのどれか分からず、見出しが確認範囲を越えている。</p>
</div>
</div>
<p class="example-reading"><strong>読む順序：</strong>①何を判断したか、②その根拠、③判断を留保する範囲。未確認が結論に与える影響まで書く。数値表では、この構成に単位・対象期間・分母を追加する。</p>
<p><a href="../docs/verification.md">本体系の実際の検証記録を読む</a> · 対応する規則：VDS-DOC-001〜003。</p>
</section>

## VDS-DOC-001 — 判断と照合の順序を設計する

必須：資料の目的、結論、判断に必要な条件、根拠、詳細を区別する。手順書は実行順、設計資料は判断と参照の順に構成する。技術的な件数から品質や網羅性を推定しない。原文にない承認、責任者、閾値を補わない。

## VDS-DOC-002 — 表と注記を独立して読めるようにする

必須：表には比較軸、単位、対象範囲を付ける。空欄、ゼロ、該当なし、未確認を区別する。複数ページに続く表では見出しを再掲し、図・表・注記を対応させる。出典が必要な主張へ参照を付ける。

## VDS-DOC-003 — 画面と紙面で確認する

必須：HTMLの見出し階層、検索・参照の導線、長い表の扱いを確認する。印刷用の余白、改ページ、文字欠け、背景省略時の可読性を確認する。PDF化しただけで、フォント埋込や全ページの表示が検証済みだとしない。

推奨：通常本文と注記の役割を維持し、印刷時は必要に応じて明色紙面へ変換する。ブランドの基調と紙面のインク量を別に判断する。

**制作物**：編集可能なMarkdown/HTML等、図表とデータ、印刷用条件、必要ならPDF、適用版と確認記録。v0.1.0の共通ツールは任意文書からのPDF自動生成を保証しない。

**正例**：未確認の項目を未確認と書き、結論への影響を示す。**反例**：未確認欄を空欄にして完了した資料のように見せる。

**基準版の根拠**：`rules/03-art-direction.md`、`04-design-system.md`、`06-review.md`、`07-content.md`。文書固有の構成と印刷条件は本規格で追加した。
