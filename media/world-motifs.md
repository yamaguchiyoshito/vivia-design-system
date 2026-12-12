# Modes of Encounter — 邂逅の形式

**規格版：0.15.0。適用：散策・波際・投瓶を使用するUI。** [World Continuity](../foundations/world-continuity.md)、[Quiet Instruments](ui.md)、[Ambient Temporality](../foundations/motion.md)の個別プロファイル。既存の地図・雨景・波紋・外乱を改変する条件ではない。記事ではなく、出会うまでの過程をデザインする。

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

必須：複数の進路を選べる場所を設ける。分岐で止まることを要求しない。利用者が望む場合だけ小径を選択できる。連続歩行型はVDS-WLD-121〜126を優先する。進路の意味や目的地を説明しすぎない。引き返す操作、キーボード・タッチの等価手段を残す。ゴール、達成率、収集報酬は置かない。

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

空間型の初期値は `motion.wanderingWorld`。既存の `motion.wandering` の書体・表示上限・補間等は維持し、空間生成に関する旧逐次方式を置換する。0.11.0の初期世界は9×9地点、地点間基準5単位。0.15.0の連続歩行型ではこれを主経路と疎な小径へ置換する。6話題領域、主経路幅0.65〜1.05単位、知覚15単位・題名開示7.5単位は維持する。抽選方式と生成形状は実体験で調整する。

## Effortless Wandering — 選択を要求しない散策

分岐は選択の可能性であって、選択の要求ではない。世界の自由度を残しながら、操作の自由度を絞る。既存のSituated Wanderingを廃止せず、網状の道路と分岐停止をこの連続歩行型で置換する。

<section class="reference-example" aria-labelledby="effortless-walk"><h2 id="effortless-walk">自然に続く道と、ときどき現れる小径</h2><svg viewBox="0 0 360 205" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="曲がりながら続く道から細い小径が分かれ、先で再び合流する" style="width:100%;height:auto"><rect width="360" height="205" rx="9" fill="#E9EEE3"/><g stroke="#B9C8AE" fill="none" stroke-linecap="round"><path d="M30 200C45 151 131 159 128 111S177 46 229 53S301 29 340 7" stroke-width="18"/><path d="M128 111C190 148 268 128 258 91S244 59 229 53" stroke-width="9"/></g><g stroke="#668C7C" fill="none" stroke-width="1.1"><path d="M30 200C45 151 131 159 128 111S177 46 229 53S301 29 340 7" stroke-dasharray="4 5"/><path d="M128 111C190 148 268 128 258 91S244 59 229 53" opacity=".6"/></g><g fill="#B9C8AE" opacity=".8"><circle cx="48" cy="83" r="21"/><circle cx="63" cy="58" r="12"/><ellipse cx="292" cy="170" rx="39" ry="19" fill="#CAD9CD"/></g><circle cx="87" cy="157" r="4.5" fill="#46614C"/></svg><p class="example-reading">進路を指定しなければそのまま歩ける。小径は任意で、先で同じ道に合流する。記事の有無は保証しない。図は構造の見本であり画面上に地図を追加する指示ではない。</p></section>

## VDS-WLD-121 — Default Continuation / 自然な継続

必須：前進入力を続けるだけで自然に道を進める。内部の地点や分岐で入力を捨てたり、停止・選択・確認を要求したりしない。余った移動量は次区間へ繰り越す。自動歩行は行わない。主経路を環状にしてもよいが、周回や達成の指標を設けない。

## VDS-WLD-122 — Optional Detour / 選択を要求しない寄り道

必須：主経路と小径を内部で区別し、小径は途中で主経路へ合流する。入口では任意の寄り道だけを提供し、何もしなければ主経路を進む。小径選択は次の入口で進路を変える意思であり、位置の瞬間移動や自動歩行を起こさない。記事や報酬の存在を約束しない。

## VDS-WLD-123 — Sparse Junction / 疎な分岐

必須：進行方向の既定経路に加え、小径は最大1本。逆行用の来た道を選択肢として並べない。初期の0.13.0設計では前進操作15〜25回程度に1回を目標とした。Landscape Continuityでは見通しと余白を優先して間隔をさらに広げる。操作可能な寄り道の誘いは同時に最大1件。遠くの合流や道の気配は操作対象にしない。

## VDS-WLD-124 — Gesture Consistency / 操作の一貫性

必須：主経路・小径・合流で同じ前後移動と横方向の視線操作を使う。縦入力は歩行、横入力は視線。後退は実際に通った経路を逆にたどり、選択状態で混乱させない。軽減モーション、タッチ、キーボード、前後の直接操作を維持する。

## VDS-WLD-125 — Environmental Affordance / 風景の中の誘い

必須：小径を風景として先に知覚できるようにし、入口の近くだけ44px以上の静かな操作を示す。常設の分岐選択列、通知、強調アニメーション、推奨経路ラベルを設けない。視界外では補助操作・キー等から同じ寄り道を選べる。選択の解除や後退を可能にする。

## VDS-WLD-126 — Minimal Instruments / 最小限の道具

必須：前後移動と全画面など必要な直接操作を残し、視線ボタンやリセットは必要時に開く補助操作に移す。道の選択を画面下部に並べない。元記事と近くの言葉へのアクセス、フォーカス、操作領域、停止・軽減を保持する。

初期値は `motion.wanderingFlow`。既存 `motion.wanderingWorld` の値は履歴・互換用に保持し、連続歩行型ではトポロジーと分岐停止だけを上書きする。0.13.0では48地点の主経路、6地点間隔の入口、3地点先への合流を初期設計とした。0.15.0のLandscape Continuityは地形・植生・遠近による自然な不可視性と長い小径に置換する。操作可能な入口は引き続き最大1件とする。

## Landscape Continuity — 風景の連続性

世界の構造を設計することと、世界の構造を知覚させることを分ける。道の先にある仕組みではなく、道の先にある風景を見たいと思える散策を設計する。風景が先にあり、その中に道と言葉が存在する。Effortless Wandering（VDS-WLD-121〜126）の連続操作・任意の寄り道・同一世界の保持を維持する。

<section class="reference-example" aria-labelledby="landscape-continuity-example">
<h2 id="landscape-continuity-example">入口は見えるが、その先は見えない</h2>
<div class="example-grid"><div class="specimen" style="background:#E9EEE3;color:#263D30"><svg viewBox="0 0 330 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="分岐と合流が同時に見える構造図。反例。" style="width:100%;height:auto"><rect width="330" height="210" fill="#E0E6D4"/><path d="M115 210Q178 130 157 85T175 4" stroke="#F1EEE5" stroke-width="25" fill="none"/><path d="M166 129Q290 117 265 73T162 53" stroke="#F1EEE5" stroke-width="13" fill="none"/><g font-size="12" fill="#46614C"><circle cx="166" cy="129" r="3"/><circle cx="162" cy="53" r="3"/><text x="190" y="143">分岐</text><text x="179" y="45">合流</text></g></svg><h3>反例：構造が露出する</h3><p>道を歩く前から経路全体が理解できてしまう。</p></div>
<div class="specimen" style="background:#E9EEE3;color:#263D30"><svg viewBox="0 0 330 210" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="小径が木立の向こうへ消え、遠い山と空が広がる風景。正例。" style="width:100%;height:auto"><defs><linearGradient id="lc-air" x2="0" y2="1"><stop stop-color="#F1F2E9"/><stop offset="1" stop-color="#DDE5D8"/></linearGradient></defs><rect width="330" height="210" fill="url(#lc-air)"/><path d="M0 83Q55 22 117 66T220 51T330 62V130H0Z" fill="#C7D4C4" opacity=".6"/><path d="M0 110Q60 64 150 100T330 76V210H0Z" fill="#D4DEC9"/><path d="M104 210Q184 147 157 114T169 75" stroke="#F1EEE5" stroke-width="26" fill="none"/><path d="M170 142Q256 139 268 93T246 61" stroke="#F1EEE5" stroke-width="11" fill="none"/><g fill="#A5B39B"><path d="M196 116Q182 83 211 65Q190 43 225 28Q254 18 272 49Q305 49 296 85Q318 103 286 120Z"/><path d="M272 134Q251 109 273 81Q260 56 298 40Q333 38 337 67V134Z" fill="#84977B"/></g><g fill="#637B63" opacity=".8"><path d="M233 141Q235 105 222 58L226 60Q239 106 237 141Z"/><path d="M299 155Q298 115 308 71L310 72Q303 116 303 155Z"/></g><g stroke="#718B73" fill="none" stroke-width=".65"><path d="M28 201Q22 178 10 168M28 201Q39 176 49 170M34 202Q34 184 31 164"/><path d="M309 210Q295 185 286 177M309 210Q318 190 329 186"/></g></svg><h3>正例：風景が先を隠す</h3><p>小径の存在だけが知覚され、その先は歩くことで初めて分かる。</p></div></div>
<p class="example-reading">静止の概念見本。実装では地形・植生・遠近の共通幾何によって遮蔽する。図の上から見た構造や経路色分けを製品UIへ導入しない。</p></section>

## VDS-WLD-127 — Concealed Topology / 構造を露出させない

必須：分岐入口付近からその合流地点と、小径の全貌を同時に知覚できないようにする。合流側から振り返る場合も同様。主経路・小径の接続や周回は内部構造であり、図解・ラベル・色分けによって常時露出させない。小径は3〜4か所、主経路6〜8地点分を経由する長さを初期目安とする。連続歩行と逆行を維持する。

## VDS-WLD-128 — Delayed Vista / 遅れて開ける視界

必須：曲がり角、木立、地形を抜けて初めて新しい風景が見える空間を設計する。入口には選べる小径の短い区間だけが見えればよい。進路選択後も同じ操作で進む。出会いのための待機、カット切替、強制カメラ移動は設けない。

## VDS-WLD-129 — Natural Occlusion / 自然な遮蔽

必須：地形と植生の位置・高さ・奥行きから可視性を求め、同じ世界幾何を描画と記事・寄り道操作の判定に使用する。分岐・合流だけを対象にした非表示条件や突然の描画打切りで代替しない。遠距離の減衰は全ての環境物体に共通する空気遠近法とする。遮られた記事を前面に浮かせず、操作中・フォーカス中の情報へのアクセスは要求時の一覧等で保持する。入口周辺の遮蔽が満たせない生成結果は再生成または検証済み固定世界に戻す。

## VDS-WLD-130 — Atmospheric Perspective / 空気遠近法

必須：遠景は淡い色面と弱い輪郭、中景は道と場所、近景は身体を感じる部分的な物体で構成する。遠さに応じてコントラスト・彩度・細部を連続的に弱める。目の高さ、パース、近景の大きな視差と遠景の小さな視差を保持し、俯瞰の道路図にしない。操作可能な記事のコントラストを落としてはならない。

## VDS-WLD-131 — Scenic Rhythm / 風景のリズム

必須：閉じた木立、曲がり角、開いた草地、水辺などの性質を移動距離に沿って連続的に変える。地形・植生・明暗を固定位置へ対応させ、画面切替や毎フレームの乱数で変化させない。風景の緩急は目的地や物語の順序を強制しない。

## VDS-WLD-132 — Landscape Composition / 風景の構図

必須：風景そのものを主役にし、非対称な配置、余白、手前の部分的な存在、奥への視線を設計する。道は地面の一部とし、均一な明るい帯・強い両側輪郭・複数経路の線図にならないようにする。情報・操作を追加して空白を埋めない。

## VDS-WLD-133 — Material Coherence / 材質の整合

必須：Material Expression（VDS-WLD-015〜020）の先細り・選択的輪郭・低彩度の少数色面・疎密・材質別応答を散策の距離と視点へ適用する。枝と葉、草、石、土、水を異なる物体として認識できること。池専用の形・周縁寸法・風のスケジュールは移植しない。動く葉・草・枝は同一の風状態への異なる応答とし、石・地形は不変とする。

## VDS-WLD-134 — Quiet Presence / 静かな存在

必須：記事を描画しない状態でも風景が鑑賞対象として成立すること。背景を記事の獲得・報酬・案内へ従属させない。立ち止まった時間にも静かな環境が存在し、自動歩行は行わない。軽減モーションでは静止した風景と直接操作を維持する。実表示の知覚評価と自動検証を区別する。

### 適用値と実装参照

正本は[トークン](../tokens/design-tokens.json)の motion.wanderingLandscape。64地点の主経路・4か所の小径・7地点先への合流、視点高1.42、地平43%、遠近36単位、記事開示7.5単位は初期値であり、遮蔽制約と知覚品質を満たすため調整可能。旧wanderingWorld / wanderingFlowは互換用に保持する。詳細な実装手順と計測方法は[散策の実装計画](../docs/wandering-landscape-implementation.md)を参照する。Readerの実装・知覚評価は別の成果物であり、この規則追加だけでは完了しない。
