---
name: design-create
description: vivia Design Systemに従い、vivia・atlas・play・studioのWeb、UI、記事、文書、HTMLスライド、ブランド素材を制作する。viviaのデザインで作る、媒体を越えて統一する、ブランド資産を使う、既存制作物を展開するときに使う。図解はfig-createとFIG固定版の意味規格へ接続する。
---
# viviaの規格から制作する

## 制作条件を解決する

1. ユーザーの目的・読者・出力先を読み、ブランドと成果物を選ぶ。既に指定された条件を再質問しない。不足が表現を左右する場合だけ確認し、軽微な選択は根拠とともに進める。
2. [現在有効な規則](../../governance/current-spec.md)と[共通原則](../../foundations/principles.md)を読む。基準はvivia-v0.4.18、体系は0.17.0。ユーザーの明示指示を優先し、基準からの変更を記録する。
3. 以下のJSONを出発点に制作ブリーフを作り、`python scripts/design.py resolve brief.json --output resolved.json`を実行する。Skill外側のscriptsを使う。必要なら同梱system/requirements.txtを実行環境へ導入する。

```json
{"version":"0.17.0","brand_baseline":"vivia-v0.4.18","brand":"play","artifact":"article","delivery":"browser","intent":"contrast","motion":"reduced","title":"比較から接続を発見する","audience":"知的探究を楽しむ読者","goal":"同じ軸で並べることで違いと新しい問いに気づく"}
```

4. 解決結果の規則・資産・出力形式を読む。Pythonを使えない環境では[選択ガイド](../../docs/getting-started.md)、該当するブランドと媒体を読み、機械検査は未実行と記録する。未対応形式の生成を実行済みと報告しない。

人が読む参照資料には[図説と具体例](../../docs/visual-guide.md)を使い、規則と見本をその場で照合できるようにする。

## 意味と表現を分ける

[視覚表現の役割](../../foundations/visual-roles.md)を適用し、情報の説明、操作、ブランド識別、雰囲気を区別する。因果・数量・確実性を装飾から付け足さない。

- [vivia](../../brands/vivia.md)／[atlas](../../brands/atlas.md)／[play](../../brands/play.md)／[studio](../../brands/studio.md)の固有表現を使う。
- ロゴは[資産台帳](../../assets/registry.json)の原本を参照する。A01は識別、B01-R1は思想表現。点・パス・半径を再描画しない。新規素材を原本へ上書きしない。
- [色](../../foundations/color.md)、[文字](../../foundations/typography.md)、[レイアウト](../../foundations/layout.md)、[情報設計](../../foundations/information.md)を読み、解決済みトークンから具体値を選ぶ。
- [モーション](../../foundations/motion.md)は役割と終了状態を先に決める。ブランド出現の時間を入力応答へ使わない。停止・動きの低減では情報と操作を残す。

## 媒体別に制作する

[Web](../../media/website.md)／[UI](../../media/ui.md)／[記事](../../media/article.md)／[文書](../../media/document.md)／[スライド](../../media/slides.md)／[ブランド素材](../../media/brand-asset.md)の該当手順を使う。[6つの制作パターン](../../recipes/index.md)から目的に必要なものを選ぶ。

図解は[FIG連携](../../integrations/fig/README.md)を読む。利用可能ならfig-createを使い、同梱固定版のCLIでFIG-IRを検査する。図の意味をブランドテーマで変更しない。FIGのv0.1.0はグラフ系7パターンをSVG/Mermaidへ描画し、時系列・比較・マトリクスは自動描画しない。図を手制作する場合も意味規格とレビューを適用する。

HTML、文章、SVG等の編集可能なソースを保持する。v0.17.0のスライド基準作例はHTMLデッキ。PPTX・動画の専用自動生成機能があるとは扱わない。他の制作ツールが利用できる場合も対応能力と実検証を記録する。

## 表示を確認し渡す

1. [アクセシビリティ](../../foundations/accessibility.md)と該当媒体の受入条件を確認する。コードの検査と実際の表示・操作確認を分ける。
2. 画面は対象幅、文書は印刷時、スライドは投影相当の大きさで確認する。元の情報、文字欠け、重なり、操作状態、静止状態を調べる。
3. 利用可能ならdesign-reviewへ成果物と制作ブリーフを渡す。未実施のチェックを合格にしない。
4. 完成物と編集ソース、適用版、参照元、確認した範囲、残る制約を渡す。公開や外部送信はユーザーが依頼した範囲で行う。

## Editorial / Interface (0.17.0)

LPはEditorial System、操作するUIはQuiet Instrumentsを適用する。認識対象（明朝）・認識手段（ゴシック）・認識尺度（等幅数字）を区別し、systems.editorial / systems.interfaceを正本にする。試読・雨景の本文は明朝を維持する。UIの曲率・余白・状態・44px操作領域を確認し、実表示の未検証を明記する。

## Ambient Temporality (0.17.0)

思索型UIの環境時間はVDS-MOT-101〜108と motion.ambientEnvironmentを参照。前景の速度・操作と独立させ、固定地形・連続揺らぎ・停止と非表示・軽減モーションを確認する。画素差と知覚評価は区別する。

## Epistemic Propagation (0.17.0)

認識の伝播を扱うUIではVDS-EPI-101〜108とmotion.epistemicPropagationを参照し、関係の根拠・顕在化・物理演出を分離する。方向、探索上限、積集合、余韻、再起点化、軽減モーションを確認する。

## Pond Gaze / Ephemeral Presence (0.17.0)

思索型の波紋にはVDS-EPI-109〜116とmotion.ephemeralPresenceを参照する。静かな池の視点、線画、能動・自律着水、言葉の顕在と消失、定着、必要時の根拠と余韻の再発見を確認する。常時表示と情報の保持を区別し、軽減モーション・停止・キーボードでもアクセスを維持する。

## World Continuity (0.17.0)

世界観モチーフを設計する場合は[World Continuity](../../foundations/world-continuity.md)（VDS-WLD-001〜008）の設計記録を使い、現象・空間・時間・身体・主体性・体験・不変量を明示する。必須遷移や根拠のない知識接続を加えない。機能を持たない現象を許容し、元記事・根拠・アクセシビリティを保つ。海洋テーマへの統一、実行時の世界モデル、新規トークン、新規タブを必須としない。通常の成果物は適用外。

## External Disturbance (0.17.0)

外乱を採用する思索型UIにはVDS-MOT-109〜115とmotion.externalDisturbanceを参照する。風は観察者の周囲、遠方波は視界の外、漂流物は水面、水面下の存在は見えない深さ。希少性、静寂、記事と操作の非干渉、停止と軽減を確認する。外乱を推薦や関係の尺度にしない。

## Epistemic Fragment (0.17.0)

切片型思索UIではVDS-EPI-117〜123とmotion.epistemicFragmentを参照する。原文の完結文、位置・出典、同一記事からの可変提示、切片単位の余韻、文章量に応じた時間、少数表示を確認する。抽出品質と読解時間の知覚評価を自動検査と区別する。

## Modes of Encounter (0.17.0)

散策・波際・投瓶は[Modes of Encounter](../../media/world-motifs.md)を参照。各モデルとトークンを分離し、シード・出典・入力・時間・復帰・静止操作を定義する。原文の切片を使う場合はEpistemic Fragmentも適用する。

## Peripheral World (0.17.0)

周縁を採用するPond GazeにはVDS-WLD-009〜014とmotion.peripheralWorldを適用する。枝・草・石・反射の非対称、部分としての存在、石の静止、既存の風への応答、中央の余白、停止・軽減・操作の非干渉を確認する。周縁を知識の尺度や操作対象にしない。

## Situated Wandering (0.17.0)

散策の制作は[個別規則](../../media/world-motifs.md) VDS-WLD-113〜120 に従う。シードから道・記事・ランドマークを先に生成し、経路選択と視線を分離する。空白を情報不足として埋めない。

## Material Expression (0.17.0)

自然物の造形を洗練する場合はVDS-WLD-015〜020とmotion.materialExpressionを参照する。先細り・選択的輪郭・少数の色面・自然な疎密・共通の風への材質別応答・溶ける境界を確認する。周縁の幅・数・位置、既存外乱の時間、石の不変性、中央の文章、操作、軽減モーションを保持する。

## Effortless Wandering (0.17.0)

[個別規則](../../media/world-motifs.md) VDS-WLD-121〜126 を参照。自然に続く主経路、任意の小径と合流、前後の連続操作、風景内の誘い、要求時の補助操作を設計する。

## Epistemic Resonance (0.17.0)

種子型の波紋ではVDS-EPI-124〜131とmotion.epistemicResonanceを参照する。AI生成を行わず、採集・播種・出会いの選択と根拠・来歴・余韻・同期失敗時の旧版保持を確認する。句法分類は意味理解とみなさない。

## Landscape Continuity (0.17.0)

[規則](../../media/world-motifs.md) VDS-WLD-127〜134 を参照し、曲がる道、遮蔽地形、植生、空気遠近法と材質を同じ世界座標で設計する。分岐と合流を同時に見せず、選択を要求しない。

## Shoreline Liminal (0.17.0)

[規則](../../media/world-motifs.md) VDS-WLD-135〜168 を参照。固定視点、透過・湿潤・白波の移流、独立寿命、密度に応じた泡の統合と疎な粒を設計。
