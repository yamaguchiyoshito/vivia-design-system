# vivia Design System

**思考に、形を与える。**

vivia-v0.4.18を基準に、Web、UI、記事、文書、HTMLスライド、ブランド素材を制作する共通規格です。ブランド・成果物・出力先を別々に指定し、人間とAIが同じ正本を参照します。図解はFIG Design System v0.1.0へ接続します。

**体系版 0.20.0 / ブランド基準 vivia-v0.4.18 / FIG規格 0.1.0。**

[閲覧サイト](https://yamaguchiyoshito.github.io/vivia-design-system/) · [配布版](https://github.com/yamaguchiyoshito/vivia-design-system/releases) · [利用開始](docs/getting-started.md)

## 作りたいものから始める

| 目的 | 入口 |
| --- | --- |
| 図説と具体例からルールを理解する | [図で学ぶデザイン規則](docs/visual-guide.md) |
| 作例を触り、表現を理解する | [5媒体の基準作例](examples/index.md) |
| 制作の条件を決める | [利用開始](docs/getting-started.md)・[視覚言語](docs/visual-dictionary.md) |
| ブランドを使い分ける | [vivia](brands/vivia.md)・[atlas](brands/atlas.md)・[play](brands/play.md)・[studio](brands/studio.md) |
| AIで制作する | [AGENTS.md](AGENTS.md)・[design-create](skills/design-create/SKILL.md) |
| 品質を確認する | [design-review](skills/design-review/SKILL.md)・[検証記録](docs/verification.md) |
| 別のAIへ導入する | [導入方法](adapters/README.md) |

## LPとUIの独立

Editorial System（LP）と Interface System（Quiet Instruments）を分離する。思索・探索・観測を区別し、試読・雨景では認識対象を明朝、操作をゴシックで表現する。[UI規則](media/ui.md)・[文字規則](foundations/typography.md)・[余白規則](foundations/layout.md)を参照。

## 環境の時間性

思索型UIは環境・認識対象・操作の時間を分離する。[Ambient Temporality（VDS-MOT-101〜108）](foundations/motion.md)は雨景の分単位の背景変化と停止条件を定義する。

## 認識の伝播

[Epistemic Propagation](foundations/information.md)（VDS-EPI-101〜108）は、波紋等のUIで根拠に沿った発見、共通接続、余韻、再起点化を扱う。物理的な演出と意味を分離する。

## 池の視線と儚い顕在性

[Pond Gaze / Ephemeral Presence](foundations/information.md)（VDS-EPI-109〜116）は、線画と余白を用いた思索型UIの顕在化・消失・定着・再発見を扱う。

## 世界の連続性

[World Continuity（VDS-WLD-001〜008）](foundations/world-continuity.md)は、島・散策・波際・投瓶を異なる認識のスケールとして扱う。統一するのは世界であって、風景ではない。意味の疎結合、非線形性、機能を持たない現象、元の知識の不変性を規定する。海洋テーマや固定順序を強制しない。

## 認識の外側にある世界

[External Disturbance](foundations/motion.md)（VDS-MOT-109〜115）は、World Continuityの非道具的な存在を思索型UIで具体化する。風・遠方波・漂流物・水面下の存在、希少性と静寂を扱う。

## 思考の切片

[Epistemic Fragment](foundations/information.md)（VDS-EPI-117〜123）は、原文の一文との出会い、可変の現れ、遅延する文脈、読解時間と少数表示を扱う。

## 邂逅の形式

[Modes of Encounter](media/world-motifs.md)（VDS-WLD-101〜112）は、散策・波際・投瓶の独立した視点、時間、記事の選び方と回復可能性を規定する。

## 先在する世界の散策

[Situated Wandering](media/world-motifs.md)（VDS-WLD-113〜120）は分岐・独立した視線・空白・場所の記憶・局所文脈を規定する。記事の順序から道を作らず、移動した結果として出会う。

## 選択を要求しない散策

[Effortless Wandering](media/world-motifs.md)（VDS-WLD-121〜126）は、自然に続く主経路、疎な小径と合流、同じ操作、最小限の道具を規定する。

## 風景の連続性

[Landscape Continuity](media/world-motifs.md)（VDS-WLD-127〜134）は分岐・合流を自然な風景に隠し、奥行き・構図・材質・空白の品質を規定する。[散策の実装計画](docs/wandering-landscape-implementation.md)はReaderへの採用手順であり、実装済みとは区別する。

## 共通化すること

規則は「情報の説明」「操作」「ブランド識別」「雰囲気」の役割を区別します。図の関係線、UIの境界、思想シンボルを同じ意味で扱いません。採用済みのロゴ資産は原本を使い、意味・座標・半径・比率を変えずに配置します。

vivia、atlas、play、studioは固有の配色・造形を持ちます。[Observe / Connect / Contrast / Layer / Transform / Expand](recipes/index.md)を、各媒体に適した制作手順へ展開します。

## 実行する

Python 3.11以上を使用します。図の描画にGraphviz、サイト生成にPandocが必要です。

```bash
git clone https://github.com/yamaguchiyoshito/vivia-design-system.git
cd vivia-design-system
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
# Ubuntu / WSL
sudo apt-get install graphviz pandoc fonts-noto-cjk

python3 scripts/design.py validate examples/01-atlas-ui/brief.json
python3 scripts/design.py resolve examples/01-atlas-ui/brief.json --output build/resolved.json
python3 scripts/build.py --all
python3 scripts/check.py --site
python3 -m unittest discover -s tests -v
python3 scripts/verify_bundle.py
python3 -m http.server 8000 --directory site
```

macOSではGraphvizとPandocを既存のパッケージ管理から導入し、日本語フォントを用意します。サイトと作例は外部CDN・アクセス解析・外部データ送信を使いません。

## 実装範囲

| 領域 | 0.20.0 |
| --- | --- |
| 規格 | 共通原則、4ブランド、7成果物、6制作パターン |
| 制作条件 | JSON/YAMLブリーフの検査、適用規則・トークン・資産・検査項目の解決 |
| デザイン値 | 役割別トークンと4ブランドCSS生成 |
| 資産 | A01 / B01-R1採用済みSVG、原本ハッシュ、使用条件 |
| 基準作例 | atlas UI、play記事、studio HTMLスライド、vivia表紙、FIG |
| 図解 | 固定FIG規格とオフラインの検査・SVG/Mermaid/表生成 |
| 配布 | 閲覧サイト、参照Markdown、制作・レビューの自己完結Skill |

PPTX・動画・印刷入稿データの専用自動生成は0.20.0の対象外です。HTMLスライドは編集可能なソースと印刷用表示を提供します。制作条件を解決するCLIは、任意の依頼から完成デザインを自動生成するAI本体ではありません。各AIが規格と素材を参照して制作し、実際の表示を確認します。

## 基準版と更新

[現在有効な仕様](governance/current-spec.md)と[基準版監査](governance/baseline-audit.md)を分けて管理します。v0.4.18の現行値・過去の変更・未実装の推奨を混在させません。既存FIGのCLI・FIG-IR・viviaプロファイルは変更せず、新体系から[固定版を参照](integrations/fig/README.md)します。

`site/`、`dist/`、`build/`は生成物です。正本を更新し、検証して再生成します。版管理は[運用規則](governance/versioning.md)を参照してください。

## ライセンス

コード・規格文書は[MIT](LICENSE)。採用済みブランド資産は[資産の利用条件](assets/README.md)を参照してください。FIGの同梱部分は元のMITライセンスを保持します。

## 周縁に存在する世界

[Peripheral World](foundations/world-continuity.md)（VDS-WLD-009〜014）は、周縁の持続する存在と中央の生まれて消える現象の対比を設計する。

## 材質の表現

[Material Expression](foundations/world-continuity.md)（VDS-WLD-015〜020）は周縁の自然物を少ない線と面で表し、同じ外乱への異なる応答を扱う。

## 認識の共鳴

[Epistemic Resonance](foundations/information.md)（VDS-EPI-124〜131）は、文章を生成せず、言葉の出会う条件を生成する種子型の波紋を規定する。

## 波際の洗練

[波際の規則](media/world-motifs.md)（VDS-WLD-135〜168）と[詳細実装計画](docs/shoreline-liminal-implementation.md)。自然な泡を許容し、同質の閉曲線の密集反復を避ける。

波際統合型投瓶：[Shoreline Drift](media/world-motifs.md)（VDS-WLD-169〜176）。


波際の空間整合性：[Spatial Coherence](media/world-motifs.md)（VDS-WLD-177〜182）、[実装計画](docs/shoreline-spatial-implementation.md)。


動的な波際：[Dynamic Littoral](media/world-motifs.md)（VDS-WLD-183〜188）、[実装計画](docs/shoreline-dynamic-implementation.md)。


波際の記憶：[Littoral Memory](media/world-motifs.md)（VDS-WLD-189〜194）、[実装計画](docs/shoreline-memory-implementation.md)。

## 設計提案（未採用）

[Diurnal Environment — 昼と夜の知識環境](media/day-night.md)は、配色だけではなく、認識操作・タブ集合・関係の顕在性・時間の条件を変える環境の提案です。[Reader採用計画](docs/day-night-environment-implementation.md)は現行12体験の分類と互換性・状態保持・段階検証を扱います。[カラー・表現トークン候補](tokens/day-night-proposal.json)には役割別のlight/dark、線・面・文字・余白・モーションの具体値を定義しています。すべて提案であり、0.20.0の現行規格や実装済み機能を変更するものではありません。

[Situated Fog 改訂2 — 定点に佇む、言葉が漂う](media/situated-fog.md) は、夜の霧タブを歩行や読解ではなく、静止した観測者の周囲で可知性が変わる場として定義する38規範候補です。[Reader改訂実装計画](docs/situated-fog-implementation.md)（5段階・11受入試験）と[候補トークン](tokens/situated-fog-proposal.json)を含みます。改訂前のReader PR #50は実装済みの比較対象ですが、本改訂は未採用・未実装。現行規格、Reader、公開サイトは変更しません。旧設計は[改訂1のコミット](https://github.com/yamaguchiyoshito/vivia-design-system/commit/a75d8a35e72b404a332dbba11dadcdce35659b67)を参照してください。
