# 操作するUIを制作する

**規格版：0.17.0。指定：`artifact: ui`。** 検索、比較、選択、編集、保存など、利用者の行動を支える画面に適用する。

<section class="reference-example" aria-labelledby="ex-media-ui">
<p class="sample-label">状態の見本 · 検索結果が0件のとき</p>
<h2 class="example-heading" id="ex-media-ui">同じ「空白」でも、理由と戻り方を示す</h2>
<p>以下は架空の検索画面の静止見本。枠内の検索欄・ボタン風の表示は操作できない。</p>
<div class="example-grid">
<div class="specimen bad">
<p class="sample-label">誤読例 · 何が起きたか不明</p>
<div style="border:1px solid #46614C;padding:10px 12px;margin-bottom:20px">検索：海</div>
<div style="min-height:180px;background:#F5F5ED;border:1px solid #C6CEC0;display:grid;place-items:center"><span style="color:#46614C;font-size:18px">表示するものがありません</span></div>
<p class="sample-note">データ未登録・検索0件・読込失敗を区別できず、次の操作も分からない。</p>
</div>
<div class="specimen good" style="background:#E9EEE3;color:#263D30;--sample-muted:#46614C">
<p class="sample-label">正例 · 理由と回復を対応させる</p>
<div style="border:1px solid #46614C;padding:10px 12px;margin-bottom:20px">検索：海</div>
<div style="background:#F5F5ED;padding:20px;border:1px solid #849889"><p style="font-size:21px;margin:0 0 12px"><strong>「海」に一致するノートは0件です</strong></p><p>検索語を短くするか、条件を解除してください。</p><span class="sample-button" style="display:inline-block;background:#354C3D;color:#FFFFFF;padding:10px 14px">検索をクリア</span></div>
<p class="sample-note">検索対象・件数・次にできる行動を文章で示す。</p>
</div>
</div>
<p class="example-reading"><strong>見る場所：</strong>①現在の検索語、②0件になった対象、③回復操作。0件の間にカード・比較・関係を切り替えても、選択状態は最後の操作と一致させる。</p>
<p><a href="../examples/01-atlas-ui/index.html">atlas UIで「海」と検索して確認する</a> · 対応する規則：VDS-UIX-001〜003。</p>
</section>

## VDS-UIX-001 — 行動と結果を対応させる

必須：主要な行動、その対象、結果が画面から分かるようにする。操作ラベルには実際に起きることを書く。選択した対象を保ちながら一覧・比較・詳細を切り替え、切替のたびに利用者が対象を選び直す負担を避ける。

## VDS-UIX-002 — 状態を設計する

| 状態 | 必要な表現 |
| --- | --- |
| 通常 | 何を操作できるか |
| ホバー・フォーカス | 操作対象がどれか |
| 選択・展開 | 現在の対象・表示範囲 |
| 無効 | 操作できないことと、必要なら理由 |
| 読込中 | 処理の対象と継続中であること |
| 空 | データがないのか、検索結果がないのか |
| エラー | 何が失敗し、どう回復できるか |
| 完了 | 何が変わったか |

必須：実装する機能に必要な状態を備える。存在しない非同期処理のために偽の待ち時間を追加しない。選択やエラーを色だけで示さない。状態遷移を確認できるサンプル入力を用意する。

## VDS-UIX-003 — 操作方法を一つに限定しない

必須：キーボードで主要操作へ到達でき、フォーカスが見えること。ホバーでしか読めない必須情報を置かない。タッチではホバー演出を前提にせず、通常の操作として成立させる。タブや開閉は表示と状態属性を一致させる。

## VDS-UIX-004 — データの所在と保存を明確にする

必須：ローカル、外部取得、永続保存のどれを使うかを実装に合わせて説明する。取り込みデータを扱う場合、保存・書き出し・公開を区別する。個人データを公開作例へ混ぜない。HTMLへ挿入するデータはエスケープする。

**制作物**：画面ソース、状態と操作の一覧、作例用データ、確認記録。元サイトのCosense連携やすべてのatlasモードを実装したことにはしない。

**正例**：検索結果が0件なら検索語を示し、条件を戻す操作を用意する。**反例**：検索失敗もデータ未登録も同じ無言の空白にする。

**基準版の根拠**：`rules/02-website.md`、`04-design-system.md`、`06-review.md`、`07-content.md`。状態一覧は媒体横断化のため具体化した。

## VDS-UIX-005 — リンク先を予告する

必須：同じ見た目の項目が、製品内の画面と外部のページの両方へ進む場合、開く前に行き先の違いが分かるようにする。外部のページを新しいタブで開く項目には「↗」を付け、支援技術には「新しいタブで開く」と伝える。記号を、ホバーできない端末で唯一の手掛かりにしない。vivia-reader では、査読済みの記事は試読へ、それ以外は元のページへ進む。

## VDS-UIX-006 — 文字のボタンをアイコンにする

必須：文字のボタンをアイコンに替えるときは、三つを保つ。支援技術が読む名前、ポインタを重ねたときの名前、44px以上の操作領域である。名前の中にしかない事実を作らず、同じ内容を画面内の文言でも読めるようにする（VDS-UIX-003）。状態で意味が変わるアイコンは、名前も状態に合わせて変える（再生と停止）。フォーカスは背景に対して3:1以上の輪で示す（VDS-COL-004）。形が似た操作（全画面と全体表示）は、置く場所と出る条件で区別する。

## VDS-UIX-007 — 画面の中で、画面の名前を繰り返さない

必須：タブなどの移動の操作が画面の名前を示している場合、画面の中に同じ名前を描かない。見出しは文書に残し、支援技術にだけ読ませる。名前の代わりに、その画面でいま見えているものを言う一文か件数を置く。一文の言葉は、名前を消すために削らない。

必須：並ぶ画面の冒頭は、同じ一行にそろえる。行の始まる高さ、行の高さ、本体までの間隔、文字の大きさと色を画面ごとに変えない。左に一文か件数、右にアイコンの操作を置く（VDS-UIX-006）。操作のない画面でも行の高さを保ち、本体の始まる高さをそろえる。行は罫線と独自の面を持たず、その画面の面の上に置く。数は等幅数字で示す。

推奨：値は一か所に置き、各画面が同じ値を参照していることを自動で検査する。vivia-reader では路線、地図、堆層、図鑑、庭、書架、道筋、浮島、発見に適用し、値は systems.interface.viewHead（内側 8px、高さ 44px、下 8px、12px/1.5）。雨景はもとから名前を描かない。夜の画面と試読、観測には、この規則をまだ適用していない。

## VDS-UIX-101 — Quiet Instruments / 静かな知覚の道具

必須：操作UIは思想の表現であるLPとは独立した造形体系とする。Environment（背景・余白）、Content（文章・図・関係）、Instrument（ボタン・検索・移動）の三層を区別する。触れる部分は柔らかく、観察する部分は静かにする。強い色面や2pxの旧共通角丸を一律適用しない。紙・セージ等の役割に合う色面と十分なコントラストを用いる。

## VDS-UIX-102 — Interface Profiles / 認識行為別のUI

必須：思索型（Contemplative）は試読・雨景、探索型（Exploratory）は路線・地図・道筋・浮島、観測型（Observational）は計測・比較・ダッシュボード。書架・発見は探索と思索を局所的に組み合わせる。操作は全類型でゴシック、思索する本文は明朝、観測値は等幅数字。[文字](../foundations/typography.md)・[余白](../foundations/layout.md)に従う。

## VDS-UIX-103 — Quiet Controls / 操作の形と状態

必須：タブは丸い選択面と文字状態、アイコンボタンは円形、パネルは必要な場合のみ角丸面。選択・フォーカス・無効・読込・失敗を識別可能にする。アイコンのみの操作にはアクセシブルな名前を付ける。操作領域は44pxを基準とし、軽減設定に従う。

## 時間的共在を持つ思索型UI

Environment層は分単位の自律した時間を持てる。Instrument層の即時応答、Content層の利用者自身の速度とは独立させる。雨景等には[Ambient Temporality](../foundations/motion.md)（VDS-MOT-101〜108）を適用する。停止と軽減モーションは現在状態を保持する。

## 認識の伝播を持つ思索・探索型UI

波紋等のUIでは[Epistemic Propagation](../foundations/information.md)（VDS-EPI-101〜108）を適用する。環境・物理演出と接続根拠を分け、現象終了後も記事と経路を残す。停止・軽減・スキップでも候補を失わない。波紋の環境時間にはVDS-MOT-101〜108を適用する。

## 池の視線と儚い顕在性

思索型の波紋には[Pond Gaze / Ephemeral Presence](../foundations/information.md)（VDS-EPI-109〜116）を適用する。水面・線画・明朝の言葉を中心に、直接操作と自律着水を共存させる。常設の説明パネルを置かず、選択で定着・根拠・元記事へ、余韻のアイコンで再発見へ進める。

## 世界の連続性を持つUI

世界観モチーフを扱う思索・探索型UIには[World Continuity](../foundations/world-continuity.md)（VDS-WLD-001〜008）を適用する。Environment・Content・Instrumentの役割を保ち、空間・時間・身体・主体性の違いを記録する。独立した入口、元記事への復帰、利用者が選択した状態、必要時の根拠、操作と非道具的な環境の区別を保つ。既存Pond Gazeの視点・数値を変更せず、通常の機能UIに風景や体験順序を追加しない。

## 外乱を持つ思索型UI

VDS-WLD-006の具体化として、Pond Gazeでは[External Disturbance](../foundations/motion.md)（VDS-MOT-109〜115）を任意に導入できる。視界の外・水面下・水面・観察者側の空間から訪れる出来事を、利用者の意図や知識提供と分離する。操作面・可読性・余韻を維持し、現象の希少性と静寂を守る。

## 思考の切片を持つ思索型UI

切片型の波紋には[Epistemic Fragment](../foundations/information.md)（VDS-EPI-117〜123）を適用する。本文の一文を先に見せ、出典を選択時に開く。原文性、切片単位の余韻、文章量に応じた顕在時間、少数表示、軽減時の可読性を維持する。

## Modes of Encounter / 邂逅の形式

散策は探索と局所的な思索、波際と投瓶は思索型。[個別UI規則](world-motifs.md)（VDS-WLD-101〜112）を適用する。既存の地図・道筋・波紋・外乱を置換しない。原文の切片を使う場合はEpistemic Fragmentを併用する。

## 周縁を持つ思索型UI

Pond Gazeに周縁を採用する場合は[Peripheral World](../foundations/world-continuity.md)（VDS-WLD-009〜014）を適用する。枝・草・石・淡い反射は非対称の周縁に留め、中央の余白を認識対象に残す。既存の風に応答させ、操作・記事・時間の不変量を維持する。

## Situated Wandering / 先在する世界の散策

散策の空間型は[Modes of Encounter](world-motifs.md)（VDS-WLD-113〜120）を適用。分岐、視線、空白、場所の記憶、局所文脈を設計する。波際・投瓶・波紋・地図へ強制しない。

## 周縁の材質表現

Pond Gazeの周縁には[Material Expression](../foundations/world-continuity.md)（VDS-WLD-015〜020）を適用できる。先細りの枝・草、選択的な輪郭、淡い面、自然な疎密、材質別の風への応答、溶ける反射を用いる。周縁の幅・数・配置・中央の余白と非道具性を維持する。

## Effortless Wandering / 選択を要求しない散策

[個別規則](world-motifs.md)（VDS-WLD-121〜126）は、散策の既定継続、疎な小径、合流、環境内の誘い、最小限の操作を規定する。分岐停止・複数選択ボタンを置換し、他のモチーフには強制しない。

## 認識の共鳴を持つ波紋

[Epistemic Resonance](../foundations/information.md)（VDS-EPI-124〜131）を適用する場合、原文の種子・播種、偶然の共在、選択理由、来歴、余韻を区別する。記事リンクのみを必須としない。既存の切片型と世界観を維持する。

## Landscape Continuity / 風景の連続性

[散策規則](world-motifs.md)（VDS-WLD-127〜134）は、構造の不可視性・自然な遮蔽・空気遠近法・景観のリズム・材質・静かな存在を規定する。Effortless Wanderingの操作を増やさず、散策専用の視点と描画を構成する。

## Liminal Presence / 波際

[波際の規則](world-motifs.md) VDS-WLD-135〜168。白波・湿潤・記事の時間を分離し、自然な泡の粒度を維持しながら密集反復を抑制する。
