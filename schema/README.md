# 制作ブリーフ

[brief.schema.json](brief.schema.json) は入力の構造、[routing.json](routing.json) は媒体・出力先の対応と必須参照を定義する。規格版は0.17.0、ブランド基準版はvivia-v0.4.18。

```json
{
  "version": "0.17.0",
  "brand_baseline": "vivia-v0.4.18",
  "brand": "play",
  "artifact": "article",
  "delivery": "browser",
  "intent": "contrast",
  "title": "ノートの断片から接続を見つける",
  "audience": "知識を記事に編集する人",
  "goal": "観測した内容と新しい関係の仮説を区別して伝える",
  "motion": "reduced",
  "contains_figure": true,
  "figure_spec": "fig-design-system@0.1.0"
}
```

必須はversion、brand_baseline、brand、artifact、delivery、intent、title、audience、goal。その他のキーはスキーマにあるものだけを使う。JSON/YAMLに対応し、重複キー、YAMLエイリアス、merge、制御文字、非有限数を拒否する。入力の上限は256 KiB。

`motion`省略時はreduced。print/chatでは静止が有効になる。停止や軽減の設定でも最終情報を保持する。`identity`省略時はA01/identification。シンボル不要なら`{"symbol":"none","purpose":"none"}`。B01-R1はviviaのwebsite/brand-asset/slidesのconcept用途だけに指定できる。ロゴ原本の形状は変えない。

`outputs`はhtml/md/svg/mermaidの部分集合。利用可能な形式はartifactとdelivery双方の条件を満たす必要がある。PPTX・動画・印刷入稿データの自動生成は0.17.0に含めない。`contains_figure`をtrueにするとFIGの必須資料と固定runtimeも解決する。`figure_profile`は既存FIGの値を明示指定できる。

```bash
python3 scripts/design.py validate examples/02-play-article/brief.json --json
python3 scripts/design.py resolve examples/02-play-article/brief.json --output build/article-context.json
```

解決器はローカル参照とハッシュを検査して、規則・トークン・原本資産・制作手順・確認項目を返す。返却する`reference_root`は、この実行で参照した正本または配布snapshotの絶対パス。`references[].path`、`assets[].path`、`figure.cli`は、このルートを基準に解決する。作業ディレクトリがリポジトリ外でも原本を特定できる。

成果物を生成した、事実が正しい、視覚品質が合格といった判定は行わない。検査診断の`VD-`接頭辞と、規範ルールIDの`VDS-`を区別する。

World Continuity（[VDS-WLD-001〜008](../foundations/world-continuity.md)）は共通参照に含まれる。世界観モチーフがある場合に限りレビュー項目を適用する。モチーフ設計記録は制作記録であり、追加のブリーフキーや新しい実行時スキーマではない。

UIの参照解決に [Modes of Encounter](../media/world-motifs.md) を含める。該当するモチーフだけに適用する。

空間型散策のレビューは [Situated Wandering](../media/world-motifs.md)（VDS-WLD-113〜120）を参照する。

連続歩行型散策のレビューは [Effortless Wandering](../media/world-motifs.md)（VDS-WLD-121〜126）を参照する。

Landscape Continuity採用時のレビューは [VDS-WLD-127〜134](../media/world-motifs.md) を参照。Readerの実装計画は規格と実装の間をつなぐ参考資料であり、実装済みの証明ではない。

波際の追加レビューは [VDS-WLD-135〜168](../media/world-motifs.md) を参照。
