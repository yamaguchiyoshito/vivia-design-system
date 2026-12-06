# 同じ題材、5媒体の基準作例

**ノートの断片から接続を発見し、他者に伝える。** ひとつの題材を、探索するUI・読む記事・投影するスライド・入口となる表紙・関係を示す図へ展開した。

| 作例 | ブランド・媒体 | 実際にできること | 制作条件と判断 |
| --- | --- | --- | --- |
| [01 ノートの探索](01-atlas-ui/index.html) | atlas / UI | 検索、カード・比較・関係の切替、詳細、空・読込・エラー状態の確認 | [制作記録](01-atlas-ui/README.md)・[brief](01-atlas-ui/brief.json) |
| [02 地図と照明を、同じ問いで読む](02-play-article/index.html) | play / 記事 | 本文を読む、題材と比較軸を切り替える、FIGを参照する | [制作記録](02-play-article/README.md)・[brief](02-play-article/brief.json) |
| [03 断片から、伝える形へ](03-studio-slides/index.html) | studio / HTMLスライド | 5枚を前後に移動、一覧表示、印刷・PDF用表示 | [制作記録](03-studio-slides/README.md)・[brief](03-studio-slides/brief.json) |
| [04 断片のあいだに、問いを置く](04-vivia-cover/cover.svg) | vivia / 表紙 | 1200×630の原本SVGを閲覧・編集 | [制作記録](04-vivia-cover/README.md)・[brief](04-vivia-cover/brief.json) |
| [05 元の記述を保ち、表現をつくる](05-figure/figure.svg) | FIG / 図解 | 図と関係表を読む、FIG-IRから再生成する | [制作記録](05-figure/README.md)・[brief](05-figure/brief.json) |

## 共通データを追う

正本は[story.json](story.json)。N01「街路樹の影」、N02「地図の縮尺」、N03「舞台の照明」、N04「比較のための問い」は、教材用に作成した架空のノートである。実際の観察・利用者データ・効果測定を含まない。H01は未確認の接続仮説。P01〜P04はこの作例で採用した制作上の原則である。

| 媒体 | 保持した意味 | 媒体に合わせて変えた表現 |
| --- | --- | --- |
| UI | N01〜N04の原文、比較属性、関係、H01の未確認状態 | 読む順序を固定せず、検索・選択・比較の操作へ展開 |
| 記事 | N02・N03の原文と同じ比較属性、H01の全文、P01〜P04 | 観測→比較→仮説→編集の読む順序を設定 |
| スライド | N02・N03の原文と比較属性、H01の全文、P01〜P04 | 一度に伝える論点を5枚へ分割。補足を本文より短縮 |
| 表紙 | 共通題材と「観測する・比べる・伝える」という制作の流れ | 記述・比較結果は省き、タイトルとB01-R1で入口を構成 |
| 図解 | P01・P03・P04。原文と新しい成果物の区別 | ノート・活動・仮説の記録・記事をFIGの型へ写像 |

同じ意味を保つことは、全媒体へ同じ画面を貼ることではない。原文・比較属性・仮説の状態を保ちながら、操作、読む順序、文字量、情報の抽象度を変えている。

## 再生成して使う

```bash
python3 scripts/build.py --all
python3 -m http.server 8000 --directory site
```

`http://localhost:8000/examples/index.html`から開く。HTML作例はサイト生成後の`assets/vds.css`を参照するため、上記のビルドを行ってから表示する。ローカルの静的ファイルだけで動作し、API、CDN、計測スクリプト、永続保存を使用しない。

共通原文を変える場合は`story.json`を編集し、記事とスライドの対応する生テキストを更新してから、次を実行する。ビルダーは引用文・比較属性・H01の一致を検査する。

```bash
python3 scripts/build_examples.py
```

生成対象は[story-data.js](story-data.js)、UIの[関連モデル](01-atlas-ui/relations.fig.json)、表紙SVGと来歴、FIGのSVG・関係表。生成済みファイルを直接書き換えず、JSON・HTML・[生成スクリプト](../scripts/build_examples.py)を更新する。HTML・CSS・JavaScriptの作例本体は編集可能な正本である。

## 範囲と確認

HTMLスライドを0.1.0の正式なスライド作例とする。PPTX・動画・商業印刷用データの自動生成は提供しない。表紙SVGはRGB・1200×630。FIGの構造検査は記述した関係の整合性を確認するもので、仮説の真偽や制作効果を検証しない。

ブラウザ表示、操作、モバイル、生成・配布の確認結果は[検証記録](../docs/verification.md)で実施範囲を確認する。各作例READMEには再利用時の具体的な確認手順を記す。

## 研究作例（基準作例とは別）

[Morphology Lab — 8つの表現形式](morphology-lab/index.html)：同一の架空ノートを組成・地層断面・交織・移送・重畳・空洞・展開・焦点で観測する。[制作記録](morphology-lab/README.md)・[構想](../docs/morphology.md)。

[Form Studies — 6つの造形作品](form-studies/index.html)：パラメータ操作・単発の変化・SVG出力を持つ造形実験。[研究記録](../docs/form-studies.md)。
