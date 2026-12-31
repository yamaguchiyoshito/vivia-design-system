# トークンの正本と出力

`baseline-v0.4.18.json` は、受領した `vivia-v0.4.18/rules/tokens.json` の変更していない写しです。`design-tokens.json` は、その値を制作時の役割へ割り当てる v0.9.0 の正本です。基準ファイルの SHA-256 を保持し、基準の4ブランドの値が変わっていないことを `scripts/check.py` で確認します。

## 値と意味を分ける

| 層 | 例 | 用途 |
| --- | --- | --- |
| primitives.brands | vivia.base = `#192822` | 基準版のブランド値。名称から操作や根拠を推測しない |
| roles.ui | action.primary、text.primary | 操作・文字・機能境界に値を割り当てる |
| roles.document | heading、body、note | 長文の読み順と階層を表す |
| roles.identity | forest、ivory | 承認済み原本の識別。形状の再描画には使わない |
| roles.atmosphere | base、accent、rule | ブランドの背景と装飾。情報の状態を表さない |
| roles.figure | embedding.surface、embedding.text | 図を埋め込む白い面。図の内部の意味色は固定FIGの規格を参照する |

`$brand.ink` などの参照は、`resolve` で選んだブランドの具体値に解決されます。基準版の淡い境界線は `border.decorative` に限定し、機能境界とフォーカスには十分なコントラストを持つ別の役割を使います。通常文字は4.5:1以上、機能境界とフォーカスは3:1以上を検査します。

基準の `accents.discovery = #B95740` と最終CSSの `--red = #D47C63` は別々に保持します。後者は暗い面の `surface_accents.vivia` として選びます。この違いの根拠は[基準監査](../governance/baseline-audit.md)に記録しています。

## CSSを生成する

```sh
python scripts/build.py --tokens
```

出力は `dist/vds.css` です。`:root` の既定値はviviaで、`data-brand="atlas"`、`play`、`studio` によりブランドを指定できます。

| CSS変数 | 役割 |
| --- | --- |
| `--vds-color-bg` / `--vds-color-panel` | 背景 / パネル |
| `--vds-color-text` / `--vds-color-muted` | 本文 / 補助文字 |
| `--vds-color-primary` / `--vds-color-on-primary` | 操作面 / 操作面の文字 |
| `--vds-color-border` / `--vds-color-control-border` | 装飾境界 / 機能境界 |
| `--vds-color-focus` | フォーカス表示 |
| `--vds-color-accent` | 雰囲気のアクセント。エラー等の意味には流用しない |
| `--vds-space-1`〜`--vds-space-12` | 8px刻みの余白 |
| `--vds-font-body` / `--vds-font-display` / `--vds-font-mono` | 本文 / 見出し / コードの書体候補 |
| `--vds-motion-response` | UIの応答時間。静止・軽減では0ms |

CSSは変数と図の埋め込み面を提供します。文字サイズ、フォーカス形状、アニメーションの停止と終了状態は、[媒体規則](../media/website.md)と[モーション](../foundations/motion.md)に従って実装・確認してください。CSSを読んだだけで任意の制作物が自動的に適合するわけではありません。

## 値の由来

8pxの余白単位とレビュー幅390/768/1440pxは基準版から引き継ぎます。ブラウザー本文18px・注釈14px・読み幅780px・最大幅1360pxは、基準版の設計目安の範囲からこの体系で選んだ既定値です。投影本文24pt、印刷本文11pt、UI応答160ms、操作部品の角丸2pxは、VDS 0.1.0で追加した制作既定値です。ブランドごとの演出は基準の現在のタイムラインを保持し、UI応答時間と分けて扱います。

## 0.2.0 — 役割別トークン

systems.editorial と systems.interface は独立した名前空間。生成CSSでは --vds-editorial-* / --vds-interface-* に展開する。例：--vds-interface-radius-panel: 16px、--vds-interface-profiles-contemplative-measure: 600px。data-system="interface" / data-system="editorial" で旧radius-controlの互換値を局所指定できる。新規制作は役割別の値を使う。

## 0.3.0 — 環境時間

motion.ambientEnvironment は思索型UI向けのJS/Canvas用の値。resolveで取得できる。更新間隔、時間尺度、変化範囲、連続ノイズのシード・位相、反射の相関を保持する。CSSのLP背景切替やUI応答時間には流用しない。

## 0.4.0 — 認識の伝播

motion.epistemicPropagationはJS/Canvas用の規範値。最大2起点、2リンク先、共通直接接続、顕在化時間、表示上限、軽減モーションの結果保持を定義する。resolveで取得できる。水面の距離は関係の尺度ではない。

## 0.5.0 — 池の視線

motion.ephemeralPresenceは波紋の思索型プロファイル用の値。透視投影と逆投影、細線、顕在化・滞在・減衰、着水間隔、同時表示数、環境の色調を定義する。従来のmotion.epistemicPropagationは一覧型伝播として保持。

## 0.7.0 — 外乱

motion.externalDisturbanceはPond Gazeの独立した外乱の間隔・継続・空間層・最大同時数・静寂・線幅等を定義する。発生可能間隔と実際の間隔を区別する。物理層のみで、記事や接続には対応しない。

## 0.8.0 — 思考の切片

motion.epistemicFragmentは原文候補の文字数、出典種別、顕在化・文字数に応じた滞在・消失、少数表示、切片単位の履歴を定義する。Ephemeral Presenceの既存値は維持する。

## 0.9.0 — 邂逅の形式

motion.wandering / shoreline / bottleArrival はそれぞれ散策・波際・投瓶の描画と時間の初期値。[個別規則](../media/world-motifs.md)に従う。他のモーション値は不変。

## 0.11.0 — 周縁

motion.peripheralWorldは池の周縁の幅、枝・草・石・反射の表現、既存の風と静止の関係を定義する。既存の環境・外乱・切片の値は変更しない。

## 0.11.0 — 先在する世界の散策

motion.wanderingWorldは空間型の地形・分岐・視線・距離・密度の初期値。[個別規則](../media/world-motifs.md)を参照。旧wanderingの値および他プロファイルは不変。

## 0.13.0 — 材質表現

motion.materialExpressionは池の造形プロファイル。motion.peripheralWorldの配置を保持し、線の幅、同系色、少数の面、風への材質別応答、反射の境界を規定する。

## 0.13.0 — 選択を要求しない散策

motion.wanderingFlowは主経路と小径、入口間隔、誘いの距離、分岐停止なしを規定する。motion.wanderingWorldの値を保持し、連続歩行型のみ上書きする。

## 0.17.0 — 認識の共鳴

motion.epistemicResonanceは認識の種子の候補長、播種、句法分類、選択配分、来歴、同期失敗時の扱いを規定する。

## 0.15.0 — 風景の連続性

motion.wanderingLandscapeは散策のトポロジー・カメラ・遮蔽・風景・配色・検証の初期値。[規則](../media/world-motifs.md)と[実装計画](../docs/wandering-landscape-implementation.md)を参照。旧wanderingWorld / wanderingFlowを保持する。

## 0.17.0 — 波際

motion.shorelineLiminal は投影・波・密度場・知覚制約・出会い・色・レビューの初期値をまとめる。motion.shoreline は保持。数値は物理定数や医学的安全基準ではない。

## 0.22.0 — 銀河と星座

motion.galaxy は用語、光ごとの対応データ、不採用の光、色の扱いを定義する。`tuning` は Reader 実装中の調整値で、`status: provisional` の間は規範値として引用しない。[規則](../media/world-motifs.md)と[銀河と光](../docs/galaxy-light.md)を参照。

## 0.23.0 — 銀河の実装値

motion.galaxy に constellation、lineage、chronicle を追加。`tuning` は 2026-12-26 時点の vivia-reader の実装値（`status: reader-implemented`）であり、Reader 側が変われば追随して更新する。光の強さ（`tuning.lightIntensity`）だけは `status: provisional` で、規範値として引用しない。規則の文言は値に依存しない。

## 0.24.0 — 銀河の奥行き

motion.galaxy.depth は奥行きの対応データと、加えない表現（揺れ、影、被写界深度のぼかし）を定義する。`tuning` に傾きの実装値を追加し、`tuning.lightIntensity` を確定した実装値に置き換えた。

## 0.25.0 — 星空

motion.sky は景色とデータの区別、記事の星、暈、線、銀河への橋、またたきの例外と停止条件を定義する。`tuning` は vivia-reader の実装値。motion.galaxy.colour.incomingCore は `soft-band-of-light`。

## 0.26.0 — 銀河の操作

motion.galaxy.controls、timeBand、fullscreen は操作の役割と、光の帯が表すデータを定義する。`tuning` に弧、光の帯、操作部品の実装値を追加した。

## 0.27.0 — 全画面の凡例と札

motion.galaxy.fullscreen に legend、motion.galaxy に sheet を追加。札の高さの上限と凡例の項目数は `tuning` にある。

## 0.28.0 — 堆層

motion.strata を追加。問い、優先順位、縦・層・境目・色・戻ってきた題名・リンクの数え方・解釈の扱いを定義する。`tuning` は vivia-reader の PR 105 の値（status: reader-implemented）。`measured` は2026-12-26の公開データの実測。

## 0.29.0 — 堆層の二つの距離

motion.strata に `distance`（離れた断面と近づいた画面の問い）、`near`（間隔と層の時刻の示し方）を追加。`controls` は二つのアイコン、`tuning` は vivia-reader の PR 105、106、107 の値（status: reader-implemented）。

## 0.30.0 — 発見は衝突の前まで

motion.discovery を追加。組の引き方、画面が受け持つ範囲、寄って止まる動き、あいだの空白の操作、見せないもの、持ち出す文の問いを定義する。`tuning` は vivia-reader の PR 108 の値（status: reader-implemented）。

## 0.31.0 — 発見の組は、出会わないまま離れる

motion.discovery に `change`（離れ方、向き、連打、動きを減らす設定）と `place`（あいだの空白の位置）を追加。`approach.returnedPair` は「溜めを短く、近くから」へ変更。`tuning` に vivia-reader の PR 109 の値を追加。

## 0.32.0 — 画面の冒頭の行

systems.interface に `viewHead` を追加（inset 8px、row 44px、gap 8px、type 12px、leading 1.5）。生成される CSS では `--vds-interface-viewHead-*`。vivia-reader は 0.2.0 の配布 CSS を固定しているので、同じ値を自分の `--vv-head-*` に持つ。

## 0.33.0 — 庭と、景色の線

motion.garden を追加。`scenery` は自然の景色に共通の「線で線を描かない」（VDS-WLD-253）で、対象と対象外を持つ。`meaning`、`sand`、`stones`、`verdict`、`reading`、`colour`、`delivery` は庭の規則（VDS-WLD-254〜261）。`tuning` は vivia-reader の PR 112 と 113 の実装値（status: reader-implemented）で、`measured` は 2026-12-26 の実測。

## 0.34.0 — 堆層の距離の操作

motion.strata.controls を作り直した（VDS-WLD-244、262〜263）。`distance` は一本の試料の三つの部分、`current` はいまの距離の示し方、`layer` は層を押す操作、`keys` はキーボード、`note` は読み方の説明、`summaryOnNarrow` は狭い画面の冒頭の一文。`rejected` に採らなかった形を残す。`tuning.controls` は vivia-reader の PR 116 の実装値。

## 0.35.0 — 銀河の最初の画面と傾き

motion.galaxy に `opening`（開いたときの見方）を追加した（VDS-WLD-264）。`depth` に傾きの範囲、真横に近い帯の意味、星座の傾きを、`sheet` に札の置き場所と閉じ方を、`fullscreen.legendOnPage` を加えた（VDS-WLD-218、231、232 の改訂）。`tuning` は vivia-reader の PR 115 の実装値（最初の傾き 55度、上限 85度）。

## 0.36.0 — 仕上がった絵だけを見せる

motion.garden.delivery を改めた。`shown`、`halfMadePictureShown`、`swapAfterFirstPaint`、`until`、`arrival`、光と大きさが替わるときの扱い、`appliesTo` と `exempt` を持つ。`sceneFirst` は廃止。tuning に `fadeMs`（700）と `measured.firstShownMs` を追加し、`sliceMs` は 10。値は vivia-reader の PR 135。

## 0.37.0 — 銀河は撓み、日と日のあいだも時間が進む

motion.galaxy に `time`（日と日のあいだの扱い）を追加した（VDS-WLD-265）。`depth` に `sheet`、`offSheet`、`sagDatum`、`sameDay`、`rigidPlate` 、`constellationDepth`（星座はページ自身の作成日で測る）を追加した（VDS-WLD-218 改訂）。`rejected` に `integral-sign-warp-without-datum` を追加。tuning に `depthSagOfFieldHeight`（0.22）、`depthNeighbourhoodOfFieldHeight`（0.11）、`dayGlideMs`（700）、`dayGlideMostMs`（1400）、`appearShareOfDay`（0.3）、`measured` を追加。値は vivia-reader の PR 140。

## 痕

`motion.traces` は覆字（0.40.0）を定める。言葉の選び方、書く順と覆い方、はっきりさと濃淡の意味、色の系統（重ね、昼と夜で選べるもの、墨、金色を使わないこと）、再生の条件、設定（0.42.0、大きさと速さを三つから選ぶ）を持つ。tuning は vivia-reader の実装値。0.38.0 の四方式の値は無い。

## 公転と自転

`motion.galaxy.orbit` は、星座の星が回る条件（時間の操作だけ、方位の変化だけ）、弧を道として引くこと、手が入ったページの光を平たくすることを定める。数値は `tuning.orbit` にあり、Reader の実装値である。

`motion.offing` は雲居（旧「沖合」、0.41.0、0.43.0 で空へ改訂）を定める。遠さの意味、島の出どころと並び、霞と大きさの役割、遠い島の扱い（消えない、並ばない、突き抜けない）、手の操作、時間の帯と読む人が始める再生、空気（島は静かに浮き、流れるのは雲）、岩、影、島のあいだの石を持つ。海、波、飛沫の値は無い。tuning は vivia-reader の実装値。

`motion.seams` は継目（0.45.0）を定める。継ぎ目の意味（読んだ順でありリンクではない）、二つの一節が継ぎ目で出会う形、隣だけを替える操作、端末に残る並びと読む人の手で写す文を持つ。数値は `tuning` にあり、Reader の実装値である。

`systems.interface.typeface` は試読の書体（0.46.0）を定める。操作の形（アイコン一つで次へ送る、一覧も札もない）、名前の示し方、次に開く書体の決め方（読む人が印を押す、送るだけでは残らない）、替わるものと替わらないもの、同梱と読み込みの決まりを持つ。数値と書体の顔ぶれは `tuning` にあり、Reader の実装値である。

`motion.kakkoku` は各刻（0.47.0）を定める。動いた時の種類、周期と位置の求め方、闇の扱い、欠片の形（数字や粒にしない）、動き（三軸で転がし一方向に流さない）、三つの奥行きと塵、明るさの意味、手の操作、絵の滑らかさと全画面の形を持つ。数値は `tuning` にあり、Reader の実装値である。

`systems.interface.fullscreen` は全画面（0.48.0）を定める。絵の広げ方（端から端、枠・余白・角丸なし、引き伸ばさない）、言葉の置き場所（絵の上か、絵の中の物の上）、操作（44px、行の下に開く、同じアイコンで出入り）、一つの比でしか描けない絵の扱い、紙の面の画面が対象外であることを持つ。`tuning` は vivia-reader PR 201、202、203 の値で、どの画面がどの形かの一覧を含む。

`systems.interface.sceneAndFrame` は絵と絵のまわりの分け方（0.49.0）を定める。三つの部分（計算、景色、外側）、景色が外へ知らせるもの、外側が共通の部品であること、描く仕組みを替えるときに変えないものと比べ方、絵のない画面の扱いを持つ。`tuning` は vivia-reader の実装で、どの画面がどの形かを持つ。

`systems.interface.readingNote` は画面の読み方の i（0.50.0）を定める。アイコンの数と置き場所、名前を一つにすること、開き方と閉じ方、読み方が言ってよいこと、入口のページに置かないことを持つ。`tuning` は vivia-reader の実装で、名前の言葉、読み方の幅と地の色、どの画面が読み方を持ち、どの画面が凡例で兼ねるかを持つ。

`systems.interface.shelfNotice` は、記録が少ないときの棚の知らせ（0.51.0）を定める。量を画面の単位で数えること、言う状態、棚が言う相手と言わない相手、描くものがない画面の扱い、催促にしないことを持つ。`tuning` は vivia-reader の実装で、量を名のる三画面の境、淡くする絵の濃さ、切った記録で測った結果と測っていない画面の数を持つ。

`systems.interface.packLook` は、パックが名のる外側の色（0.51.0）を定める。色の名前の一覧、着る場所、絵に知らせないこと、ロゴと地の色の扱い、書体を含まないことを持つ。`tuning` は vivia-reader の実装で、物質の色の組と、色を名のらないパックを持つ。
