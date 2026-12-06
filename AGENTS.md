# vivia Design System — AIの入口

正本は foundations/、brands/、media/、tokens/、assets/registry.json。基準版は vivia-v0.4.18、FIG規格は fig-design-system v0.1.0。

## 制作と変更

1. README.mdとgovernance/current-spec.mdを読む。ブランド・成果物・出力先を別々に選ぶ。
2. scripts/design.py resolveで必要な規則と資産を確認する。
3. ロゴはassets/brandの原本を使う。図の意味、UIの操作、ブランドの識別、背景の雰囲気を混同しない。
4. 変更を担当する領域だけ編集し、生成物はビルドし直す。規格・トークン・作例・配布物の版を一致させる。
5. 内容、ブランド、媒体、操作、成果物の検査を区別して記録し、実行していない検証を合格にしない。

## 参照順

このリポジトリの共通入口から、該当ブランド、媒体、必要な制作パターンを読む。図解にはintegrations/fig/README.mdの固定版を適用する。媒体固有の規則を他領域へ拡張しない。利用者の明示的な依頼を優先し、未指定の原則変更は提案として記録する。

## 実装方針

Python 3.11以上。JSONを正本とし、Markdownは人間とAIが同じ文書を参照する。site/、dist/、build/は生成物。既存FIGリポジトリとvivia基準版は変更しない。外部解析サービスやCDNに依存しない閲覧サイトを作る。

## 表現形式の研究（任意参照）

UIの表現多様性を検討するときは[研究構想](docs/morphology.md)と[カタログ](examples/morphology-lab/catalog.json)、[操作作例](examples/morphology-lab/index.html)を参照する。candidate/prototypeは採用済み規範ではない。観測したい内容・データ・表現形式・符号化・操作を別々に選び、FIG固定規格を上書きしない。

造形そのものを探索する場合は[Form Studies](docs/form-studies.md)・[作品集](examples/form-studies/index.html)・[カタログ](examples/form-studies/catalog.json)を参照する。造形値は実測の知識量・意味・因果ではない。転用仮説を採用済み機能と扱わない。
