# FIGとの接続

**固定版：FIG Design System 0.1.0。** 上流コミットは `4e80e765613ddaa6005403cdc00380adda0b7415`。版・ファイル・SHA-256は [lock.json](lock.json) に記録する。

## VDS-FIG-001 — 意味の規則を保持する

図解では [意味文法](vendor/spec/semantic-grammar.md)、[視覚文法](vendor/spec/visual-grammar.md)、[主張と根拠](vendor/spec/epistemic-grammar.md)、[適合判定](vendor/spec/conformance.md) を適用する。UIの枠、ブランドのモチーフ、背景の演出へFIGの意味を拡張しない。

ブランドは図の周囲の見出し・背景・余白へ適用する。FIGのノード種別、矢印、出典、根拠の状態、既存プロファイルを変更しない。図は白い中立面 `.vds-figure` に配置できる。白背景SVGを暗い面に置く場合も、文字のコントラストを維持する。

## VDS-FIG-002 — 上流の固定版を実行する

`vendor/` はコード・スキーマ・トークンを原本のバイト列のまま含む。規格Markdownのうち同梱しない参考資料へのリンクのみ、固定タグのGitHub URLへ置換する。置換前後のハッシュをlockに分けて記録する。上流のMIT Licenseを保持する。Skill本文は同梱せず、配布Skillの入口を増やさない。

```bash
python3 integrations/fig/vendor/scripts/fig.py validate examples/05-figure/example.fig.json
python3 integrations/fig/vendor/scripts/fig.py render examples/05-figure/example.fig.json --format svg --output build/figure.svg
```

Python依存はルートのrequirements.txt、SVG描画にはGraphvizが必要。テーブル生成はGraphvizを必要としない。資料の参照や出典URLを自動取得しない。

## VDS-FIG-003 — 対応範囲を明示する

構造・因果・依存・ネットワーク・階層・循環・変容の7パターンはSVG/Mermaid生成に対応する。時系列・比較・マトリクスは関係表のみ自動生成し、SVG/Mermaidへの未対応変換はエラーになる。数値チャートの尺度や期間の検査をFIGの構造検査で代替しない。

ブランド・媒体を変更しても、同じFIG-IRの主張と関係は変えない。FIGプロファイルは明示指定を優先し、省略時は投影=presentation、チャット=inline-chat、印刷=editorial、ブラウザ=defaultを選ぶ。`vivia`という旧FIGプロファイルはviviaサイト全体のブランド定義ではない。

関連：[制作ブリーフ](../../schema/README.md)・[ブランドと媒体の規則](../../governance/current-spec.md)
