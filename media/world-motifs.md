# Modes of Encounter — 邂逅の形式

**規格版：0.11.0。適用：散策・波際・投瓶を使用するUI。** [World Continuity](../foundations/world-continuity.md)、[Quiet Instruments](ui.md)、[Ambient Temporality](../foundations/motion.md)の個別プロファイル。既存の地図・雨景・波紋・外乱を改変する条件ではない。記事ではなく、出会うまでの過程をデザインする。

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

必須：散策はホイール・ドラッグ・矢印・前後操作によってのみ進む。入力後の補間は最大250ms、自動歩行なし。身体の高さに近い2.5Dの視点を使う。分岐選択と左右の視線変更を許容するが、複雑な自由カメラ・キャラクター・ゲーム指標を置かない。空間型はVDS-WLD-113〜120に従う。記事を読む間は移動停止。

## VDS-WLD-105 — Spatial Persistence / 空間の持続

必須：シードと生成済み世界、道、記事配置、ランドマークをページセッション中に保持する。後退・タブ復帰・リサイズで再抽選しない。明示的な散策し直しのみ新規経路を生成する。遠景は内容を示さない非操作の気配、近中景は読める明朝16〜22px。

## VDS-WLD-106 — Situated Discovery / 場における発見

必須：局所的な話題の文脈と全体からの偶然の抽出を共存させる。記事の並びは移動後に決めるのではなく世界に事前配置する。実リンク・共通話題・偶然を混同せず、配置距離を関係の強さに使わない。旧0.9.0の逐次抽選50/20/30は空間型では置き換える。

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
| 散策 | 消失点は上から30%、表示上限PC6/狭幅4、分岐と視線、固定世界と記事配置。空間型の詳細は下記 |
| 波際 | 水面55〜70%、潮位180〜360秒、環境420〜600秒、余韻42件、常設パネルなし |
| 投瓶 | 遠景16〜28px、漂着80〜112px、環境420〜600秒、内容は開封後、待たない受取 |
| 正本 | [トークン](../tokens/design-tokens.json)の motion.wandering / shoreline / bottleArrival。既存値は不変 |
| 確認 | 390/768/1440px、5/30/180/600秒、タッチ・キーボード・停止・画面外・軽減、原文参照・状態復帰 |

抽選確率は方式の初期値であり実測出現割合ではない。実データの関係と雰囲気を区別する。静止概念見本は製品実装や動作検証を意味しない。

原文からの切片を採用する場合は[Epistemic Fragment](../foundations/information.md)（VDS-EPI-117〜123）を追加適用する。既存0.8.0の規則・トークンを保持する。

## Situated Wandering — 先在する世界の散策

記事列を空間に投影するのではなく、世界が先にあり、利用者の移動によってその一部が知覚可能になる。何も発見しない散策も成立する。世界観は共存であって、既存の地図タブとの実座標共有を要求しない。

<section class="reference-example" aria-labelledby="wandering-world-example"><h2 id="wandering-world-example">分岐する世界と、歩くことで生まれる経路</h2><svg viewBox="0 0 360 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="木、水辺、石、空白のある分岐した道。進む方向を変えると別の言葉に出会う" style="width:100%;height:auto"><rect width="360" height="220" rx="12" fill="#E9EEE3"/><g stroke="#F1EEE5" stroke-width="18" stroke-linecap="round" fill="none"><path d="M166 220Q175 160 166 124T155 20M166 124Q102 112 34 46M166 124Q230 112 318 58M155 20Q213 40 318 58"/></g><g stroke="#849889" stroke-width=".8" fill="none"><path d="M166 220Q175 160 166 124T155 20M166 124Q102 112 34 46M166 124Q230 112 318 58"/></g><g fill="#B9C8AE" stroke="#849889" stroke-width=".7"><circle cx="65" cy="98" r="21"/><circle cx="79" cy="75" r="13"/><ellipse cx="278" cy="154" rx="40" ry="23" fill="#CAD9CD"/><path d="M204 40l14 -10 20 8 -5 12 -24 1Z" fill="#A89B7D"/></g><g fill="#263D30" font-size="13" font-family="serif"><text x="29" y="143">記憶</text><text x="235" y="91">余韻</text><text x="128" y="63">時間</text></g><path d="M166 203L168 146" stroke="#46614C" stroke-width="2" stroke-dasharray="3 5"/><circle cx="166" cy="203" r="4" fill="#46614C"/></svg><p class="example-reading">空白も体験。地形・記事・目印は移動前に定まり、図の距離は意味類似度の尺度ではない。これは実画面ではなく構造の概念図。</p></section>

## VDS-WLD-113 — Preexisting World / 先在する世界

必須：シードから地形・道の接続・場所の特徴・記事の位置を、移動経路に依存せず決定する。有限の接続された世界でもよい。歩行の順序は世界の構造から生まれ、記事列の順序から道を生成しない。後退・別経路からの再訪・画面変更で同じ場所を保持する。

## VDS-WLD-114 — Optional Detour / 任意の寄り道

必須：複数の進路を選べる場所を設ける。分岐で止まり、利用者が道を選択できる。進路の意味や目的地を説明しすぎない。引き返す操作、キーボード・タッチの等価手段を残す。ゴール、達成率、収集報酬は置かない。

## VDS-WLD-115 — Independent Gaze / 視線と歩行の独立

必須：移動せず左右に視線を向けられる。視線変更によって位置・記事配置を変えない。初期値は進行方向から左右60度以内、30度の直接操作。横ドラッグ等も提供する。自由カメラの複雑な操作を要求しない。

## VDS-WLD-116 — Unoccupied Space / 何もない区間

必須：全ての場所に記事を配置しない。何も現れない区間と、複数の対象が近くにある区間を共存させる。初期値は道区間の約38%を空白候補とする。空白はエラーや待機ではなく体験の一部であり、実測比率を保証しない。

## VDS-WLD-117 — Spatial Character / 場所の性質

必須：林・開けた草地・水辺・石のある場所など、空間の密度、明暗、見通しを変える。風景切替のカットではなく、位置に固定した地形・物体の遠近と連続性で変化を示す。情報のないランドマークも認め、背景をクリック対象にしない。

## VDS-WLD-118 — Delayed Recognition / 認識の遅延

必須：遠くでは内容の分からない気配、接近によって題名が読める状態、選択によって抜粋と出典を示す。距離は物理的な知覚の尺度であって記事の重要度・関連度ではない。近い記事の直接操作と必要時の一覧を保持し、軽減モーションでも待たせない。

## VDS-WLD-119 — Local Context / 局所的な文脈

必須：場所ごとに緩やかな話題の分布を持たせ、境界では複数話題を混ぜる。共通話題のある候補を70%、全体を30%の初期方式とし、候補不足は全体へ。分類のない記事も選ばれる。配置は知識の関係の証明ではない。現実の関係を示す場合のみ根拠を開示する。

## VDS-WLD-120 — Place Memory / 場所の記憶と再訪

必須：同じ場所の地形・目印・記事を保持し、視線・進路・注意の差によって異なる発見を許容する。読まなかった記事を再訪で失わせない。時間の変化は光・雰囲気に限定し、目印や記事を不用意に移動しない。明示リセットとページ再読込のみ世界を作り直す。

空間型の初期値は `motion.wanderingWorld`。既存の `motion.wandering` の書体・表示上限・補間等は維持し、空間生成に関する旧逐次方式を置換する。具体的な初期世界は9×9地点、地点間基準5単位、接続のある分岐・循環、6話題領域、道幅0.65〜1.05単位、知覚15単位・題名開示7.5単位。抽選方式と生成形状は実体験で調整する。
