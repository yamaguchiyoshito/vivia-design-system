# Changelog

## 0.26.0 — 2026-12-26

- 追加：VDS-WLD-229（画面が第一の操作）、230（時間は光の帯）、231（全画面で残すもの）と、共通規則 VDS-UIX-006（文字のボタンをアイコンにする）。motion.galaxy に controls、timeBand、fullscreen を追加。
- 変更：VDS-WLD-213 の星座の距離を、図全体を囲む輪から、星の立つところだけの淡い弧へ。VDS-WLD-218 の傾きの操作の表現を、ボタンからキーボードとポインタへ。
- 対象外：スマートフォンの全画面での、選んだ星の説明の形（Reader 側で変更予定）。
- 互換性：既存のトークン値は不変。ブリーフversionを0.26.0へ更新。

## 0.25.0 — 2026-12-26

- 追加：Observed Sky（VDS-WLD-219〜228）と motion.sky。地上から見上げる空、記事の星は惑星、暈は自分がしたこと、見立ての線は仮、見ることと結ぶこと、空白の星、偶然の空、銀河への橋、動かない構図、またたきの例外。
- 例外：星空のまたたきを、VDS-MOT-104 と VDS-MOT-105 に対する星空限定の例外として記録（2026-12-26の所有者承認）。VDS-MOT-105 に参照を追記。他のモチーフへは拡張しない。
- 変更：VDS-WLD-204 の外から来た核の印を、線の輪から淡い光の輪へ。motion.galaxy.colour.incomingCore の値を変更し、tuning.incomingBand を追加。
- 互換性：既存のトークン値と他モチーフは不変。ブリーフversionを0.25.0へ更新。

## 0.24.0 — 2026-12-26

- 追加：VDS-WLD-218（奥行きは歴史）と motion.galaxy.depth。奥ほど古いページ、開いた時点の傾き、傾き0度での平面との一致、データのない揺れ・影・ぼかしの禁止、星座は平ら。
- 変更：VDS-WLD-201 と 203 に、奥行きだけが尺度（作成日）を持つことを追記。motion.galaxy.tuning.lightIntensity を、弱めた後の Reader 実装値に置き換え、状態を reader-implemented に変更。傾きの実装値を追加。
- 互換性：tuning.lightIntensity の haloStrength、coreStrength、direction、brightnessLogBase を削除。ブリーフversionを0.24.0へ更新。

## 0.23.0 — 2026-12-26

- 修正（実装との矛盾）：VDS-VIV-003 に、vivia-reader が B01-R1 を favicon とヘッダーの識別マークに使うことを追加。資産台帳の concept-symbol に用途を追加。資産ファイルと他の制作物の規則は不変。
- 修正（0.22.0と公開済み実装のずれ）：外から来た核の印を二重の輪から輪へ。星座では観測点だけに光条。合流の筋は合流した日だけで、光のための動きを追加しない。motion.galaxy.tuning を Reader の実装値に置き換え、状態を reader-implemented に変更。光の強さ（tuning.lightIntensity）は調整中のまま。
- 追加：VDS-WLD-213〜217（見立ての幾何、金の中空の輪の候補、吸収の痕跡、銀河の変遷、星への到達）と VDS-UIX-005（リンク先の予告）。
- 互換性：motion.galaxy.tuning の haloScale、mergerLinkSettleSeconds、tailVisibleDays を削除。colour.incomingCore の値を変更。ブリーフversionを0.23.0へ更新。

## 0.22.0 — 2026-12-26

- Epistemic Galaxy（VDS-WLD-201〜212）と motion.galaxy を追加。銀河と星座の呼び分け、過去の光、確かめた物語、闇の保持、光とデータの対応、対数の明るさ、芯と暈、光条、合流の光、観測点の光源、光の適用範囲を規定。
- 原則は確定、motion.galaxy.tuning は Reader 実装中の調整値。[銀河と光](docs/galaxy-light.md)に構想・出典・既存規則との整合を記録。
- 互換性：既存のトークン値、他モチーフ、FIG固定版、ブランド基準は不変。金色（accents.possibility）を候補専用とする扱いは銀河に限って明文化。ブリーフversionを0.22.0へ更新。

## 0.21.0 — 2026-12-20

- Epistemic Corridor（VDS-WLD-195〜200）と motion.corridor を追加。固定記事集合・再訪文脈・操作主体性・出典と回復を規定。旧値を保持。
- Reader向けMVP仕様と検証条件を追加。知覚品質・認識変容の効果は未検証。

## 0.20.0 — 2026-12-13

- Littoral Memory（VDS-WLD-189〜194）、motion.shorelineMemory を追加。広い寄せ引きと後退、水膜の排水・浸透、泡と湿潤の独立した余韻。
- 時間断面と100シードの評価条件を追加。旧値と他モチーフを保持。制作ブリーフ・例の版を更新。

## 0.19.0 — 2026-12-13

- Dynamic Littoral（VDS-WLD-183〜188）を追加。平均水際の移動と4.8〜8.2秒の寄せ引き、波群、沖からの連続到来、残留泡と瓶の慣性を規定。
- motion.shorelineDynamic、時間断面による評価計画、制作ブリーフ・例の版を更新。旧値を保持。

## 0.18.0 — 2026-12-13

- Spatial Coherence（VDS-WLD-177〜182）、motion.shorelineSpatial を追加。沖の波・瓶・泡・水際を共通の遠近で表現。画面外からの到来を規定。
- 旧トークンを保持。制作ブリーフと例の版を0.18.0へ更新。

## 0.17.0 — 2026-12-13

- Shoreline Drift（VDS-WLD-169〜176）、motion.shorelineBottleを追加。波際の環境と投瓶の偶発的到来を統合。旧プロファイル保持。

## 0.16.0 — 2026-12-13

- 波際の34規則 VDS-WLD-135〜168、motion.shorelineLiminal を追加。寄せ引き、湿潤、白波の生成・移流・減衰、粒度と知覚品質、露出した言葉を規定。
- 疎らな個別泡を許容し、閉曲線の密集反復を抑える。従来のトークンと他モチーフを保持。
- 実装計画、図説、制作・レビューSkill、検査条件を追加。ブリーフversionを0.16.0へ更新。

## 0.15.0 — 2026-12-12

- Landscape Continuity（VDS-WLD-127〜134）を追加。分岐と合流の不可視性、地形による遮蔽、遠近、景観のリズム、材質、非道具的な風景を規定。
- motion.wanderingLandscapeを追加し、旧プロファイルの数値とEpistemic Resonanceを保持。WLD-123の分岐間隔を新プロファイルへ整合。
- Reader向け実装計画、概念図、検査条件、Skillを更新。Reader実装は未実施。
- ブリーフversionを0.15.0へ更新。

## 0.14.0 — 2026-12-12

- Epistemic Resonance（VDS-EPI-124〜131）を追加。AIを使わない原文採集・播種・偶然の共在・選択理由・来歴・余韻を規定。
- motion.epistemicResonance、レビュー条件、テストを追加。ブリーフversionを0.14.0へ更新。


## 0.13.0 — 2026-12-12

- Effortless Wandering（VDS-WLD-121〜126）を追加。連続前進、任意の寄り道、疎な分岐、操作の一貫性、風景内の誘い、最小限の操作を規定。
- WLD-114の分岐停止を置換。motion.wanderingFlowを追加し、旧トークンとMaterial Expression等は維持。
- ブリーフversionを0.13.0へ更新。Readerは別リポジトリで実装・検証。

## 0.12.0 — 2026-12-12

- Material Expression（VDS-WLD-015〜020）を追加。自然物の先細り・選択的輪郭・材質・疎密・風への差異応答・溶ける境界を規定。
- motion.materialExpression、静止見本、レビュー条件、単体テストを追加。既存の構図・数値・Situated Wanderingは保持。ブリーフversionを0.12.0へ更新。


## 0.11.0 — 2026-12-12

- Situated Wandering（VDS-WLD-113〜120）を追加し、散策の分岐・視線・空白・段階開示・目印・局所文脈・再訪を規定。
- WLD-104〜106の逐次抽選・固定視点を空間型に整合。motion.wanderingWorldを追加し、旧トークン値とPeripheral World、波紋・波際・投瓶、FIGを保持。
- ブリーフversionを0.11.0へ更新。Readerは別リポジトリで実装・検証。

## 0.10.0 — 2026-12-12

- Peripheral World（VDS-WLD-009〜014）を追加。周縁の持続的存在、非対称、部分、外乱への応答、中央の余白を規範化。
- motion.peripheralWorld、概念見本、レビュー条件、テストを追加。既存の邂逅プロファイル・他トークンを保持。ブリーフversionを0.10.0へ更新。


## 0.9.0 — 2026-12-12

- Modes of Encounter（VDS-WLD-101〜112）を追加。散策・波際・投瓶の主体性・空間・時間・回復可能性を規定。
- motion.wandering / shoreline / bottleArrival、概念見本、制作・レビューSkill、参照解決、テストを追加。Epistemic Fragmentと既存値、ブランド資産、FIG固定版は保持。
- ブリーフのversionを0.9.0に更新する。Reader本体は別リポジトリで実装・検証する。

## 0.8.0 — 2026-12-12

- Epistemic Fragment（VDS-EPI-117〜123）を追加。原文の一文、同一記事の可変提示、出典、読解時間、少数表示を規範化。
- motion.epistemicFragment、概念見本、レビュー条件と単体テストを追加。既存値は保持。ブリーフversionを0.8.0へ更新。


## 0.7.0 — 2026-12-12

- External Disturbance（VDS-MOT-109〜115）を追加。風、遠方波、漂流物、水面下の存在を異なる空間の出来事として定義。
- motion.externalDisturbance、概念見本、レビュー条件、単体テストを追加。希少性、静寂、意味・操作との独立、停止条件を規範化。
- 既存トークン・LP・雨景の環境時間は不変。ブリーフversionを0.7.0へ更新。

## 0.6.0 — 2026-12-12

- World Continuity（VDS-WLD-001〜008）を新設。島・散策・波際・投瓶の異なる認識スケール、共存、意味の疎結合、非線形性、非道具的な現象、記事の不変性、世界の生成可能性を規範化。
- ブランド・UIの規則、静止概念見本、制作／レビューSkill、参照解決、閲覧導線、テストを更新。世界観モチーフを使用する場合に適用する。
- 既存のブランド基準、採用資産、トークンの具体値、FIG固定版、Pond Gazeは保持。移行時はブリーフversionを0.6.0へ更新。Readerの新規タブ・世界モデルは対象外。

## 0.5.0 — 2026-12-12

- Pond Gaze / Ephemeral Presence（VDS-EPI-109〜116）を追加。斜め視点、静かな背景、線画、能動・自律着水、顕在化と消失、注意の定着、必要時の操作面を規範化。
- EPI-102〜105の適用範囲を明確化。余韻の保持を常時表示から分離し、思索型では少数の直接接続を提示する。
- motion.ephemeralPresence、概念見本、制作・レビュー条件、単体テストを追加。旧トークンは保持。ブリーフversionを0.5.0へ更新。

## 0.4.0 — 2026-12-12

- Epistemic Propagation（VDS-EPI-101〜108）を追加。根拠付き伝播・干渉・余韻・再起点化と物理表現の独立を規範化。
- motion.epistemicPropagation、概念見本、制作・レビュー条件、単体テストを追加。
- 既存の環境時間・UI・LP・ブランド値は不変。ブリーフversionを0.4.0へ更新。

## 0.3.0 — 2026-12-12

- 思索型UIのAmbient Temporality（VDS-MOT-101〜108）を追加。時間階層・不変量・連続揺らぎ・自律性・停止を規範化。
- motion.ambientEnvironmentに雨景の時間尺度・範囲・シード・位相・反射の相関・更新間隔を追加。LPと操作モーションは不変。
- 規則の概念見本、トークン単体テスト、制作・レビュー条件を追加。移行時はブリーフversionを0.3.0へ更新。

## 0.2.0 — 2026-12-12

- Editorial / Interface Systemを分離し、Quiet Instruments、曲率・余白・書体の意味を規範化。
- 思索・探索・観測プロファイル、CSS生成・resolve・単体テスト・atlas作例を更新。
- 旧共通トークンは互換用、ブランド原始値・原本資産・FIGは不変。
- 移行：ブリーフversionを0.2.0に更新。新規UIは --vds-interface-*、LPは --vds-editorial-* を参照。

## 0.1.1 — 2026-12-06

- 人間向けの入口「図で学ぶデザイン規則」を追加。基盤・ブランド・媒体・認識操作に、図説、静止見本、正例と誤読例、読み方を掲載。
- 狭い画面では比較見本を縦に並べ、元の文字・条件・注記を読める状態で表示。
- 30ページを320・390・768・1440px幅で読むプレビューを追加。mainの更新は検証成功後に閲覧サイトへ公開する。
- プレビュー内のページ遷移を選択欄・別タブリンクへ反映。版の更新時は全検査後に配布物を公開し、既存リリースを上書きしない。
- HTML内の原本画像とリンクを、閲覧サイト・参照Markdown・Skillへ正しく引き継ぐ配布処理を追加。
- 規則の意味・ID、配色トークンの値、採用SVG原本、FIG固定版は0.1.0を継承。既存ブリーフをこの版で使う場合はversionを0.1.1へ更新。

## 0.1.0 — 2026-12-06

- vivia-v0.4.18の規則を、現在有効な仕様と変更履歴に整理。
- 4ブランド、7成果物、6制作パターンを組み合わせる制作体系を追加。
- ブリーフ検査、規則・トークン・資産の解決、CSS生成を実装。
- FIG Design System 0.1.0を固定参照し、意味規格と描画コードを同梱。
- 5媒体の基準作例、閲覧サイト、制作・レビューSkill、参照バンドルを追加。
- 専用PPTX/動画/印刷入稿生成と、複数製品の実機比較は今回の対象外。

