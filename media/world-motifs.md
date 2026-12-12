# Modes of Encounter — 邂逅の形式

**規格版：0.10.0。適用：散策・波際・投瓶を使用するUI。** [World Continuity](../foundations/world-continuity.md)、[Quiet Instruments](ui.md)、[Ambient Temporality](../foundations/motion.md)の個別プロファイル。既存の地図・雨景・波紋・外乱を改変する条件ではない。記事ではなく、出会うまでの過程をデザインする。

<section class="reference-example" aria-labelledby="encounter-views">
<h2 id="encounter-views">同じ世界、異なる出会い</h2>
<div class="example-grid">
<div class="specimen" style="background:#E9EEE3;color:#263D30"><svg viewBox="0 0 300 155" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="奥へ続く細い道と左右の言葉" style="width:100%;height:auto"><rect width="300" height="155" fill="#DCE4D4"/><path d="M147 46 C138 72 219 75 173 103S99 132 81 155H220Q229 128 198 107T157 46Z" fill="#F1EEE5" stroke="#849889" stroke-width=".7"/><g font-family="serif" fill="#263D30"><text x="30" y="106" font-size="16">記憶</text><text x="221" y="128" font-size="18">余韻</text></g></svg><h3>散策</h3><p>自ら移動して、言葉に出会う。</p></div>
<div class="specimen" style="background:#F1EEE5;color:#263D30"><svg viewBox="0 0 300 155" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="斜めに走る水辺の波と二つの言葉" style="width:100%;height:auto"><path d="M0 0H300V60Q236 41 154 93T0 108Z" fill="#CAD9CD"/><g stroke="#668C7C" stroke-width=".7" fill="none"><path d="M0 43Q90 62 154 28T300 12"/><path d="M0 71Q90 90 154 56T300 40"/><path d="M0 108Q90 127 154 93T300 60"/></g><g font-family="serif" fill="#263D30"><text x="30" y="95" font-size="16">時間</text><text x="200" y="113" font-size="17">記憶</text></g></svg><h3>波際</h3><p>世界が動き、言葉が現れて消える。</p></div>
<div class="specimen" style="background:#DCE4D4;color:#263D30"><svg viewBox="0 0 300 155" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="水面を漂う手紙入りの瓶" style="width:100%;height:auto"><g stroke="#849889" stroke-width=".7" fill="none" opacity=".5"><path d="M0 40Q75 32 150 40T300 40M0 120Q75 112 150 120T300 120"/><ellipse cx="150" cy="103" rx="52" ry="10"/></g><g transform="translate(150 79) rotate(55)"><path d="M-7 -34H7V-20Q18 -14 18 0V30Q18 36 12 36H-12Q-18 36 -18 30V0Q-18 -14 -7 -20Z" fill="#E9EEE3" fill-opacity=".7" stroke="#668C7C"/><rect x="-6" y="-41" width="12" height="9" fill="#A89B7D"/><rect x="-9" y="0" width="18" height="26" fill="#F1EEE5"/></g></svg><h3>投瓶</h3><p>内容を知らないまま、一つの物体を受け取る。</p></div>
</div><p class="example-reading">静止概念見本。位置・距離・大きさ・線は記事の重要度や類似度を示さない。画面の順序も強制しない。</p></section>

## VDS-WLD-101 — Encounter Agency / 認識の主体性

必須：散策は能動的な移動、波際は環境の運動への受容、投瓶は内容を知らない対象の到来を核とする。同じランダム記事表示のスキン違いにしない。Environment・Content・Instrumentを分け、操作可能な文字は可読性4.5:1以上、操作領域44px以上を確保する。

## VDS-WLD-102 — Encounter Independence / 体験の独立

必須：各タブは独立した入口とし、順序や専用の物語遷移を要求しない。既存タブを廃止せず、共通の操作体系・元記事ID・出典を維持する。

## VDS-WLD-103 — Recoverable Encounter / 回復可能な出会い

必須：非表示、画面外、ページ非表示、閲覧、一時停止で環境時計と描画を止め、復帰時に時間を飛ばさない。軽減モーションでは静止状態・直接操作・余韻を提供する。フォーカス中の対象は消さない。記事のタイトル・抜粋を捏造しない。保存はページ内に限定し、外部通信・追跡・送信を加えない。

## VDS-WLD-104 — Voluntary Locomotion / 自発的移動

必須：散策はホイール・ドラッグ・矢印・前後操作によってのみ進む。入力後の補間は最大250ms、自動歩行なし。固定された身体的視点から2.5Dの道を描き、自由カメラ・キャラクター・ゲーム指標を置かない。記事を読む間は移動停止。

## VDS-WLD-105 — Spatial Persistence / 空間の持続

必須：シードと生成済み経路、記事配置をページセッション中に保持する。後退・タブ復帰・リサイズで再抽選しない。明示的な散策し直しのみ新規経路を生成する。遠景の小さな文字は非操作、近中景は読める明朝16〜22px。

## VDS-WLD-106 — Situated Discovery / 場における発見

必須：直接リンク50%、共通話題20%、全体抽出30%を初期抽選方式とし、候補のない方式は全体抽出へ振り替える。直近の重複を避け、実リンク・共通話題・偶然を混同しない。配置距離を関係の強さに使わない。

## VDS-WLD-107 — Oscillating Boundary / 揺れる境界

必須：波際は斜めの境界を固定視点で見る。波の寄せ引きは16〜24秒、画面高3〜6%の振幅、細線4〜7本。連続的に変化し、周期境界で飛ばない。クリックで着水や伝播を起こさない。水面と地面を低彩度で区別する。

## VDS-WLD-108 — Independent Residue / 独立した余韻

必須：波の寿命と言葉の寿命を独立させる。出現2.5秒、滞在10秒、消失6.5秒。初期の出現確率65%、1〜2件。表示上限PC4/狭幅3。ホバー・フォーカス・選択で消失を止め、消えた記事は最大42件の要求時の余韻から読める。選択で新しい波を発生させない。

## VDS-WLD-109 — Passive Contemplation / 受動的観照

必須：波際には起点記事を置かず、全体から重複を避けて抽出する。何も起こらない時間を許容し、取得や閲覧を強制しない。停止・軽減モーションでは待たずに静止した言葉と余韻を利用できる。

## VDS-WLD-110 — Concealed Content / 封入された内容

必須：投瓶の出現時に記事IDを確定し、開封時に再抽選しない。開封前はタイトル、日付、分類、重要度、アクセシブル名からも内容を明示しない。開封後にタイトル・利用可能な抜粋・原文を表示し、抜粋なしは明示する。

## VDS-WLD-111 — Singular Arrival / 一つの到来

必須：一度に瓶は最大1個。初回4〜8秒、以降15〜40秒の漂流、漂着時80〜112px、基本角度から±8度の揺れを初期値とする。漂着後は操作まで留まる。全体40%、古い方の50%から30%、ページ内未閲覧20%、直前の実リンク10%を抽選方式とし、候補不足は全体へ。瓶の外観に重要度を割り当てない。Pond Gazeの非操作漂流物（VDS-MOT-112）とは別物。

## VDS-WLD-112 — Non-obligatory Reception / 強制しない受容

必須：漂流中も直接受け取れ、開封・見送り・閉じるが可能。開封演出600〜900msでも文章を待たせず、手放す2〜4秒は停止・軽減時に即時化できる。開封数、希少性、バッジ、収集報酬を設けない。手放すは表示を閉じるだけで、送信・元記事編集・永続保存を行わない。

## 実装条件

| 対象 | 内容 |
| --- | --- |
| 共通 | Canvas 2DとDOM操作、環境線0.5〜1px、明朝本文17px（狭幅16px）、行間1.95、幅600px、静かなゴシック操作 |
| 散策 | 消失点は上から30%、表示上限PC6/狭幅4、移動方向は前後、位置と抽選を独立 |
| 波際 | 水面55〜70%、潮位180〜360秒、環境420〜600秒、余韻42件、常設パネルなし |
| 投瓶 | 遠景16〜28px、漂着80〜112px、環境420〜600秒、内容は開封後、待たない受取 |
| 正本 | [トークン](../tokens/design-tokens.json)の motion.wandering / shoreline / bottleArrival。既存値は不変 |
| 確認 | 390/768/1440px、5/30/180/600秒、タッチ・キーボード・停止・画面外・軽減、原文参照・状態復帰 |

抽選確率は方式の初期値であり実測出現割合ではない。実データの関係と雰囲気を区別する。静止概念見本は製品実装や動作検証を意味しない。

原文からの切片を採用する場合は[Epistemic Fragment](../foundations/information.md)（VDS-EPI-117〜123）を追加適用する。既存0.8.0の規則・トークンを保持する。
