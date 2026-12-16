# Situated Fog — Reader 詳細設計

**状態：proposed / 未実装。2026-12-16。**
規範候補：[FOG-01〜38](../media/situated-fog.md)。数値の正本候補：[situated-fog-proposal.json](../tokens/situated-fog-proposal.json)。
これは実装契約・検証計画であり、現行VDSやReaderの動作、版、公開サイトを変更しない。

## 1. 現状と変更の境界

Reader [PR #50](https://github.com/yamaguchiyoshito/vivia-reader/pull/50) / head `3878216a5dd527af7b8e7d9d7c372354b877f3f8` に四断片、独立した前後文脈、離れる、晴らす、別の霧と三枚の2Dノイズがある。これは比較対象で、mainに採用済みとはみなさない。
夜選択、共有試読、外観の独立、catalog・readPage・routeExcerpt・sourceURL、activation scope、共有frameScheduler、公開ハッシュ `#fog` と `#shidoku/<24桁ID>`、既存データ・private/public境界を維持する。
星空PR #49、他タブ、Pages、VDS現行版を変更しない。設計後の採用PRで実装、プレビュー、計測を行う。

| 現行候補 | 新候補 |
| --- | --- |
| 同時4候補から選ぶ | 一つに遭遇する |
| 前後別開示、離れる、晴らす | 断片自身の一回の起動で両文脈とタイトル、再起動で閉じる |
| 別の霧 | 再入場時に新規サンプル。自動更新なし |
| ボタンバー・囲い | 風景内に常設インストゥルメントを置かない |
| 操作に応じた局所clear mask | 入力が霧の物理状態を変えない |
| 2D繰返しテクスチャ | WebGL2の固定カメラ・3D媒質の光路積分 |

## 2. 画面構成・状態

正常時のシェルは既存ナビゲーション。霧stageに角丸カード枠、パネル見出し、指示、ステータス、ツールバー、フッターを置かない。Canvasは風景のみ、article DOMは文字のみ。場の色をシェル夜色へ自然に接続する。
中央断片は明朝20px（540px以下18px）、行間1.95。文脈は17px/16px、タイトルは同じ明朝の通常リンク（下線は意味を持つ）。表示最大幅600px、横パディング32/20px。文字にグロー・ぼかしはなし。風景は pointer-events:none / aria-hidden。通常時は音なし。

```text
             開示前                     開示後
          （静かな霧）             前の一文（元の位置順）
                                      
            主断片                   主断片  ← 同じ座標
                                      
          （静かな霧）             後の一文
                                      記事タイトル（試読リンク）
```

### 状態機械

```mermaid
stateDiagram-v2
  [*] --> Loading
  Loading --> Fragment: eligible
  Loading --> Empty: bounded sample, no eligible
  Loading --> Error: fetch failed / no eligible with failure
  Empty --> Loading: retry
  Error --> Loading: retry
  Fragment --> Context: activate the fragment
  Context --> Fragment: activate the same fragment
  Context --> Reading: article title link
  Reading --> [*]
  Fragment --> [*]: leave
  Context --> [*]: leave
  Loading --> [*]: leave / abort
```

- Fragment：表示する文章は1件・1文。前後の文脈、タイトル、リンクは不可視かつアクセス不可。データ自体は公開本文であり、隠すことはアクセス制御ではない。
- Context：同じ断片を同じアンカーに保持し、原文の前の一文・後の一文・実タイトルを上下（タイトルは後の一文より下）に同時に開く。タイトルのhrefは `#shidoku/<article-id>`。試読の既存出典導線からCosense原文を開ける。風景内に出典リンクを重複追加しない。
- 明示的な起動（タッチ、クリック、Enter/Space）だけが開示を切り替える。ホバー・フォーカス・時間経過・スクロール・光の変化は起動ではない。二度目は任意の折りたたみであり、必要な手順ではない。断片のDOM要素は `button[type=button][aria-expanded]`、`aria-controls` と44px以上の領域、背景・枠・角丸を持たない文字。開示後も同じ要素でフォーカスを保持。キーボードのみfocus-visible、pointer時はcursorと微細な下線。タイトルはネイティブa。必須機能をhover専用にしない。
- semantic commitはイベントの同じ処理内。文字は最初の表示フレームから4.5:1を満たす。任意で480msのコントラスト微調整（閾値未満や透明度0からのフェードは禁止）、移動・拡縮なし。停止・軽減時は即時完成。Context内で開示を細分化しない。
- Loadingは通常は霧のみ、500msを超える実取得中だけ「言葉を探しています…」と非侵襲的なstatus。偽の待ちを置かない。Emptyは「今回の範囲では断片が見つかりませんでした」、Errorは「言葉を読み込めませんでした」と静かなテキスト再試行（例外的な明示操作）。空とエラーを無操作の成功に見せない。背景描画のエラーは読書を妨げず静止代替へ。この状態は利用者の認識状態と分離する。

### 幾何契約

stageの利用可能高さ H は共通ヘッダー下の実ビューポート。幅WはパネルのCSS幅。上下は独立領域、本文の字数に応じて折り返し、主断片の初期中心 `y0` は H/2 を目安とする。
開示前に取得済みの三文・タイトルを同じフォント/幅/行高で計測する（一時的な非表示・aria-hidden測定ノードは初回render前に削除）。主断片高さF、上文脈高さA、下文脈とタイトルの合計B、間隔G=40/20px、安全余白P=32/20pxとして、`y0=max(H/2, P+A+G+F/2)`、`stageH=max(H,y0+F/2+G+B+P)`。上文脈は主断片上端-Gを下端、下文脈は下端+Gを上端とする。タイトルは下文脈下に24px。Bにはこの間隔を含む。これにより開示前後で y0 と stageH は変化しない。短い画面は通常の縦スクロールで全情報に到達（強制スクロール、横スクロール、本文切り捨てなし）。リサイズ、フォントロード、文字サイズ変更は再計測してよい。キーボード起動でページを自動移動させない。フォントの読み込みは既存のみ。
図示の文章位置は概念例。世界の3D座標や距離とは結び付けない。

## 3. 記事データと二つの寿命

既存catalogとfog/model.jsの抽出境界を再利用。本文から原文の連続する前・中・後の引用可能な文を抽出する。中心14〜76 Unicode code points、前後各8〜125。見出し、コード、表、タグ単体、URL、参考リンク、欠損文を境界として跨がない。既存のrouteExcerptによるプレーンテキスト正規化のみ（生成・要約・補完なし）。抽出処理が原文と連続性を保証できない場合は不採用。公開24桁IDとtitleを同じ候補として紐付け、記事のすり替えなし。
有効IDを無作為に並べ、最大20件、並列4件で読み取る。各組のallSettled後、シャッフル順で最初の適格記事の候補一つを採用し、残り組を発行しない。直前に提示した記事IDだけをページメモリで除外優先（他がなければ再出会い可）。クリック履歴・選択履歴は保持しない。失敗ありかつ無適格はError、全成功かつ無適格はEmpty。空catalogもEmpty。リトライでは同じactivation内の古いrequestをabortし、遅延結果を無視する。
`FogEncounter={articleId,title,before,fragment,after}` はactive scopeでのみ存在。 `disclosure:boolean` は同スコープ、初期false。離脱、リロード、pagehideで破棄。
`FogWorldMemory={seed,activeTimeMs,lastOfferedId}` は同じページのfog module instance内だけで保持。生成シードと環境時間は再入場で続き、直前の提示IDは重複回避のためだけ。ページリロードで破棄。新しいlocalStorage/sessionStorage/IndexedDB、送信、追跡、カタログbodyの永続コピーは追加しない。
厳密には「認識状態を捨てる」と「同じ風景に戻る」を両立する。VDS-MOT-106を尊重し世界の時間と断片寿命を分離する。

## 4. 空間モデル

世界単位を仮想mと定義（実測校正ではない）。x=右、y=鉛直上、z=正面。観測者 C=(0,1.6,0)、水平正面、垂直FOV45度。世界の地面y=0。ピクセルをNDC (u,v)（上を正）へ変換し、aspect=描画stageのCSS幅W/実高さstageH、$d=normalize(u\,aspect\,tan(22.5°),v\,tan(22.5°),1)$。カメラのaspectのみリサイズに追従。遠点60m。d_y が負なら地面交差距離 -1.6/d_y と60の小さい方まで積分。遠点の向こうは連続した空・地表の境界輝度で閉じ、切断面を見せない。地表は暗い低コントラストの面のみ（草・道・樹木・人物等を新規に描かない）。地平線は霧で弱める。月を画面内に描かない。
0–5m / 5–20m / 20–60m は検証時の距離帯であり、実描画の分割平面ではない。

## 5. 密度モデルとモーション

放射霧を参照。平均消散係数の高さ依存は
`sigma(p,t)=0.06 * exp((1.6-max(p.y,0))/3.2) * mix(0.55,1.45,n(p,t))` [m^-1]。
光学水滴を個別に描画しない。`n` は[0,1]の連続ノイズ。
- seedから64^3のR8 3Dテクスチャを生成（約256KiBのデータ、実メモリは別途計測）。周期境界で滑らかにつながる三次元値ノイズを体積にサンプリングし、trilinear interpolation。GPUで3周波数（相対1,2,4、重み0.72/0.22/0.06）を組み合わせる。最大スケールの世界反復長192×32×192m。細かい周波数成分は弱く、600秒レビューで反復が顕在化しないか確認。三つの周波数は距離帯ではない。
- `q=p-v*t+warp(p,t)`。水平風は方位角70度、初期0.06m/s、0.03–0.12の候補範囲。最初は一定風、密度の滑らかな局所変形のみで試作。warpはseed付き連続時間ノイズ（時間特性30/120s、時間の明示的なmoduloなし）、水平±1.5m、鉛直±0.2m。風とwarpを個別に0にできるテスト入力を持つ。高周波の質感や突風・粒子描画は対象外。
- 時間t=activeTimeMs/1000。物理モデルは入力・認識状態に依存しない。固定シード・同一t・同一視線から同じ色（同じGPU/品質条件）。数値は物理に着想を得た知覚調整値で、粒径分布・湿度・温度や流体の移流拡散方程式を解くモデルではない。
- 近景/遠景の相対速度は共通の3D世界の投影により自然に発生。画面px/sを距離別に与えない。霧の見かけの形状に関する時間尺度は厳密な寿命や周期ではない。

## 6. 光学モデル

月への方向 L=(-sin25° cos30°, sin30°, cos25° cos30°)。方向光、太陽/月の円盤・光条なし。散乱角余弦 $\mu=d\cdot L$（入射 photon -L、観測者への outgoing -d）。位相関数 $P_g(\mu)=(1-g^2)/(4\pi(1+g^2-2g\mu)^{3/2})$、g=0.75。等方性g=0は検証用。入射照度は弱い等方環境光と月光の合計。月の方向と空間座標を変えない。

距離rまでの直接透過率は $T(r)=\exp(-\int_0^r\sigma_t(s)ds)$。
光線をN分割（48/32/24、step=rayLength/N）し、セル中点の消散係数 $\sigma_i$、透過 $a_i=e^{-\sigma_i\Delta s}$ を求める。
単一散乱＋近似環境光の積分は次を使う（色は線形sRGB、sourceTermは放射輝度、相対値はトークン）：
```text
T = 1, C = 0
for each midpoint p along ray:
    sigma = density(p,t)
    a = exp(-sigma * step)
    moonT = exp(-sigma * heightScale / moonDir.y)
    S = albedo * (ambient + direct * moonT * phase(mu))
        * linear(moonTint)
    C += T * S * (1-a)
    T *= a
    if T < .01: break
C += T * boundaryRadiance
```
moonTは上向き光路上で密度変調が局所値のまま指数減衰する近似（遮蔽・複数散乱・地表反射の正確な物理計算ではない）。boundaryRadianceは空/地表の境界色を線形sRGBへ変換した固定値（色は表示の調整値、物理単位なし）。早期終了は残寄与小の近似。温度・天候・日時の実データ連動を要求しない。
直接光0.65、環境光0.035、散乱albedo0.98、自発光0を初期調整値にする。光源ゼロ／境界輝度ゼロなら黒、密度ゼロなら境界色。固定露出=1から試作。Cが相対輝度上限0.075より明るい場合はRGB全体を0.075/Y倍して色度を保つ。sRGBへ変換して出力。上限はインターフェース対比の保護用であって自然の輝度測定値ではない。全景の露出・月方向をアニメーションしない。明暗方向の意図と自然な階調の両立を実画面で調整し、採用値を記録する。
文字はCanvas描画後のDOM。レンダリングのどの分岐でも既存夜paletteの本文・周辺文脈・focusを保証する。明色appearanceでも夜景は維持。

## 7. 描画・ライフサイクル

```mermaid
flowchart LR
  A[公開catalogと本文] --> M[encounter model]
  M --> D[文章DOM]
  U[明示起動] --> D
  D --> R[共有試読]
  S[世界seedとactive clock] --> V[密度場]
  V --> L[固定光源・カメラ・光路積分]
  L --> C[WebGL2 Canvas]
  C --> P[画面合成]
  D --> P
  X[activation / visibility / motion policy] --> S
```

- WebGL2、fullscreen triangle + GLSL ES 3.00 fragment shader、3D texture。深度帯をシーン用平面にしない。専用レンダラーを霧モジュール内に閉じる。外部CDN、ライブラリ、画像、ネットワーク、WebGPU依存なし。テクスチャはseedと同一関数から生成。
- rendererインターフェース：`render({activeTimeMs,width,height,quality,seed})`、`resize(cssW,cssH)`、`dispose()`。記事・title・開示・DOMイベントを引数にしない。CPU reference density/optics helperをpureにして単体試験と静止代替に用いる。
- `frameScheduler.client('fog', activationSignal)` と既存lifecycleを維持。eligible = active && visible && intersection && motionAllowed && renderer.dynamic && !settingsOpen。active clockはeligible時のみ進む（RAFの初回last=null、負delta/休止差分加算なし）。タブ離脱でrequest.cancel、observer/listener、GL resources/deleteまたはcontext解放、非同期結果のabort。page内seed/tのみ保持。OS reduced、明示停止、画面外、document.hiddenで予約0・時間停止。resizeは停止位置で一回描画してよい。設定ポップオーバー開中も静止する。復帰は停止したtから、キャッチアップしない。
- 画面の外の共通設定：既存ヘッダー「外観」の場所を同じ幅の「外観」メニューへ置き換える候補。従来の外観（環境連動/明色/暗色）は同じ選択肢・保存方式で提供する。霧中のみ「霧の動き：動かす／静止」の行を追加、ページメモリで保持（初期は動かす、OS軽減優先）。メニューは通常閉じ、Escで閉じてtriggerへfocus復帰。場には停止ボタンを置かない。他体験の内部モーション・設定・既存appearanceの意味は変更しない。採用前の追加シェル設計判断。
- 画質：normal 48steps/0.5 CSS/最大180k画素/24fps、low 32/0.36/100k/18fps、minimum 24/0.25/60k/12fps。描画寸法はアスペクトを保って小さい側へ制限、1寸法 max640px。540px以下はlow開始。ピクセル数・stepsを減らしても座標、物理係数、断片は変えない。5秒窓の実paint間隔p90 > 1.6*目標間隔（hidden/resizeを除く）で一段ずつ劣化。最小でも継続未達なら静止代替。真のGPUタイムは拡張利用可能時だけ測り、RAF間隔やCPU時間をGPU時間と誤称しない。ページ内自動アップグレードなし（ちらつき回避）。
- WebGL2未対応・contextlost・shader失敗：同じseed,t,cameraを使うCPU referenceで最長160px/24光路ステップのCanvas2Dを一度描画し保持。実aspect同様、拡大は線形。resizeのみ再描画可。2Dも不可の場合は固定低彩度CSSグラデーション（物理表現の低下を明示した最後の代替）。情報、開示、試読、focusは同じ。GPUエラー回復では断片を変えず、現在のセッションは静止側に留める。OS reducedの場合は静止描画し（GLで一枚またはCPU）、動的フレーム0。

## 8. Readerへの採用作業（未実施）

| Path候補 | 作業 |
| --- | --- |
| apps/reader/src/experiences/fog/model.js | loadFogBatchの抽出を保持しloadFogEncounterへ。1件とbooleanの開示状態に整理 |
| apps/reader/src/experiences/fog/index.js | activationと独立world memory、DOM、loading/error、共通停止policyを接続 |
| apps/reader/src/experiences/fog/motion.js | canvas 2Dによる操作依存マスク・transitionを撤去、clock/visibility契約へ分離 |
| apps/reader/src/experiences/fog/volume-model.js | pure camera/ray/height/noise/scattering/reference |
| apps/reader/src/experiences/fog/volume-renderer.js | WebGL2、自動画質、静止代替、dispose |
| apps/reader/src/experiences/fog/fog-tokens.js | 採用した候補JSONの値を固定版として記録 |
| apps/reader/src/experiences/fog/fog.css | 枠と常設操作の撤去、固定アンカー、responsive、contrast |
| apps/reader/src/app/index.js, apps/reader/index.html, shell styles | 既存外観の選択を維持したメニューと霧だけの停止設定（候補） |
| config/public-site-layout.json | 追加moduleの公開マッピングとimport/cache revision統一。非選択モチーフの一括load禁止 |
| tests/fog-model.test.mjs, tests/fog-volume.test.mjs, scripts/smoke-reader-routes.mjs | state/physics/abort/lifecycle/renderer/fallback/regression |
| DESIGN.md, docs/architecture/experience-runtime.md, 必要ならrenewal-index.json | 採用版/逸脱・検証記録。新規正本文書を登録 |
| .github/workflows/diurnal-preview.yml | branch-only stageとreview artifact/timestack。Pages deployなし |

既存のshellファイル構造、選択中のcommitと公開layoutを採用ターンで再確認する。ここにある新規ファイルは実在すると主張しない。
順序：(1) 1断片とボタンレスDOM／設定 (2) CPU参照と静止scene (3) WebGL2とtime (4) staged browser/timestack (5) 既存の非公開プレビューで知覚レビュー。現行霧PR #50を継承するか新規revisionにするかは実装時に決定し、mainを無断更新しない。

## 9. テスト計画・受入判定（すべて未実施）

| ID | 観点 | 条件と証拠 |
| --- | --- | --- |
| T01 | 断片 | 24桁IDと原文連続性、最大1件、20/4のfetch上限、all-fail/partial-fail/empty/abort。 |
| T02 | 状態 | 1 click/touch/Enter/Spaceで両文脈とtitle。再起動で閉じる。リンクのdirect routeと原文source一致。hover/無操作600sで変化なし。focus/scroll保持、44px。 |
| T03 | 非保存 | 選択前後のstorage/network差分。離脱再入場は開示リセット、直前ID除外優先。 |
| T04 | 物理 | 均一媒質 T(d)=exp(-0.06d)を2/10/25/50mで誤差1e-6以内（CPU）。均一Sの合成Cと解析解、密度/光源ゼロ、HG g=0/0.75、地面交差、同一seed,t/ray一致。GPU参照比較は色空間・品質を固定し8bit各チャネル誤差設定4以内を初期目標。 |
| T05 | 空間 | 同一横風の速度を5m/20mで投影比較。観測点・光源一定。resizeで同一rayを比較。同一tで開示前後のCanvas色一致。 |
| T06 | 対比 | 正常・開示・focus・fallbackの画面、実背景の最明部の相対輝度測定。本文/文脈 >=4.5:1、focus >=3:1。モーション中も静止文字を読み取れる。 |
| T07 | 画面 | 390×844、768×1024、1440×900、320×568、横向き、200%文字拡大。重なりなし、横スクロールなし、全内容到達。概念見本の通り中央に留まる。 |
| T08 | lifecycle | pause、reduced、hidden、offscreen、settings open、leaveで予約0・経過時計不変。resumeは停止点。切替／遅延mount／resizeでリソースリークなし。 |
| T09 | 画質・性能 | 同一seedの0/5/30/120/600秒のPNG＋timestack。画質stepとpixel寸法、paint間隔p50/p90、CPU長時間処理・可能ならGPU時間、degrade/fallback。CI headlessの描画合否と実機性能を分ける。 |
| T10 | 代替 | WebGL2なし/contextlost/shader異常、低画質、停止、light preference、request失敗で本文の操作維持。 |
| T11 | 回帰 | 全node:test、syntax、stage-site、Reader routes/ripple/world CI。昼8/夜7、星空、試読、既存公開hash。main/Pages未変更。 |
| T12 | 知覚 | 画面内にいる／模様を見ている、光源方向、5秒で動きが主張しない／3分で差に気づく、反復・煙感・視線誘導、考える余白を10分観察。断片と風景を同時評価。比較は現行候補対新候補、体験の主観指標であり効果の学術的証明ではない。 |

自動検査で実行できない「霧にいる感覚・思索の生起」は本人によるレビュー項目。合格と称するのは実測後。初期値の視覚調整はトークンへ反映し、理由と未達値を記録する。

## 10. 参照資料・設計判断の境界

**自然現象・光学**
- WMO International Cloud Atlas: [Fog compared with Mist](https://cloudatlas.wmo.int/en/fog-compared-with-mist.html), [Radiation fog](https://cloudatlas.wmo.int/en/radiation-fog.html)。霧の視程・放射霧の形成。
- US National Weather Service: [Radiation Fog](https://www.weather.gov/safety/fog-radiation)。弱風・地表冷却・斑状の霧。
- Physically Based Rendering (4ed): [Transmittance](https://www.pbr-book.org/4ed/Volume_Scattering/Transmittance), [Phase Functions](https://www.pbr-book.org/4ed/Volume_Scattering/Phase_Functions), [Participating Media overview](https://www.pbr-book.org/4ed/Introduction/Photorealistic_Rendering_and_the_Ray-Tracing_Algorithm)。光路上の消散・散乱、Henyey–Greenstein関数。
- [Thresholds and noise limitations of colour vision in dim light](https://pmc.ncbi.nlm.nih.gov/articles/PMC5312015/)。夜の低彩度表現への参考。

**描画手法**
- Epic Games: [Volumetric Fog](https://dev.epicgames.com/documentation/en-us/unreal-engine/volumetric-fog-in-unreal-engine?lang=en-US)。高さ分布、散乱方向、距離と品質の分離。
- Sébastien Hillaire: Towards Unified and Physically-Based Volumetric Lighting in Frostbite, [SIGGRAPH 2015 Advances in Real-Time Rendering](https://advances.realtimerendering.com/s2015/index.html)。体積媒質のリアルタイム描画。ここでは単純な単一散乱で始め、Frostbite自体を再実装しない。

**環境芸術**
- [CLOUD FOREST — Fog Installation #47784](https://www.ycam.jp/en/archive/works/cloud-forest-fog-installation-47784/) (YCAM, 中谷芙二子・高谷史郎, 2010)。環境による形の生成。
- [Fog Sculpture #08025](https://www.guggenheim-bilbao.eus/en/the-collection/works/fog-sculpture-08025-f-o-g) (Guggenheim Bilbao, 中谷芙二子)。水、空気、時間との共同。
- [Blur Building](https://www.moma.org/collection/works/105183) (MoMA, Diller + Scofidio)。情報の減少そのものを体験にする。

**UI**：[WCAG 2.2 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)、[2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide)。現行VDSのquiet instruments・停止規則も適用。

出典は霧の理解・表現選択を支えるものであり、このUIの有効性や具体的パラメータを実証するものではない。月光、場所、カメラ高さ・画角、密度・風・色、計算モデル、操作回数はvivia.の試作に向けた独自設計・仮説。
