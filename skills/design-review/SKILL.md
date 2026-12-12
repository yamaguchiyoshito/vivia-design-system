---
name: design-review
description: viviaのWeb・UI・記事・文書・スライド・ブランド素材・図解を、内容、ブランド、媒体、操作、成果物の観点でレビューする。デザインの統一確認、読みづらさ、意味の誤読、モーションやロゴの違反、公開前の表示確認、制作物の改善依頼に使う。
---
# 根拠を残して制作物を確認する

## 対象を確定する

1. 対象の編集ソース、実際の表示、制作ブリーフを読む。既存の依頼からブランド・成果物・出力先を決め、分かる条件を再質問しない。
2. [現在有効な規則](../../governance/current-spec.md)を読み、基準版vivia-v0.4.18と体系0.17.0を確認する。ユーザーによる明示的な変更がある場合は採用条件として記録する。
3. ブリーフがあれば`python scripts/design.py resolve brief.json --output resolved.json`を実行し、必要な規則・資産・検査を特定する。コード実行ができなければ[選択ガイド](../../docs/getting-started.md)を用い、機械検査は未実施とする。
4. [共通原則](../../foundations/principles.md)、[表現の役割](../../foundations/visual-roles.md)、該当する[ブランド](../../brands/vivia.md)と媒体だけを読む。全制作物に図解の囲い・矢印規則を適用しない。

## 五つの観点を分けて確認する

| 観点 | 確認するもの |
| --- | --- |
| 内容 | 元資料との対応、根拠と仮説、数字の尺度・単位・期間、誤解を生む省略 |
| ブランド | 4ブランド固有の色・造形、[原本資産](../../assets/registry.json)、A01とB01-R1の用途、ロゴの形状 |
| 媒体 | [文字](../../foundations/typography.md)、[構図](../../foundations/layout.md)、読み順、出力サイズ、改ページ・印刷 |
| 操作 | 選択・フォーカス・読込中・空・エラー、キーボード、タッチ、戻る操作 |
| 成果物 | 編集ソース、参照元、規格版、生成物とソースの整合、未実施検査 |

ブランド：[vivia](../../brands/vivia.md)／[atlas](../../brands/atlas.md)／[play](../../brands/play.md)／[studio](../../brands/studio.md)。媒体：[Web](../../media/website.md)／[UI](../../media/ui.md)／[記事](../../media/article.md)／[文書](../../media/document.md)／[スライド](../../media/slides.md)／[ブランド素材](../../media/brand-asset.md)。

[色](../../foundations/color.md)・[モーション](../../foundations/motion.md)・[アクセシビリティ](../../foundations/accessibility.md)の受入条件を、実際の背景と操作状態で確認する。動きを止めた状態と完了状態で情報が残るかを見る。スクリーンショットだけでリンクやキーボード操作を検証済みにしない。

図解は[FIG連携](../../integrations/fig/README.md)の固定版で構造を検査し、出典や因果の妥当性は別に確認する。スキーマ合格を事実の証明にしない。

## 指摘と修正を記録する

指摘は「場所／観測した状態／適用ルールID／利用者への影響／修正案／確認方法」で記す。重要度と確実性を区別する。違反を確認できたもの、改善提案、未確認を分ける。好みを必須規則にしない。

結果は`pass`、`fail`、`not_tested`、`not_applicable`を使い分ける。後二者を合格件数へ含めない。モデル間比較、OS実機、印刷、利用権等を調べていない場合は確認済みと書かない。

レビューのみの依頼では元ファイルを変更しない。修正が依頼されている場合は対象を直し、影響する表示・操作を再確認する。ブランド原則・採用済み資産を変更する必要がある場合は、具体的な変更案として示す。

提出は重大な問題から順にまとめ、根拠となる原本と検証記録へ到達できるようにする。制約が残る場合は、利用に影響する範囲を説明する。

人間向けの参照資料では、[図説と具体例](../../docs/visual-guide.md)と照合し、抽象的な説明だけで実際の適用形を読者に推測させていないか確認する。

## Editorial / Interface (0.17.0)

LPはEditorial System、操作するUIはQuiet Instrumentsを適用する。認識対象（明朝）・認識手段（ゴシック）・認識尺度（等幅数字）を区別し、systems.editorial / systems.interfaceを正本にする。試読・雨景の本文は明朝を維持する。UIの曲率・余白・状態・44px操作領域を確認し、実表示の未検証を明記する。

## Ambient Temporality (0.17.0)

思索型UIの環境時間はVDS-MOT-101〜108と motion.ambientEnvironmentを参照。前景の速度・操作と独立させ、固定地形・連続揺らぎ・停止と非表示・軽減モーションを確認する。画素差と知覚評価は区別する。

## Epistemic Propagation (0.17.0)

認識の伝播を扱うUIではVDS-EPI-101〜108とmotion.epistemicPropagationを参照し、関係の根拠・顕在化・物理演出を分離する。方向、探索上限、積集合、余韻、再起点化、軽減モーションを確認する。

## Pond Gaze / Ephemeral Presence (0.17.0)

思索型の波紋にはVDS-EPI-109〜116とmotion.ephemeralPresenceを参照する。静かな池の視点、線画、能動・自律着水、言葉の顕在と消失、定着、必要時の根拠と余韻の再発見を確認する。常時表示と情報の保持を区別し、軽減モーション・停止・キーボードでもアクセスを維持する。

## World Continuity (0.17.0)

世界観モチーフを使用する場合は[World Continuity](../../foundations/world-continuity.md)（VDS-WLD-001〜008）を参照し、共存可能性、視点の独立、認識のスケール、意味の疎結合、元記事の不変性、非線形性、静けさ、拡張可能性を確認する。世界観の暗示を理由に操作・根拠・出典を隠さない。現象を機能と誤認させない。静止見本の確認と動作検証を分け、未実装・未検証は not_tested、モチーフを使わない成果物は not_applicable とする。

## External Disturbance (0.17.0)

外乱を採用する思索型UIにはVDS-MOT-109〜115とmotion.externalDisturbanceを参照する。風は観察者の周囲、遠方波は視界の外、漂流物は水面、水面下の存在は見えない深さ。希少性、静寂、記事と操作の非干渉、停止と軽減を確認する。外乱を推薦や関係の尺度にしない。

## Epistemic Fragment (0.17.0)

切片型思索UIではVDS-EPI-117〜123とmotion.epistemicFragmentを参照する。原文の完結文、位置・出典、同一記事からの可変提示、切片単位の余韻、文章量に応じた時間、少数表示を確認する。抽出品質と読解時間の知覚評価を自動検査と区別する。

## Modes of Encounter (0.17.0)

[Modes of Encounter](../../media/world-motifs.md)の逆移動、余韻、封入ID、待機不要、停止・軽減・キーボード、元記事、データ欠落と回帰を確認する。未実施は not_tested。

## Peripheral World (0.17.0)

周縁を採用するPond GazeにはVDS-WLD-009〜014とmotion.peripheralWorldを適用する。枝・草・石・反射の非対称、部分としての存在、石の静止、既存の風への応答、中央の余白、停止・軽減・操作の非干渉を確認する。周縁を知識の尺度や操作対象にしない。

## Situated Wandering (0.17.0)

[個別規則](../../media/world-motifs.md) VDS-WLD-113〜120 の世界の同一性、分岐と逆移動、視線、空白、局所文脈、段階開示、目印・再訪を検査する。実表示と知覚評価を別に記録する。

## Material Expression (0.17.0)

自然物の造形を洗練する場合はVDS-WLD-015〜020とmotion.materialExpressionを参照する。先細り・選択的輪郭・少数の色面・自然な疎密・共通の風への材質別応答・溶ける境界を確認する。周縁の幅・数・位置、既存外乱の時間、石の不変性、中央の文章、操作、軽減モーションを保持する。

## Effortless Wandering (0.17.0)

[個別規則](../../media/world-motifs.md) VDS-WLD-121〜126 の連続前進、分岐を選ばない場合、寄り道と合流、逆移動、選択肢の上限、軽減・キーボード・タッチ・全画面を検査。知覚上のストレスは実表示で別評価する。

## Epistemic Resonance (0.17.0)

種子型の波紋ではVDS-EPI-124〜131とmotion.epistemicResonanceを参照する。AI生成を行わず、採集・播種・出会いの選択と根拠・来歴・余韻・同期失敗時の旧版保持を確認する。句法分類は意味理解とみなさない。

## Landscape Continuity (0.17.0)

[規則](../../media/world-motifs.md) VDS-WLD-127〜134 の入口・合流の相互不可視、共通幾何、遮蔽記事、遠近、風景のみの静けさ、逆行、軽減・全画面を検証する。機械検査と人の知覚評価を分ける。

## Shoreline Liminal (0.17.0)

[規則](../../media/world-motifs.md) VDS-WLD-135〜168を検査。高密度の閉曲線・強い反復を避け、泡の自然さ・余白・記事の可読性・停止を人の知覚評価と分離して確認。医学的安全を保証しない。
