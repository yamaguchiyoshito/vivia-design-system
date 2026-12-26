# モーションの現行規則

**規格版：0.16.0。基準版：vivia-v0.4.18。** この文書は現在有効な条件を示す。旧仕様と採用理由は[決定履歴](../governance/decisions.md)へ分離する。


<section class="reference-example" aria-labelledby="fnd-motion-heading">
<p class="sample-label">図で理解する</p>
<h2 id="fnd-motion-heading">ブランド演出には、終わりと完成形を用意する</h2>
<p>B01-R1の現行時間を、再生に頼らず読める図にしました。これは時間配分の静止図で、アニメーションの実行見本ではありません。</p>
<div class="example-grid"><div class="specimen good"><p class="sample-label">正例 · 時間と区間を明示</p><svg class="example-diagram" xmlns="http://www.w3.org/2000/svg" width="320" viewBox="0 0 320 340" role="img" aria-labelledby="fnd-motion-timeline-title fnd-motion-timeline-desc" style="font-family:system-ui,sans-serif;font-size:16px;color:#192822"><title id="fnd-motion-timeline-title">B01-R1の出現時間。0から2450ミリ秒まで</title><desc id="fnd-motion-timeline-desc">縦軸は時間に比例。0から300ms導入、300から720ms五点出現、720から1050ms静止、1050から2450ms第六点出現。完了後は完成形を保持する。</desc><text x="4" y="22" font-size="18" text-anchor="start" fill="#192822" font-weight="400">ms</text><text x="90" y="22" font-size="18" text-anchor="start" fill="#192822" font-weight="400">時間に比例する区間図</text><path d="M66 43V288" stroke="#46614C" stroke-width="2" fill="none"/><path d="M59 43.0H73" stroke="#46614C"/><text x="49" y="49.0" font-size="18" text-anchor="end" fill="#192822" font-weight="400">0</text><path d="M59 73.0H73" stroke="#46614C"/><text x="49" y="79.0" font-size="18" text-anchor="end" fill="#192822" font-weight="400">300</text><path d="M59 115.0H73" stroke="#46614C"/><text x="49" y="121.0" font-size="18" text-anchor="end" fill="#192822" font-weight="400">720</text><path d="M59 148.0H73" stroke="#46614C"/><text x="49" y="154.0" font-size="18" text-anchor="end" fill="#192822" font-weight="400">1050</text><path d="M59 288.0H73" stroke="#46614C"/><text x="49" y="294.0" font-size="18" text-anchor="end" fill="#192822" font-weight="400">2450</text><rect x="90" y="43" width="214" height="30" fill="#E9EEE3"/><rect x="90" y="73" width="214" height="42" fill="#DCE4D4"/><rect x="90" y="115" width="214" height="33" fill="#E9EEE3"/><rect x="90" y="148" width="214" height="140" fill="#B9C8AE"/><text x="103" y="64" font-size="18" text-anchor="start" fill="#192822" font-weight="400">導入 · 300ms</text><text x="103" y="100" font-size="18" text-anchor="start" fill="#192822" font-weight="400">五点の出現 · 420ms</text><text x="103" y="137" font-size="18" text-anchor="start" fill="#192822" font-weight="400">静止 · 330ms</text><text x="103" y="215" font-size="20" text-anchor="start" fill="#192822" font-weight="400">第六点の出現</text><text x="103" y="243" font-size="20" text-anchor="start" fill="#192822" font-weight="400">1400ms</text><text x="90" y="319" font-size="18" text-anchor="start" fill="#192822" font-weight="400">完了後：完成形を保持</text></svg><p class="sample-note">単位はms。図の区間長も時間に比例します。透明度の変化で出現し、原本の座標と半径は動かしません。</p></div><div class="specimen good"><p class="sample-label">正例 · 停止・軽減時は完成形</p><p><img src="../assets/brand/concept-symbol-light.svg" alt="B01-R1の完成形。五つの点と大きな第六点がすべて見える" width="160" height="160"></p><h3 class="sample-title">完成した形を、残す。</h3><p class="sample-body">停止・軽減時は、この採用済み原本を即時表示する。</p><p class="sample-chip">単発 · ループなし · 完成形保持</p><p class="sample-note">誤読例：演出が終わるまで操作を待たせる／停止したらシンボルが消える／2.45秒ごとに再生し続ける。</p></div></div>
<p class="example-reading"><strong>読み方：</strong>2450msは思想シンボルの固有演出です。検索や選択の応答時間として使いません。A01や図のノードもこの時間配分の対象外です（VDS-MOT-001〜003）。</p>
</section>

## VDS-MOT-001 — 動きの役割を指定する

必須：動きを操作応答、理解を助ける変化、背景の雰囲気、ブランドの出現に分ける。ブランド演出の待ち時間を入力・選択・ナビゲーションへ流用しない。意味のある完了状態を用意し、装飾が完了するまで操作を待たせない。

## VDS-MOT-002 — 停止・軽減・静止でも意味を保つ

必須：`reduced`と`static`では不要な移動・拡縮・ループを止める。OSの`prefers-reduced-motion`も反映する。停止によって情報、ナビゲーション、選択状態を消さない。動きを再開しただけで、済んだブランド演出を同じ画面で繰り返さない。

背景を動かす場合は停止・再開操作と画面外停止を備える。ホバーのみに必須内容を置かず、キーボード・タッチでも目的の行動を完了できるようにする。

## VDS-MOT-003 — B01-R1の形を保持する

必須：思想シンボルの出現はHome・Conceptに限って単発で適用する。透明度のみ変更し、原本の座標・半径・比率・色・サイズを変更しない。

| 区間 | 基準版の現行仕様 |
| --- | --- |
| 0〜300ms | 導入 |
| 300〜720ms | 五点の出現。各260ms、開始間隔40ms |
| 720〜1050ms | 330msの静止 |
| 1050〜2450ms | 第六点が1400msで単調に出現 |
| 完了後 | 完成形を保持し、ループしない |

停止・軽減時は完成形を即時表示する。A01、一般のUIアイコン、図のノードにこの演出を適用しない。映像への展開は別の制作条件で設計し、このWeb仕様の動作保証には含めない。

## VDS-MOT-004 — カードと背景の時間を分ける

| 対象 | 基準版の現行値・状態 |
| --- | --- |
| play./studio.カード | Fast 420ms → 静止330ms → Slow 1400ms。復帰700ms |
| studio.中央部品 | Slowで上昇42 SVG単位、回転45度、拡大1.12倍 |
| atlas.接続線 | 12本。80msから48ms間隔、各240ms、最終線848ms |
| atlas.成長 | 1150〜2550ms。通常節点1.85倍、中心2.1倍、波紋 |
| atlas.発見 | 面1150〜1700ms、新中心と関係線1700〜1880ms。ホバー中保持、離脱500ms |
| Home初期表示 | 700ms |
| 背景写真 | 3枚、7秒間隔、クロスフェード1500ms |
| スクロール背景補間 | Home 550ms、Concept/About 1300ms |

必須：atlas.の発見は新しい構造が残る表現とし、廃止済みの閃光・放射状スパーク・明滅を再導入しない。カード枠、文字、周辺レイアウトを移動させない。静止見本では各意味を表す完成形を使い、線が中途半端な状態を標準画像にしない。

これらは基準版の演出を再現するための値であり、すべての制作物の標準速度ではない。v0.1.0は値と制作規則を配布し、元サイト全体のモーションエンジンを置換しない。

**基準版の根拠**：`rules/05-motion.md`のv0.4.12、13、15、16、18、`rules/tokens.json`の`motion`。

## Ambient Temporality — 環境の時間性

思索型UIの環境は、利用者が操作しなくても同じ世界で時間が経過することを感じさせる。LPの背景写真切替や操作応答とは独立したモーションである。変化の過程を見ることより、記憶との差に気づくことを目的とする（Temporal Coexistence／時間的共在）。

<section class="reference-example" aria-labelledby="ambient-example">
<h2 id="ambient-example">同じ場所、異なる時間</h2>
<svg viewBox="0 0 320 95" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="同じ山と湖に光と霧の異なる三つの時点。地形は固定。" style="width:100%;height:auto">
<g transform="translate(0,0)"><rect width="100" height="70" rx="5" fill="#F5F5E9"/><path d="M0 52L28 32 48 43 70 29 100 47V70H0Z" fill="#9AB7AA"/><rect y="55" width="100" height="15" fill="#C8DBD7"/><text x="50" y="88" text-anchor="middle" font-size="11" fill="currentColor">0分</text></g>
<g transform="translate(110,0)"><rect width="100" height="70" rx="5" fill="#ECF0E9"/><path d="M0 52L28 32 48 43 70 29 100 47V70H0Z" fill="#A9C1B7"/><rect y="55" width="100" height="15" fill="#D1E1DC"/><text x="50" y="88" text-anchor="middle" font-size="11" fill="currentColor">3分</text></g>
<g transform="translate(220,0)"><rect width="100" height="70" rx="5" fill="#E4F0EC"/><path d="M0 52L28 32 48 43 70 29 100 47V70H0Z" fill="#91AFA5"/><rect y="55" width="100" height="15" fill="#C4D8D3"/><text x="50" y="88" text-anchor="middle" font-size="11" fill="currentColor">10分</text></g>
</svg>
<p>概念見本。色の差は実測値ではない。背景は地形の意味を変えない。</p>
</section>

## VDS-MOT-101 — Ambient Temporality / 環境の時間性

必須：背景は時間の経過を表現する。変化自体を鑑賞させる演出ではなく、視線を戻した時に記憶との差を感じられる環境を目指す。背景を情報量・重要度・閲覧数の尺度と誤認させない。

## VDS-MOT-102 — Temporal Hierarchy / 時間の階層

必須：操作応答（即時）、認識対象（利用者の速度または秒単位）、環境（分単位）を独立に扱う。雨景の雨量・速さを変更しても環境時間の速度を変更しない。LPの背景切替7秒を転用しない。

## VDS-MOT-103 — Environmental Invariance / 環境の不変量

必須：地形、水平線、視点、意味を持つ空間構造は時間によって変化させない。光、霧、空の色調、空気遠近、反射光だけを変数とする。利用者が風景モードを明示変更した場合は別の構図を許容する。

## VDS-MOT-104 — Continuous Fluctuation / 連続した揺らぎ

必須：有界な連続ノイズを用い、明確な反復周期や不連続な明滅を避ける。固定シード、滑らかな補間、複数の時間尺度を組み合わせる。反射は光・霧と連動させる。時間尺度は周期ではない。

## VDS-MOT-105 — Attention Neutrality / 注意の非競合

必須：背景はコンテンツの可読性と操作を妨げない。5秒では動きを意識しにくく、3分で初期状態との差に気づけることを初期の評価仮説とする。30秒、10分も確認し、長時間の知覚評価と画素差を区別する。色・透明度は急変させない。例外は星空のまたたきだけで、条件は[VDS-WLD-228](../media/world-motifs.md)に定める。

## VDS-MOT-106 — Temporal Continuity / 時間の連続性

必須：記事選択、シャッフル、ピント、画面サイズ、全画面切替では環境の経過時間を初期化しない。別ビューや非表示から戻る時は停止位置から続ける。ページ再読み込み時の初期化は許容する。

## VDS-MOT-107 — Temporal Autonomy / 環境時間の自律性

必須：環境時間は利用者の入力やコンテンツの再生速度と独立させる。入力のたびに景色を切り替えない。描画は固定地形をキャッシュし、環境の合成状態を毎秒4回（250ms間隔）を初期値として更新する。

## VDS-MOT-108 — Temporal Stillness / 時間の静止

必須：一時停止、タブ非表示、画面外、軽減モーション時は環境時間を停止する。再開で停止中の経過時間を加算しない。停止時も現在の風景と文字・操作を保持する。OSの軽減設定中は背景変化を止める。

### 雨景の初期トークン

| 変数 | 範囲 | 代表時間 |
| --- | --- | --- |
| 光源の水平位置 | 幅の52〜64% | 240秒 |
| 光の強度 | 合成係数0.24〜0.42 | 300秒 |
| 霧 | 合成係数0.10〜0.26 | 180秒 |
| 空の色調 | 暖色〜青緑 | 420秒 |
| 反射 | 合成係数0.12〜0.26 | 光75%・霧の薄さ25% |
| 水平線 | 高さの79% | 固定 |
| 更新間隔 | 250ms | 可視・再生中のみ |

正本は[design-tokens.json](../tokens/design-tokens.json) の motion.ambientEnvironment。これらは雨景の初期値であり、他のUIの必須速度ではない。LPの既存モーション値は変更しない。

## External Disturbance — 外乱 / 認識の外側にある世界

思索型UIの場には、利用者のために発生するわけではない現象が存在してよい。環境の連続変化、自律着水、利用者の介入と区別し、外乱は観測できる範囲の外から訪れる有限の出来事とする。Pond Gaze（VDS-EPI-109〜116）に適用する。情報を提供しない現象を許容し、個人の関心・記事間の関係を推定しない。

<section class="reference-example" aria-labelledby="disturbance-example">
<h2 id="disturbance-example">四つの空間から訪れる外乱</h2>
<svg viewBox="0 0 320 160" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="画面外の波、水面下の影、水面を漂う葉、手前の草のしなり。実画面では同時発生させない。" style="width:100%;height:auto">
<rect width="320" height="160" rx="12" fill="#DCE7DD"/>
<g fill="none" stroke="#668C7C" stroke-width=".75"><ellipse cx="-23" cy="45" rx="72" ry="30" opacity=".4"/><ellipse cx="-23" cy="45" rx="100" ry="42" opacity=".25"/><path d="M78 118Q136 85 207 104" opacity=".25"/><ellipse cx="247" cy="59" rx="24" ry="9" opacity=".25"/></g>
<ellipse cx="150" cy="100" rx="42" ry="10" fill="#46614C" opacity=".10" transform="rotate(-12 150 100)"/>
<path d="M240 57Q249 45 262 56Q252 65 240 57Z" fill="#849889" opacity=".55"/><path d="M240 57L261 56" stroke="#46614C" stroke-width=".6"/>
<g fill="none" stroke="#536D58" stroke-linecap="round" opacity=".45"><path d="M8 160Q9 135 29 122M19 160Q22 136 43 132M30 160Q35 145 54 142" stroke-width="1.3"/></g>
</svg>
<p>静止概念見本。四つは同時発生ではない。記事や関係を表す図ではない。</p>
</section>

## VDS-MOT-109 — Exogenous Event / 外部からの出来事

必須：外乱は利用者の入力・記事選択・自律着水と独立して発生する。利用者へ注意や操作を要求しない。時刻は可視・再生中の経過時間とし、操作に応じて発生率を変えない。

## VDS-MOT-110 — Invisible Cause / 見えない原因

必須：遠方からの波は起点を画面外に置き、波の到来と通過のみを描く。水面下の存在は正体の判別できない淡い影と短い航跡で示す。具体的な魚・動物や説明ラベルを必須にしない。原因を断定する情報表現ではない。

## VDS-MOT-111 — Peripheral Perception / 周辺で感じる風

必須：風は水面の変形を主表現とせず、観察者側の視界の端にある少数の抽象的な草のしなり、まれに空中を通過する小片で感じさせる。草は端に留め、空中の小片は着水させない。音は初期仕様に含めない。風の吹き始め・停止を滑らかにする。

## VDS-MOT-112 — Independent Existence / 独立した存在

必須：漂流物は葉を想起させる小さな抽象形状と微細な航跡で描き、ゆっくり横断する。停止・回転などを連続的に変化させる。記事・リンク・推薦・クリック可能な対象を対応させない。外乱に知識の意味を強制しない。

## VDS-MOT-113 — Rare Occurrence / 希少性

必須：外乱は非周期的で、一度に最大1種類。初回は最低60秒の可視時間を置く。終了後には最低30秒の静寂（他の外乱がない時間）を置く。下表の間隔は各モチーフが次に発生可能になるまでの待ち時間であり、競合や静寂の条件によって実際の間隔は延びる。通常の波紋は独立して続く。

## VDS-MOT-114 — Bounded Disturbance / 有界な揺らぎ

必須：外乱は環境と波紋の物理表現に限定し、記事の文字・位置・寿命・選択・フォーカス・クリック領域・接続根拠を変更しない。遠方波と水面下の存在による波紋の変形は局所的かつ最大2.4 CSS pxとする。外乱の描画層は操作を受け取らない。風は観察者側の表現を優先する。

## VDS-MOT-115 — Natural Relaxation / 静寂への復帰

必須：外乱は滑らかに現れ、減衰し、元の場の状態へ戻る。一時停止・非表示・画面外では時計を止め、再開時に経過を飛ばさない。軽減モーションでは外乱を表示せず新規発生も停止する。外乱によって既存の言葉や余韻を消去しない。

| モチーフ | 次の発生可能まで | 継続時間 | 空間 |
| --- | --- | --- | --- |
| 風 | 60〜150秒 | 5〜12秒 | 観察者の周囲 |
| 遠方からの波 | 90〜240秒 | 12〜24秒 | 視界の外 |
| 漂流物 | 120〜300秒 | 30〜60秒 | 水面 |
| 水面下の存在 | 180〜420秒 | 8〜18秒 | 水面の下 |

正本は[トークン](../tokens/design-tokens.json)の motion.externalDisturbance。値はPond Gazeの初期値で、一般のUIに外乱を強制しない。外乱は環境の時間性・認識の伝播・儚い顕在性とは別の設計軸である。
