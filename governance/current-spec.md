# 現在有効な仕様

**vivia Design System：0.47.0。基準日：2026-12-30。** ブランドの基準版は`vivia-v0.4.18`、図解規格は`fig-design-system v0.1.0`。これらは異なる成果物の版であり、一つの番号へ統合しない。

## VDS-GOV-001 — 正本と適用範囲を分ける

| 情報 | 正本 | 適用 |
| --- | --- | --- |
| 共通の制作条件 | `foundations/` | 全ブランド・全媒体 |
| ブランドの思想・表現 | `brands/` | 選択したブランド |
| 媒体の制作・品質条件 | `media/` | 選択した成果物と出力先 |
| 認識操作の制作手順 | `recipes/` | 選択したintent |
| 色・サイズ・動きの値 | `tokens/` | 指定した役割と媒体 |
| 採用済み資産・来歴 | `assets/registry.json`と資産原本 | 指定された用途 |
| 図の意味・FIG-IR | [FIG統合](../integrations/fig/README.md)の固定版 | FIGと他媒体内のFIG |

必須：規則の適用範囲を越えて解釈しない。FIGの囲いをUIカードの意味へ、ブランドのモーション値を入力応答へ、Webの寸法を印刷の寸法へ自動転用しない。

利用者の明示的な指示で変更する場合は、対象範囲と採用した変更を記録する。既存の依頼で認められた作業について、規則の文言だけを理由に確認を繰り返さない。規則と実装の不一致は[基準版監査](baseline-audit.md)と変更履歴へ記録し、未指定の意味変更を行わない。

## 有効なブランド仕様

| ブランド | 基準色 | 造形・用途 |
| --- | --- | --- |
| vivia. | Forest `#192822` / Ivory `#F1EEE5` | 写真、有機的な軌道、静かな入口 |
| atlas. | Sage `#DCE4D4` | 関係線、地図、地層、観測と探索 |
| play. | Ochre `#E9CF87` | 幾何学、並置、比較と知的遊戯 |
| studio. | Blue-gray `#303943` | 製図、グリッド、分解と組立 |

この表は基準の概観であり、背景・文字・選択状態の組合せはトークンと該当ブランドの文書を読む。

## 現在有効なモーション

- B01-R1：導入300ms、五点420ms、静止330ms、第六点1400ms、計2450ms。透明度のみ、単発、完成形保持。
- play./studio.カード：420ms、330ms、1400ms。
- atlas.カード：順次接続、成長、結晶化。全体2550ms。廃止済みのAHAスパークを使わない。
- Home/Concept/About：背景と前景を分離し、停止・軽減・画面外停止を保持する。

詳細は[モーションの現行規則](../foundations/motion.md)。旧文書に「現行」と書かれた古い節から値を抜き出さない。

## v0.2.0の提供範囲

| 項目 | 提供内容 |
| --- | --- |
| 規格 | 4ブランド、7成果物種類、6認識操作の制作・レビュー条件 |
| 条件解決 | ブリーフの構造・組合せ検査と必要文書・資産の選択 |
| 値の配布 | 正本トークンからのCSS等の生成 |
| 基準作例 | UI、記事、HTMLスライド、静止表紙、FIG |
| FIG | 既存0.1.0への接続。意味・既存CLI・既存プロファイルを保持 |
| 配布 | 閲覧サイト、参照資料、制作・レビュースキル |

本版は任意の依頼から全媒体を自動生成する万能エンジンではない。PowerPoint・動画・商業印刷の自動生成、元viviaサイトの全機能移植、複数AI製品の実機比較は、実施済みの範囲と区別する。検証状況は[検証記録](../docs/verification.md)を参照する。

## 0.2.0 — LPとUIの独立

Editorial System（LP）と Interface System（Quiet Instruments）を分ける。書体・角丸・余白・密度の正本は systems.editorial / systems.interface。旧共通トークンは互換用、基準ブランド値とFIG固定版は不変。新規UIは[UI規則](../media/ui.md)・[文字](../foundations/typography.md)・[余白](../foundations/layout.md)を優先する。

## 0.3.0 — 環境の時間性

思索型UIのAmbient Temporalityを規範化する。環境時間の独立、時間階層、不変量、連続ノイズ、注意の非競合、連続性、自律性、静止を[モーション規則](../foundations/motion.md)で定義する。motion.ambientEnvironmentはLPのatmosphereおよびUIのinterfaceと別スコープである。

## 0.4.0 — 認識の伝播

波紋を作例として、[Epistemic Propagation](../foundations/information.md)を規範化する。motion.epistemicPropagationは探索深さ、顕在化時間、波の描画、表示上限を定義する。環境時間と物理演出は関係の根拠から独立する。既存のブランド、FIG、環境時間の値は不変。

## 0.5.0 — 池の視線と儚い顕在性

[ VDS-EPI-109〜116 ](../foundations/information.md)を追加し、保持と常時表示を分離する。EPI-102〜105の適用範囲を明確化。motion.ephemeralPresenceは思索型波紋の投影、線幅、時間、表示数、余韻を定義する。既存の一覧型伝播・LP・環境時間の規範値は保持する。

## 0.6.0 — 世界の連続性

[World Continuity](../foundations/world-continuity.md)（VDS-WLD-001〜008）を追加。世界の共存、認識のスケール、意味の疎結合、暗黙的な連続性、非線形な体験、非道具的な存在、認識対象の不変性、生成的な世界を規定する。世界観モチーフに限定して適用し、ブランド・媒体の固有規則、FIG固定版、既存トークンの値を保持する。投瓶などのUI実装や世界シミュレーションを含めない。

## 0.7.0 — 外乱

[External Disturbance](../foundations/motion.md)を追加。外乱の独立した時間・空間・意味、周辺で感じる風、希少性と有界な変形を規範化する。motion.externalDisturbanceはPond Gazeの任意プロファイル。既存のトークンは保持する。

## 0.8.0 — 思考の切片

[Epistemic Fragment](../foundations/information.md)（VDS-EPI-117〜123）を追加。原文の切片と記事の同一性、文脈の遅延開示、読解時間、少数表示を規範化する。motion.epistemicFragmentは思索型の任意プロファイルで、既存のPond Gaze・環境・外乱トークンは保持する。

## 0.9.0 — 邂逅の形式

[Modes of Encounter](../media/world-motifs.md)（VDS-WLD-101〜112）と motion.wandering / shoreline / bottleArrival を追加。散策・波際・投瓶の主体性、時間、状態、記事選択と復帰を規定。既存のWorld Continuity、Epistemic Fragment、波紋・外乱・FIG・トークン値は維持。

## 0.10.0 — 周縁に存在する世界

[Peripheral World](../foundations/world-continuity.md)（VDS-WLD-009〜014）を追加。周縁の手がかり、部分としての存在、非対称、時間の基準、外乱への応答、中央の余白を規定する。motion.peripheralWorldはPond Gazeの任意プロファイル。Modes of Encounterと既存の数値・規則を保持する。

## 0.11.0 — 先在する世界の散策

[Situated Wandering](../media/world-motifs.md)（VDS-WLD-113〜120）とmotion.wanderingWorldを追加。旧逐次抽選（WLD-106）を世界への事前配置と局所文脈に置換し、分岐・視線・疎密・場所の記憶を規定する。旧wanderingの数値は保持し、波紋・波際・投瓶・Peripheral World・既存資産・FIGを変更しない。

## 0.12.0 — 材質の表現

[Material Expression](../foundations/world-continuity.md)（VDS-WLD-015〜020）を追加。motion.materialExpressionは池の先細り、色面、材質別応答、溶ける反射を規定する。Situated Wanderingを含む既存規則とトークンを保持する。

## 0.13.0 — 選択を要求しない散策

[Effortless Wandering](../media/world-motifs.md)（VDS-WLD-121〜126）とmotion.wanderingFlowを追加。旧網状道路と分岐停止を連続する主経路・疎な小径・合流へ置換する。既存の空間、素材、周縁、波紋、波際、投瓶の規則とトークン値を維持。

## 0.14.0 — 認識の共鳴

[Epistemic Resonance](../foundations/information.md)（VDS-EPI-124〜131）を追加。規則ベースの採集・播種、出会いの選択、来歴、余韻を定義する。motion.epistemicResonanceを種子型に限定し、既存の切片型規則と各世界観を保持する。

## 0.15.0 — 風景の連続性

[Landscape Continuity](../media/world-motifs.md)（VDS-WLD-127〜134）とmotion.wanderingLandscapeを追加。散策の構造を露出させない遮蔽、遠近・構図・材質・風景の緩急を規定。旧0.13.0の短い小径を置換するが、旧値と連続歩行の操作、他のモチーフ・認識の共鳴・FIGを維持する。[Reader実装計画](../docs/wandering-landscape-implementation.md)を追加する。実装は未実施。

## 0.16.0 — 波際の洗練

[Liminal Presence / Foam Morphogenesis / Selective Realism / Foam Granularity / Perceptual Comfort](../media/world-motifs.md)（VDS-WLD-135〜168）と motion.shorelineLiminal を追加。泡自体を禁止せず、密度依存の統合・疎密・低コントラスト・時間の独立を規定する。旧トークン、Landscape Continuity、既存モチーフ、FIGを保持する。[Reader実装計画](../docs/shoreline-liminal-implementation.md)の実装および知覚レビューは別途判定する。

## 0.17.0 — 波際と投瓶の統合

VDS-WLD-169〜176 と motion.shorelineBottle を追加。旧値は維持。統合型のみ独立した投瓶画面を波際へ統合する。


## 0.18.0 — 波際の空間整合性

VDS-WLD-177〜182 と motion.shorelineSpatial を追加。波際の画面外連続・共通投影・物体の一定寸法を規定。旧値と他モチーフを保持。


## 0.19.0 — 動的な波際

VDS-WLD-183〜188 と motion.shorelineDynamic を追加。背景水位、長周期波、波群、個別の遡上・後退、同一波の伝播、時間断面を規定する。旧値・他モチーフを保持する。


## 0.20.0 — 波際の記憶

VDS-WLD-189〜194 と motion.shorelineMemory を追加。広い水際変動、負の後退、残留水膜と湿潤の分離、時間断面を規定する。旧値・他モチーフは保持する。


## 0.21.0 — 回廊

[VDS-WLD-195〜200](../media/world-motifs.md) と motion.corridor を追加。固定記事集合、観測文脈の再訪、連続的な遠近、利用者の停止・回復を規定。旧トークン、既存モチーフ、ブランド基準・FIG版は維持する。[実装仕様](../docs/corridor-implementation.md)。


## 0.22.0 — 銀河と星座

[VDS-WLD-201〜212](../media/world-motifs.md) と motion.galaxy を追加。リンクが作る構造を銀河、観測点からの見立てを星座と呼び分け、闇の保持、光とデータの一対一対応、対数の明るさ、希少な光条、期限のある合流の光を規定する。原則は確定、motion.galaxy.tuning は調整値。発光の許可は銀河に限定し、FIG・ロゴ・他のブランドと媒体の規則は維持する。[銀河と光](../docs/galaxy-light.md)。


## 0.23.0 — 実装との整合

[VDS-VIV-003](../brands/vivia.md) に vivia-reader での B01-R1 の用途（favicon、ヘッダーの識別マーク）を追加。銀河の光の規則を公開済みの実装に合わせ、[VDS-WLD-213〜217](../media/world-motifs.md) と [VDS-UIX-005](../media/ui.md) を追加。motion.galaxy.tuning は Reader の実装値。資産ファイル、ブランド基準、FIG版は維持する。


## 0.24.0 — 銀河の奥行き

[VDS-WLD-218](../media/world-motifs.md) と motion.galaxy.depth を追加。奥行きはページの作成日だけを表し、面の上の位置は引き続き尺度を持たない。光の強さは、所有者の確認後に弱めた Reader の実装値を記録した。


## 0.25.0 — 星空

[VDS-WLD-219〜228](../media/world-motifs.md) と motion.sky を追加。銀河は外から見た全体、星空は地上から見上げる空として役割を分ける。星空の景色は「光はデータを持つ」の対象外とし、暈だけが観察者の行為を表す。またたきは VDS-MOT-104 / 105 に対する星空限定の例外。銀河の外から来た核の印は淡い光の輪に改めた。


## 0.26.0 — 銀河の操作

[VDS-WLD-229〜231](../media/world-motifs.md) と [VDS-UIX-006](../media/ui.md) を追加。銀河の画面を第一の操作とし、時間の操作を光の帯で描き、全画面で残すものを定める。星座の距離は輪ではなく弧で示す。文字のボタンをアイコンにするときの条件は、全UIの共通規則とした。


## 0.27.0 — 全画面の凡例と札

[VDS-WLD-231](../media/world-motifs.md) を改め、全画面の中でも凡例を開けるようにした。[VDS-WLD-232](../media/world-motifs.md) を追加し、狭い画面では選んだ星の説明を小さな札で開く。光の意味が読めない状態と、説明が銀河を覆う状態をどちらも避ける。


## 0.28.0 — 堆層

[VDS-WLD-233〜241](../media/world-motifs.md) と motion.strata を追加。堆層は「いまの考えは、何の上に立っているか」を見せる。目的は意味の気づきで、記録への忠実さは制約とする。色は vivia の既存色の一系統で、濃さはあとの層から使われた回数だけを表す。あとから何度も使われた考えは題名で示し、線、点、目盛りを置かない。銀河の奥行き（VDS-WLD-218）とは、同じ作成日時から別のものを取り出す関係として分けた。Reader の実装は vivia-reader の PR 105。構想と経緯は[堆層と、考えが立っているもの](../docs/strata.md)。

## 0.29.0 — 堆層の二つの距離

[VDS-WLD-242〜244](../media/world-motifs.md) を追加。堆層は離れると「いまの考えは、何の上に立っているか」、近づくと「どんな間合いで書いていたか」を見せる。近づいた画面では日時を残し、層のあいだは長さと時間の数字だけで示す。段階は「近づく」「離れる」の二つのアイコンで切り替える。値は motion.strata の near と tuning（vivia-reader の PR 106、107）。

## 0.30.0 — 発見は衝突の前まで

[VDS-WLD-245〜250](../media/world-motifs.md) と motion.discovery を追加。発見は、書いた人がつないでいない二つを偶然に引き合わせる。衝突は読む人の頭の中と、持ち出した文の先で起きるので、画面は描かない。画面が渡すのは予感までで、二つは寄って触れる前に止まり、あいだの空白が操作になる。持ち出す文は橋を架けず、ぶつける。値は motion.discovery の tuning（vivia-reader の PR 108）。構想と経緯は [発見と、衝突の前](../docs/discovery.md)。

## 0.31.0 — 発見の組は、出会わないまま離れる

[VDS-WLD-251〜252](../media/world-motifs.md) を追加し、VDS-WLD-247 の戻り方を改めた。組を移るとき、いまの組は触れないまま離れて消え、次の組が寄って止まる。前も次も同じ向きで動き、順番を読ませない。すでに出会った組は溜めを短くして戻る。続けて押しても離れる動きは一回にする。あいだの空白は題名の長さで動かさない。値は motion.discovery の change と tuning（vivia-reader の PR 109）。

## 0.32.0 — 画面の中で、画面の名前を繰り返さない

[VDS-UIX-007](../media/ui.md) を追加。タブが名前を示している画面では、画面の中に同じ名前を描かず、見出しは支援技術にだけ残す。並ぶ画面の冒頭は、高さ、間隔、文字の大きさと色が同じ一行にそろえ、左に一文か件数、右にアイコンの操作を置く。行は罫線と独自の面を持たない。値は systems.interface.viewHead（vivia-reader の PR 110）。面の色と各画面の幅はこの規則の対象外。

## 0.33.0 — 庭は手が戻ったところ、景色の線は線で描かない

[VDS-WLD-253〜261](../media/world-motifs.md) と motion.garden を追加。VDS-WLD-253 は自然の景色に共通の規則で、景色の中の筋や境を線として引かず、光と影、粒の疎密、面の明暗の移り変わりで見せる。関係や順序を示す線は対象外。VDS-WLD-254〜261 は庭の規則で、庭は書いたあとで手が戻ったところを表し、砂は戻ったページの割合で波立ち、石は動かず、戻らなかったことを放置として描かない。値は vivia-reader の PR 112 と 113。構想と経緯は [庭と、手が戻ったところ](../docs/garden.md)。Reader の DESIGN.md にある GDN-001〜017 は実装側の詳細として残る。

## 0.34.0 — 堆層の距離は一本の試料で選び、層をもう一度押すと近づく

[VDS-WLD-244](../media/world-motifs.md) を改め、VDS-WLD-262〜263 を追加。距離は「近づく・離れる」の二つのアイコンではなく、断面から抜いた一本の試料の三つの部分で選ぶ。いまの距離は濃さと形の印で示す。選んだ層をもう一度押すと一段近づき、＋ と − のキーでも動く。読み方の説明は、狭い画面と全画面では閉じ、押したアイコンのそばに開く。motion.strata.controls を作り直した。値は vivia-reader の PR 116。Safari、Firefox、実機のタッチ、読み上げ、強制カラーの実表示は未検証。

## 0.35.0 — 銀河は中から開き、真横の手前まで傾く

[VDS-WLD-264](../media/world-motifs.md) を追加し、VDS-WLD-218、231、232 を改めた。銀河は中から見た広がりとして開き、円盤の端は枠の外へ続く。傾きは正面から真横の手前まで進み、真横に近い帯の厚みが時間を表す。星座も観測点を軸に傾けられる。選んだ星の説明は横の列ではなく、銀河の上の小さな札で出す。凡例のアイコンは通常の画面にも置く。値は vivia-reader の PR 115（最初の傾き 55度、上限 85度）。実機のタッチ、701〜800px の幅、読み上げ、強制カラーの実表示は未検証。

## 0.36.0 — 仕上がった絵だけを見せる

[VDS-WLD-261](../media/world-motifs.md) を改めた。描くのに時間がかかる静かな景色は、作りかけを先に出さず、仕上がった絵が景色の地の色から一度だけ現れる。画面の応答は止めない。庭だけでなく、同じ条件の景色すべてに当てはまる。対象外は、はじめから動き続ける景色、現れ方が内容のもの、言葉での読み込み表示。値は motion.garden.delivery と tuning（vivia-reader の PR 135）。

## 0.37.0 — 銀河は撓み、日と日のあいだも時間が進む

[VDS-WLD-218](../media/world-motifs.md) を改め、VDS-WLD-265 を追加した。傾けた銀河は硬い板ではなく、面そのものが、まわりのページの作成日の平均で撓む。一つのページは、近所より古いか新しいかのぶんだけ面から離れる。奥行きが表すのは、これまでどおり作成日だけである。日付は一日ごとに切り替わらず、日と日のあいだは、記録された一日から次の一日へ向かう途中として描く。文字で伝えるものは常に丸一日のものである。星座の中と軽減モーションでは一日ずつ切り替える。値は motion.galaxy の depth / time / tuning にあり、vivia-reader の PR 140 の実装値である。

## 痕跡と覆字（0.38.0、0.40.0 で改訂）

[世界表現 VDS-WLD-266〜270、274〜276](../media/world-motifs.md) と `motion.traces` は、パック「痕跡」の画面「覆字」に適用する。0.38.0 の四方式の比較と一字名の例外は 0.40.0 で取り下げた。色は層とともに替わり、昼は大胆で赤の系統を使わず、夜は淡い。再生は自分からは始めない。既存の他の景色と基準ブランドは変更しない。

## 覆字の設定（0.42.0）

[VDS-WLD-284](../media/world-motifs.md) と `motion.traces.settings` を追加した。覆字の文字の大きさと再生の速さは読む人が選ぶ。設定は一つのアイコンのそばに小さく開き、雨景と同じ形（項目名と三つの選択肢）にそろえる。大きさも速さも意味を持たず、大きさで面を覆う回数が変わることは言葉で示す。Reader の実装値は PR 156。

## 継目（0.45.0）

[VDS-WLD-289〜292](../media/world-motifs.md) と `motion.seams` を追加した。継目（`#seams`）に適用する。継ぎ目は読んだ順の印で、書いた人のリンクとは別に示す。二つの一節は継ぎ目で出会わせ、継ぎ目に記号を置かない。替えるのは隣だけ。並びは端末にだけ残し、二枚は読む人が押したときだけ写す。発見（偶然の二つ、衝突の前）とは別の規則で、互いに持ち込まない。Reader の実装値は PR 184、186。

## 各刻（0.47.0）

[VDS-WLD-293〜300](../media/world-motifs.md) と `motion.kakkoku` を追加した。各刻（`#kakkoku`、痕跡パック）に適用する。ページごとの固有の周期で転がる光の欠片を定め、数字のカウンター、粒の集まり、一方向の流れ、うるさい手前を退ける。闇は記録の大半として残す。滑らかさと全画面の形（VDS-WLD-300）は vivia-reader の PR 201 の形で、ほかの画面の全画面には広げていない。実表示は Chromium の 1440px と 390px だけで確かめ、本物の GPU、Safari、Firefox、実機、タッチ、読み上げは未検証。

## 試読の書体（0.46.0）

[VDS-TYP-108](../foundations/typography.md) と `systems.interface.typeface` を追加し、VDS-TYP-102、105 を改めた。試読（`#shidoku`）に適用する。書体は読む人がアイコン一つで次へ送り、一覧から選ばせない。送るのは「いまだけ」で、次に開く書体は読む人が印を押して決める。決めるまでは明朝。書体は意味を持たない。雨景ほかの画面と、操作の文字、ワードマークには広げない。実装値は vivia-reader の PR 197。

## 覆字のくり返し（0.44.0）

[VDS-WLD-288](../media/world-motifs.md) と `motion.traces.repeat` を追加した。覆字の再生は、読む人がくり返しを入れたときだけ、最後で一息おいて最初の一回から書き直す。くり返しは再生の横のアイコン一つで、再生を始めない。Reader の実装値は PR 169。

## 公転と自転（0.39.0）

[世界表現 VDS-WLD-271〜273](../media/world-motifs.md) と `motion.galaxy.orbit` は銀河の星座に適用する。VDS-WLD-213 と 265 を改訂した。星空、痕、ほかの景色と基準ブランドは変更しない。

## 雲居の島々（0.41.0、0.43.0 で空へ改訂）

[世界表現 VDS-WLD-277〜283、285〜287](../media/world-motifs.md) と `motion.offing` は、パック「異界」の画面「雲居」（旧「沖合」、`#offing`）に適用する。0.43.0 で島を海の上から空の中へ移した。遠さは島ごとの「最後に書いてから」の時間だけで、霞は時間、大きさは読む人のいる場所という決まりは変わらない。取り下げたのは、海、波、飛沫、映り込み、水平線の向こうへ沈める決まり。足したのは、遠い島が消えず並ばず突き抜けないこと、島は静かに浮き流れるのは雲だけであること、読む人が始める再生と建て増し、平らな所が地面で急な所は岩であること、影は島そのものの形であること、同じページを持つ島のあいだの石。tuning は vivia-reader の PR 120、134、155、157、161、162、163 の実装値。実機のタッチ、読み上げ、Safari、Firefox は未検証。
