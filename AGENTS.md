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

## Editorial / Interface (0.17.0)

LPはEditorial System、操作するUIはQuiet Instrumentsを適用する。認識対象（明朝）・認識手段（ゴシック）・認識尺度（等幅数字）を区別し、systems.editorial / systems.interfaceを正本にする。試読・雨景の本文は明朝を維持する。UIの曲率・余白・状態・44px操作領域を確認し、実表示の未検証を明記する。

## World Continuity (0.17.0)

世界観モチーフを扱う場合は[世界の連続性](foundations/world-continuity.md)（VDS-WLD-001〜008）を読む。空間・時間・身体・主体性を独立に扱い、風景の共存と知識の実接続を分離する。固定順序や海洋テーマを強制しない。元記事と根拠へ戻れるようにする。通常の成果物は適用外。

## Modes of Encounter (0.17.0)

散策・波際・投瓶は[個別UI規則](media/world-motifs.md)とmotion.wandering / shoreline / bottleArrivalを読む。主体性、出典、回復、停止を区別する。

## Situated Wandering (0.17.0)

散策は[個別規則](media/world-motifs.md) VDS-WLD-113〜120 と motion.wanderingWorld を読む。先在する世界、分岐、視線、空白、場所の記憶を維持する。

## Effortless Wandering (0.17.0)

散策は[個別規則](media/world-motifs.md) VDS-WLD-121〜126 と motion.wanderingFlow を優先する。分岐で歩行を止めず、小径の誘いを一つに絞る。

## Landscape Continuity (0.17.0)

散策の景観は[規則](media/world-motifs.md) VDS-WLD-127〜134 と motion.wanderingLandscape、[Reader実装計画](docs/wandering-landscape-implementation.md)を参照。遮蔽・描画・記事操作の幾何を統一し、経路を特別扱いして隠さない。実装計画は未実施と区別する。

## Shoreline Liminal (0.17.0)

波際では[規則](media/world-motifs.md) VDS-WLD-135〜168、motion.shorelineLiminal、[実装計画](docs/shoreline-liminal-implementation.md)を参照。知覚制約を優先し、個別泡は禁止しない。


## Epistemic Corridor (0.21.0)

回廊は[個別規則](media/world-motifs.md) VDS-WLD-195〜200、motion.corridor と[実装仕様](docs/corridor-implementation.md)を参照。記事集合の固定、再訪の明示、連続遠近、利用者の停止と回復・原文への導線を保持する。


## Epistemic Galaxy (0.27.0)

銀河と星座は[個別規則](media/world-motifs.md) VDS-WLD-201〜218、229〜232、motion.galaxy と[銀河と光](docs/galaxy-light.md)を参照。闇を残し、光ごとに対応するデータを定義する。金色は候補専用。奥行きは作成日だけを表す。操作は画面そのものとアイコン（VDS-UIX-006）、時間は光の帯、星座の距離は弧で示す。全画面でも凡例を開けるようにし、札は小さく開く。原則と実装値（tuning）を区別し、発光をFIG・ロゴ・他媒体へ拡張しない。vivia-reader の favicon とヘッダーは B01-R1（VDS-VIV-003）。


## Deposited Record (0.29.0)

堆層は[個別規則](media/world-motifs.md) VDS-WLD-233〜244、motion.strata と[堆層と、考えが立っているもの](docs/strata.md)を参照。銀河の奥行きは「いつ書いたか」、堆層は「いまの考えは、何の上に立っているか」。目的は意味の気づきで、記録への忠実さは制約。色は vivia の既存色の一系統とし、濃さの意味は一つ（あとの層から使われた回数）。戻ってきた考えは題名で示し、線、点、目盛り、金色を使わない。言い切れないことは解釈だと示し、言えないことは描かない。離れると土台、近づくと間合い。近づいた画面は日時を残し、層のあいだは長さと時間の数字だけで示す。距離の操作は下の Nearer by the Layer Itself (0.34.0) に従う。実装値は vivia-reader の PR 105〜107。


## Observed Sky (0.25.0)

星空は[個別規則](media/world-motifs.md) VDS-WLD-219〜228 と motion.sky を参照。銀河の光はリンクの数、星空の暈は観察者がしたこと。景色はデータを表さず、その旨を文言で示す。記事の星は動かさず、またたかせない。またたきは景色の明るい星だけの例外で、他へ拡張しない。


## Before the Collision (0.30.0)

発見は[個別規則](media/world-motifs.md) VDS-WLD-245〜250、motion.discovery と[発見と、衝突の前](docs/discovery.md)を参照。組は偶然で、選ばせない。衝突は読む人の頭の中と、持ち出した文の先で起きるので、画面は描かない。画面は予感まで。二つは寄って触れる前に止まり、止まったあとは動かない。あいだの空白が操作で、押しても二つは動かない。つながりの示唆、説明、数、線を置かない。実装値は vivia-reader の PR 108。


## Parting Without Meeting (0.31.0)

発見で組を移る動きは VDS-WLD-251〜252 と motion.discovery の change / place を参照。いまの組は触れないまま離れ、次の組が寄って止まる。前も次も同じ向きで、左右に送らない。出会った組は溜めを短くして戻る。あいだの空白は題名の長さで動かさない。二組目以降の寄る距離を、組み上がった画面で測る。実装値は vivia-reader の PR 109。


## View Head (0.32.0)

画面の冒頭は [VDS-UIX-007](media/ui.md) と systems.interface.viewHead を参照。タブが名前を示す画面では、画面の中に名前を描かず、見出しは支援技術に残す。並ぶ画面の冒頭は同じ一行（左に一文か件数、右にアイコン）にそろえ、罫線と独自の面を持たせない。一文の言葉は削らない。面の色と画面の幅は対象外。実装値は vivia-reader の PR 110。


## Returning Hand (0.33.0)

庭は[個別規則](media/world-motifs.md) VDS-WLD-254〜261、motion.garden と[庭と、手が戻ったところ](docs/garden.md)を参照。庭は書いたあとで手が戻ったところ。砂は戻ったページの割合で波立ち、数や新しさでは波立たない。石は動かさない。戻らなかったことを放置として描かず、手入れを促さない。選ぶと数字と原文。自然の景色（砂、石、水）の筋や境は線で引かず、光と影、粒、面の明暗で見せる（VDS-WLD-253）。路線、リンク、星座など関係を示す線は対象外。実装値は vivia-reader の PR 112〜113。

## Nearer by the Layer Itself (0.34.0)

堆層の距離の操作は[個別規則](media/world-motifs.md) VDS-WLD-244（改訂）、262〜263 と motion.strata.controls を参照。距離は断面から抜いた一本の試料で選び、枠、円、文字のボタンを使わない。いまの距離は濃さと形の印で示す。選んだ層をもう一度押すと近づく。読み方の説明は、狭い画面と全画面では閉じ、押したアイコンのそばに開く。実装値は vivia-reader の PR 116。


## Breadth from Inside (0.35.0)

銀河の最初の画面と傾きは[個別規則](media/world-motifs.md) VDS-WLD-218、231、232（改訂）、264 と motion.galaxy の opening / depth / sheet を参照。銀河は全体の図としてではなく中から開き、円盤の端は枠の外へ続く。傾きは真横の手前まで進み、帯の厚みは時間。星座も観測点を軸に傾ける。説明は横の列に置かず、星を選んだときだけ小さな札で出す。実装値は vivia-reader の PR 115。


## Whole or Not at All (0.36.0)

描くのに時間がかかる静かな景色は [VDS-WLD-261](media/world-motifs.md)（改訂）と motion.garden.delivery を参照。作りかけの絵を先に出してあとから入れ替えない。仕上がるまでは景色の地の色だけにし、仕上がった絵が一度だけ静かに現れる。画面の応答は止めず、待ちは計算を速めて縮める。庭に限らない。動き続ける景色、現れ方が内容のもの、言葉での読み込み表示は対象外。実装値は vivia-reader の PR 135。


## Sag and Continuous Time (0.37.0)

銀河の撓みと日付の進みは[個別規則](media/world-motifs.md) VDS-WLD-218（改訂）、265 と motion.galaxy の depth / time を参照。傾けた銀河は硬い板にしない。面はまわりのページの作成日の平均で撓み、奥行きが表すのは作成日だけ。本物の銀河の S 字の反りは、対応するデータがないので描かない。日と日のあいだは次の記録へ向かう途中で、記録ではない。文字は常に丸一日を伝える。星座と軽減モーションでは一日ずつ切り替える。実装値は vivia-reader の PR 140。

## Written Over (0.40.0)

覆字（パック「痕跡」）は[個別規則](media/world-motifs.md) VDS-WLD-266〜270（改訂）、274〜276 と `motion.traces` を参照。0.38.0 の痕の四方式と一字名の例外は取り下げた。よく書く言葉を一回一字で書いた順に重ね、新しい字が古い字を覆う。はっきりさは近さ、濃淡は増減だけ。色は層とともに替わり、重ねでは系統が何周目かを表し、一色のときは何も表さない。昼は大胆で赤の系統を使わず、夜は淡い。金色は候補専用。再生は書いた順で、自分からは始めない。進みは飛ばさず、帯の印も日の途中を通る。作家の形は写さない。実装値は vivia-reader の PR 149、152、153、154。

## Size and Pace Are the Reader's (0.42.0)

覆字の設定は[個別規則](media/world-motifs.md) VDS-WLD-284 と `motion.traces.settings` を参照。文字の大きさと再生の速さは読む人が選ぶ。一つのアイコンのそばに小さな札で開き、雨景の設定と同じ形（項目名と三つの選択肢）にする。大きさと速さは意味を持たず、大きさで面を覆う回数が変わることは言葉で示す。自分からは再生しない。実装値は vivia-reader の PR 156。

## Read at the Seam (0.45.0)

継目は[個別規則](media/world-motifs.md) VDS-WLD-289〜292 と `motion.seams` を参照。継ぎ目は読んだ順の印で、リンクではない。二つの一節は継ぎ目で出会わせ、左の最後の行と右の最初の行を同じ高さに置く。継ぎ目に丸や記号を置かず、破れ目そのものを押す。替えるのは隣だけで、読んでいる一節は動かさない。並びは端末にだけ残し、二枚は読む人が押したときだけ写す。つながりを画面が説明しない。実装値は vivia-reader の PR 184、186。

## Round Again Only When Asked (0.44.0)

覆字のくり返しは[個別規則](media/world-motifs.md) VDS-WLD-288 と `motion.traces.repeat` を参照。再生の横のアイコン一つで、読む人が入れたときだけくり返す。最後の一回で書き終えた面を一息見せてから、最初の一回から書き直す。くり返しは再生を始めず、最初から入れておかない。実装値は vivia-reader の PR 169。

## Revolution and Rotation (0.39.0)

星座の中の動きは[個別規則](media/world-motifs.md) VDS-WLD-271〜273、213・265（改訂）と motion.galaxy.orbit を参照。公転はリンク、自転は書き直し。星は時間を動かしたときだけ観測点のまわりを回り、操作なしに回り続けない。弧は星が通ってきた道。手が入ったページの光は平たくし、回転させない。速さや向きを、対応するデータなしに作らない。実装値は vivia-reader の PR 142。

## Islands in the Air (0.43.0)

雲居（旧「沖合」、`#offing`）は[個別規則](media/world-motifs.md) VDS-WLD-277〜283（改訂）、285〜287 と motion.offing を参照。遠さは島ごとの「最後に書いてから」の時間だけ。島は地図の島で、載らないページは日ごとの小さな岩。寄っても霞は晴れない（霞は時間、大きさは読む人の場所）。遠い島は小さく淡くなるだけで消えず、横一列に並べず、島は島を突き抜けない。島は雲の海の上に静かに浮き、流れるのは雲だけ。急がせず、行きすぎさせない。上の面を縁を越えて垂らさず、縁の下は崖、根は層の段。影は島そのものの形で、円を置かない。同じページを持つ島のあいだには石を浮かべ、線で結ばない。再生は読む人が始める。海、波、飛沫、映り込みは取り下げた。遠い島を放置として描かず、書くことを促さない。実装値は vivia-reader の PR 120、134、155、157、161、162、163。

## The Reader Sends the Face (0.46.0)

試読の書体は [VDS-TYP-108](foundations/typography.md)（102、105 改訂）と `systems.interface.typeface` を参照。書体は読む人がアイコン一つで次へ送り、一覧や札から選ばせない。送るのは「いまだけ」で、次に開く書体は印を押して決める。決めるまでは明朝。替わるのは一節、本文、題名だけで、操作の文字は変えない。端末にない書体は同梱し、最初に押すまで読み込まない。雨景ほかの画面へ広げない。実装値は vivia-reader の PR 197。

## Own Time (0.47.0)

各刻は[個別規則](media/world-motifs.md) VDS-WLD-293〜300 と `motion.kakkoku` を参照。時間はページごとにあり、共通の物差しで古さを並べない。動かなかったページは描かず、闇を放置として見せない。ページは欠片で、数字のカウンターや粒にしない。欠片は三軸で転がり、一方向に流さない。手前は少なく静かに、速いものほど奥へ。塵は景色。押した一枚だけが遅くなる。滑らかさは意味を持たず、全画面では絵を画面の端まで広げる（絵でない画面へは広げない、VDS-UIX-008）。実装値は vivia-reader の PR 200、201。

## The Picture Is the Screen (0.48.0)

全画面は [VDS-UIX-008](media/ui.md) と `systems.interface.fullscreen` を参照。絵を見せる画面の全画面では、絵を端から端まで広げ、枠、余白、角丸を残さない。一文と操作は絵の上に重ねるか、絵の中の物の上に置く（石庭は軒と縁側）。重ねた行は絵への操作を通し、凡例はその下に開く。一つの比でしか描けない絵は引き伸ばさず、地の色を広げる。紙の面の画面には広げない。実装値は vivia-reader の PR 201、202、203。

## Picture and What Surrounds It (0.49.0)

画面の作りは [VDS-UIX-009](media/ui.md) と `systems.interface.sceneAndFrame` を参照。絵の画面は計算、景色、外側に分け、外側（冒頭の一行、アイコン、凡例、札）は共通の部品で描く。景色は外側を知らず、読む人の操作で変わったことだけを知らせる。毎こま変わるものは景色が書く。描く仕組みを替えるときは見た目、動きの意味、操作、フォーカスを変えず、前後を比べて確かめる。承認された景色を部品に合わせて描き直さない。波際と散策は適用外。実装値は vivia-reader の PR 176〜229。

## One i on Every View (0.50.0)

画面の読み方は [VDS-UIX-010](media/ui.md) と `systems.interface.readingNote` を参照。タブから開く画面には読み方の i を一つ置き、名前はどの画面でも一つにする。凡例のアイコンは i を兼ねる。自分からは開かず、押したアイコンのそばに小さく開く。もう一度押す、Escape、ほかの場所を押すで閉じ、Escape ではフォーカスを i に戻す。言うのは、印が何を表すか、何も表さないものは何か、押すと何が起きるか。入口のページには置かず、案内や紹介にしない。画面が説明しないと決めたものを読み方で説明しない。実装値は vivia-reader の PR 234、236。

## What Cannot Be Drawn Yet, and the Pack's Colours (0.51.0)

記録が少ないときの棚と、パックの色は [VDS-UIX-011、012](media/ui.md) と `systems.interface.shelfNotice` / `packLook` を参照。描けない画面、まばらな画面は、自分の単位（共通のページ数ではなく）で一文を言い、棚は足す前のパックにだけその一文を並べる。催促にしない。隠さない。パックは外側の色を一組名のり、自分の画面でだけ着る。絵には知らせず、絵の地と合わないときは先に外側を絵に合わせる。書体は含まない。実装値は vivia-reader の PR 232、237。
