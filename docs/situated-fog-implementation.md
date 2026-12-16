# Situated Fog 改訂2 — Reader実装計画

**状態：proposed / 未実装。2026-12-16。** [38規範候補](../media/situated-fog.md)・[候補トークン](../tokens/situated-fog-proposal.json)。
目的は浮遊アニメーションの追加ではなく、固定された身体の周囲で認識可能性が変化する環境を実現すること。Reader [PR #50](https://github.com/yamaguchiyoshito/vivia-reader/pull/50) の head `539a4f33481f85be60df5698c5662b2b8decc166`（未マージ）の刷新のみ。既存CI [49691013609](https://github.com/yamaguchiyoshito/vivia-reader/actions/runs/49691013609) は238件、14ルート、320/390/768/1440px、動的・静止分岐で成功した**改訂前**の証拠。ここで提案する挙動の検査は未実施。

## 1. 実装スコープと変更点

| 維持 | 変更 | 含めない |
| --- | --- | --- |
| 夜専用 #fog、試読hash、公開catalog/readPage/routeExcerpt、C=(0,1.6,0)、月光、3D媒質、品質段階、共通停止、lifecycle、非保存 | 単一中央断片を少数の世界内の言葉へ。物理密度から顕在性を計算。前後文脈の開示を廃止し、出典だけ接続。 | 自律・手動歩行、カメラ移動やパン、ユーザー身体の表示、地図・経路、星座線、チャット/創作/保存、天気連動、音、他タブ変更 |

**不変量：観測者、光源、記事ID、環境時間、意味。可変量：語の世界座標、距離、可視性、画面投影、局所密度。**
散策は自己移動による邂逅、霧は定点における可知性変化。見渡しは初期版では画角内の自由な注意とし、視線センシング、首振り操作を実装しない。必要性が知覚レビューで確認された場合に別途提案する。

## 2. 一人称空間と光源

x=右、y=上、z=正面、仮想m。C=(0,1.6,0)、視線(0,0,1)、地面y=0、垂直FOV45°、遠点60m。
夜の開けた場所。暗い地表と不明瞭な地平線以外に景物を置かない。眼の上下動、歩幅、回頭、速度、経路といった身体運動変数はモデルに存在しない。入力でposeを更新しない。
月への方向L=(-sin25° cos30°, sin30°, cos25° cos30°)を既存値から維持。月円盤なし。遠方の光と地表付近の密度によって景色を知覚する。

```text
                                      月（画角外）
                                         ↘
                              地上付近の霧・散乱光
                言葉A          言葉B               言葉C
    C ● ---------- 近景 -------- 中景 ---------------- 遠景 ---->
      目の高さ1.6m/水平正面   6–12m     14–24m         28–42m
    ─────────────────── 地面 y=0 ─────────────────────────────
    Cは変化しない。距離帯は診断・初期配置用であり描画平面ではない。
```

3D密度・散乱の正本は Reader の `volume-model.js` と `volume-renderer.js`。前候補の直接光0.65／密度変調0.55–1.45から、実画面調整済みの直接光0.35／密度変調0.18–1.82・二重smoothstepへ揃える。仮想値であり実測校正ではない。

`sigma(p,t)=0.06*exp((1.6-max(p.y,0))/3.2)*mix(0.18,1.82,smooth(smooth(n(p,t))))`。
64³ R8の三次元値ノイズ（12³周期格子から補間、最大tile 192×32×192m）、3周波数0.72/0.22/0.06、風0.06m/s方位70°、局所変形最大[1.5,0.2,1.5]mとする。継続する環境時間で形状が変化。局所密度の近似による月方向透過率とHenyey–Greenstein g=.75による単一散乱積分、環境光.035、albedo .98、自己発光0。現行コードと同一seed,t,ray,qualityの景色を保ち、画面の相対輝度上限.075、地面交差で光路終了、露出固定、夜パレット・全幅上端のシェルへの接続を維持する。新しいfog shaderの刷新は本フェーズに含めない。

## 3. 言葉の世界モデル（認識対象）

### 3.1 原文の取得と寿命
- 公開catalogから重複なしで最大6記事（1記事につき1断片）を初回activationに取得。候補はランダム順。最大20本文request、並列4、6件確定で追加組を発行しない。
- 完結した短文・原文の独立した一行8〜40 Unicode code points。既存routeExcerptによるプレーンテキスト正規化を許可するが、意味を変える要約・切り詰め・生成・文脈補完は禁止。コード・表・タグ・リンク・見出し等の除外は既存抽出契約を継承。前後文の存在は要件から外す。断片に元の公開ID、タイトル、位置（行indexと該当範囲）を保持。
- 取得済みプールはactivation内で不変。時刻・選択・可視性・画面サイズによる再取得や入替なし。見えなくなったものは同じ個体として再び現れ得る。取得不能時は existing empty/error/500ms遅延statusと例外的再試行を用いる。一部適格なら取得分だけで成立。
- seed、activeTimeMs、前回提示ID集合（最大6、重複回避優先のためだけ）をページメモリに保持。プール・注意・focus latchはactivation離脱/pagehideで破棄し、再入場で新しいサンプル。リロードでメモリも破棄。閲覧行動の記録、永続化、新規API/送信はなし。

### 3.2 世界座標と浮遊

`FogEntity={id,title,fragment,sourceSpan,worldAnchor,phaseSeed}`。候補記事の内容や関連度を空間配置へ入力しない。seed付き乱数を記事抽出と世界配置で分離。seedによるシャッフルで記事と座標を結合する。
6スロットの初期分布：近景2（z=6–12m）、中景2（14–24m）、遠景2（28–42m）。不足時は利用可能な候補で近景から順に割当、中央への固定はしない。各帯の角度・高さはランダム。y=0.9–2.5m。yawは±35°以内、うち2スロットを狭い画角内にも入り得る±9°以内とする。重複する投影位置は採用前に再サンプル（上限24回）、それでも解がなければ少ない表示数でよい。初期配置時の画面幅に依存して世界座標を作り直さない。

文字の空間位置 p(t)=anchor+offset(seed,t)。密度の残像や物理的な文字粒子ではない。横風方向と整合するゆっくりした方向成分と、独立した微弱な上下変位を持つ**有界かつ連続した漂流**とする。90–160秒の時間節点間を smoothstep 補間し、節点offsetは seed+整数区間index のハッシュから得る（負の時間・moduloによる明示ループはなし、各個体の区間長固定・位相分離）。水平±0.65m、上下±0.18m、奥行き±0.40m。節点間の速度上限は補間式から軸別最大 (3A/90) m/s、近景で概ね0.8–2px/s、中景0.3–0.8px/sを目視の初期目安とする（projected speedはviewport・距離によって変わる）。画面px/sを直接設定しない。大幅な移動・画面一周・周期往復・急な復帰を作らない。確定した軌道と媒質はUI入力で変えない。

射影：F=H/(2 tan(22.5°))、screenX=W/2+F*x/z、screenY=H/2−F*(y−1.6)/z。距離による文字サイズは近景20–22px、中景16–18px、遠景16pxを初期値に連続補間。mobile近景18–20px、他16px、ユーザー文字倍率尊重。zの変化で文字サイズが呼吸するように脈動しないよう、初期距離に基づくサイズをactivation中は固定する。奥行きは投影された動き・顕在性・文字サイズ差から感じる。resize時のみ再計算、同じworld座標を保持。

### 3.3 可視性：媒質を認識の条件にする

同一seed,tの `densityAt` で C→p の透過率を積分。背景とは別の光路で、同一の密度関数を利用する（CPU 12 midpoint samples/個体、最大6、render tickに合わせて更新、GPU readback不要）。
`T_word=exp(-sum(sigma(C+dir*(i+.5)*ds,t)*ds))`。距離0や範囲外、地面交差、無効座標は除外。
- 可視候補：視野内、全targetと予約したタイトル領域が安全域内、T≥.48が連続1.5s。
- 非顕在：T≤.36が連続2s、または画面外／安全領域外／優先対象との衝突。中間領域では現在状態を維持。focus/heldは例外。
- 入口16px・出口8pxのinsetで画面境界もヒステリシス。文字の実測矩形（44px目標領域含む）を用いる。衝突・同時最大3（heldとfocus latchを含む）：既存可読→先着/seed固定順、意味・距離の順位づけなし、空きがなければ非顕在。320pxや文字拡大は1–2件でよい。
- 遠方・濃い霧の言葉は存在するが不可視かつinert/aria-hidden/非tab対象。MVPで不可読な文字シルエット、blur文字、低対比の操作対象は出さない。可読になった最初のフレームから対比≥4.5:1を保証。可視性は状態遷移で表し、読めるUIを低opacityにしない。別の新しい言葉へ置き換える演出はしない。
- 出現・消失は自然な密度・視野・衝突から起きる。30–90秒程度の変化が観察できることをレビューの目安とするが、固定タイマーではない。0件でも正常、通常の空白に検索中メッセージや促しを出さない。seedによって偏りがあれば密度・配置・閾値を調整し、強制提示・自動抽選は追加しない。

## 4. 注視と試読への接続

ユーザーは無操作で佇める。唯一の意味的な操作は、見えている言葉に注意を留めること。風景にはボタンの装飾を置かない。

| 状態 | 挙動 |
| --- | --- |
| Hidden | 同じ言葉のworld poseは計算され続ける。文字DOMは非表示かつ非操作 |
| Drifting | 可読位置に文字だけを表示。自身の世界座標からゆっくり投影 |
| Focus-latched | キーボードfocus中／pointerdown−up中だけ表示座標を保持（タイトル未開示）。hoverのみの開示なし |
| Held | 言葉をclick/Enter/Spaceで明示起動。位置を留め、下方に同じ記事のタイトルだけを表示。本文前後は表示しない |
| Released | 再起動/Escでタイトルを閉じる。フォーカスが残る間は位置を保持、blur後に自然な現在位置へ再顕在。高速catch-upや一時的な二重表示はしない |
| Reading | ネイティブのタイトルリンク `#shidoku/<24桁ID>` で既存試読へ。離脱で状態破棄 |

- 「留める」のは注意のための表示投影であり、世界の軌道・物理状態ではない。現在位置との差が小さいときは同じ投影へ戻す。大きい場合は旧表示を除去して、軌道が次に描画条件を満たしたときに通常表示。別の言葉を生成しない。
- 抑制された元のworld projectionを複製表示しない。明示holdは同時に1件。別の言葉の起動で旧holdを解除。focus latchの安全性を優先し、focusされた言葉とタイトルを勝手に隠さない。Tab順は実IDの固定プール順の可視対象、座標ごとに並べ替えない。Escでタイトルを閉じ、元の言葉へfocus。キーボードのみfocus-visible。
- 断片はネイティブbutton[type=button] / aria-expanded / aria-controls、44×44px以上。タイトルは通常のa、下線、44px行高、開示時だけ。背景・カード・border・常設underlineなし。clippingしない。表示前に断片とタイトルの実測サイズを計算し、タイトル下方24px（mobile16px）の安全域を確保、重なり時は他の未保持語を抑制する。同じ要素内で同期開示、移動やフェード完了を待たせない。
- 明朝、基準字色#F1EEE5、title#B9C8AE、focus#C6AC73、leading1.95、断片最大360px（モバイルmin(280px,場幅−40px)）、サイズはrem相当で拡大可。200%文字/狭い画面で予約矩形が収まらないときは1件の静かな静的表示＋自然な縦スクロールへ。切り捨てや横スクロールは不可。これは操作性の例外であり、通常の中央固定読解レイアウトには戻さない。

## 5. 描画アーキテクチャ・停止契約

```mermaid
flowchart LR
  C[固定された身体と光源] --> V[既存GL霧描画]
  D[同一密度・activeTime] --> V
  D --> T[言葉までの透過率]
  P[世界内の固定プールと軌道] --> T
  C --> J[世界座標の射影]
  P --> J
  J --> G[顕在性・重なり判定]
  T --> G
  G --> H[文字DOM]
  A[任意の注視] --> H
  H --> R[試読]
```

- 既存 `createFogRenderer` のpaint tickに、CPU側density sample・projection・非重複判定を接続（同一seed,t,viewportを1回通知）。密度データは生成済み64³ volumeを参照し、全体の再生成／毎frame new texture／GPU readPixels を禁止。背景描画引数に記事・focus状態を加えない。DOMは最大6要素を再利用、可読最大3。CSS transformによる表示位置更新、実寸測定はフォント/viewport/内容変更時だけ、毎tick一括更新。DOM用別RAFやsetIntervalなし。
- `frameScheduler.client('fog',activationSignal)`、現行normal/low/minimum品質（48/32/24steps、0.5/0.36/0.25 scale、180k/100k/60k画素、24/18/12fps、maxDimension640）を維持。5s窓実paint間隔p90>目標×1.6で劣化し最小未達で静止。モバイルlow開始。可視性のヒステリシスはtick数ではなくactiveTimeMs差。
- 共通の外観メニュー「霧の動き」・OS軽減・hidden/offscreen・離脱で**霧と語の世界時計・投影・顕在性の自動切替を同時停止**。再開は停止点から、catch-upなし。目を留める操作は停止policyではない。
- WebGL2未対応/loss/性能降格では既存CPU静止絵（最大160px/24steps、連続描画なし）へ、語の世界も同時に静止。静止画面で0可読語の場合は、プールから1件を安全な非中央寄りの投影位置で可読にする静止専用表示（密度の視界条件だけを迂回、元記事・色・サイズ・背景tは同じ）。時間を進めたり別の語を取得しない。pause/reducedでも同様。明示停止中も注視、タイトル、試読は利用可能。復帰時に例外表示は自然な配置へ戻す（focusは保護）。
- 取得失敗・静止代替・通常の0可読は分離。離脱でrequest abort、scheduler pending 0、listener/observer/GL dispose、focus/DOMプール破棄。既存のprivate/public境界、他ルートlazy load、監視・保存・外部通信の禁止を遵守する。

## 6. 実装順序（すべて未着手）

採用作業は既存Reader draft PR #50の現在headを再確認して継承する。VDS PR #3の設計採用が入力。main/Pagesを変更せず、公開用CI成果物から既存の本人限定previewでレビュー。各Pの完了条件と単体・回帰が通った状態で進める。

| P | 作業・主な変更パス | 完了条件 |
| --- | --- | --- |
| P1 | `fog/model.js`：6件プール/原文の短い断片/出典span/20・4上限、旧前後文脈依存を分離。`fog-entities.test.mjs`（新規候補） | 一意ID、原文一致、境界、partial/empty/error、abort、取得上限、seed再現。UIはこの段階では未変更 |
| P2 | `fog/entity-field.js`（新規）：座標・漂流・projection・密度積分・ヒステリシス・安全域/衝突・3上限。 `volume-model.js`：透過率helper共有。`fog-field.test.mjs` | C不変、同一seed/t、距離投影、T解析解、揃わない軌道、0–3、focus保護、physicsへの入力逆流なし |
| P3 | `fog/index.js`・`fog/fog.css`：中央文章/前後段落/measure旧stageHを撤去、全幅場＋漂うDOM、注視ラッチ、title link、既存status例外。 `fog/motion.js`・`volume-renderer.js`：既存tick/volume/停止に接続 | 無操作だけで存在と変化、ボタンバーなし、1回で出典、可読位置/44px、停止・静止代替で操作可能 |
| P4 | `config/public-site-layout.json`・cache revision・公開module mapping、`tests/fog-model.test.mjs`・`scripts/smoke-reader-routes.mjs`、必要に応じ `smoke-fog-field.mjs`（新規）。`DESIGN.md`・`docs/architecture/experience-runtime.md`：採用値と検証記録、registry必要時更新 | 全テスト・stage・direct routes・branch CI。固定seedの時系列画像・diagnostics、GPU/CPU分岐 |
| P5 | 本人限定previewで実画面レビュー | 30秒/3分/10分滞在、試読・散策・従来霧との比較。本人の評価後にパラメータ校正・採否。main/Pagesへのマージ・公開は別依頼 |

P1の新モデルはP3で呼出元を切り替えるまで旧API互換にする。P2ではpure modelのみ先行検証し、旧UIに未完成状態を接続しない。P3/4の切替で古い文脈出現CSS・DOM・テスト・仕様を一括除去。VDS jsonはまだbuild/resolveの入力ではない。採用時にReader tokenの固定版と一致する値を記録する。

## 7. 受入試験（新規仕様、未実施）

| ID | 客観判定・証拠 |
| --- | --- |
| T01 身体 | C・forward・FOVが600sおよびクリック/ドラッグ/スクロール/resize（aspectのみ）で不変。歩行stateなし。 |
| T02 空間 | 同じ横移動を近6m・遠30mで射影すると近景5倍。seed,t,aspectを固定し同じ値、異なるarticleIDでも物理軌道不変。resize後もworld coords同じ。 |
| T03 透過 | 一様sigma=.06なら距離6/12/24/42mでT=exp(-.06d)、CPU誤差1e-6。実noiseのray積分、T上下閾値＋時間hysteresis。 |
| T04 寿命 | 6（不足可）IDはactivation中不変、初回取得上限20・並列4、600s・入力後の追加fetchなし。非顕在の同じID再顕在、正常0件とerror/empty区別。 |
| T05 顕在 | 同一seedの0/5/30/120/600s、各サイズで0〜3（hold/focus含む）、重なり・画面外の操作対象なし。鋭い点滅・一斉入替・フレーム間飛びなし。複数seedで可読/非顕在が発生することを比較、文字を強制生成しない。 |
| T06 注視 | click/touch/Enter/Spaceでタイトルのみ同期表示。源ID一致。フォーカス中の位置一致±1px（resize除く）。前後本文やカード0。別hold/解除/Esc、Tab、pointerdown対応、focus中の非顕在禁止、注視前後の同t canvas/全軌道一致。 |
| T07 対比・寸法 | 主文/title≥4.5:1、focus≥3:1、44px対象。320×568/390×844/768×1024/1440×900、横向き、200%文字、長いタイトル、折返し、非横scroll、読み取れる静止代替。 |
| T08 停止 | explicit pause/reduced/visibility/offscreen/settings menu/route離脱でtime不変・RAF pending0、自然復帰、設定保存増なし。WebGL2/contextlost/初期0可読で静止例外1語・試読維持。 |
| T09 資源 | 1共有frame client、fog描画品質段階、最大6CPU光路×12 samples/tick、全tick計測、p50/p90、実機負荷。0/5/30/120/600sの同seed PNGと短時間の動画/時系列記録、GPU未対応なら静止と明記。 |
| T10 回帰 | 全Node22 node:test、syntax、public staging、14ルート・昼夜切替・再入場・試読の実リンク・他タブのlazy load・storage/network差分・browser errors0。改訂前238件の合格を流用しない。 |
| T11 知覚 | 本人が静止している／画面を旅している／中央に文章を読むのどれに感じたか。初回30sに場所と光方向、3分にゆっくりした浮遊と顕在の変化、10分に反復・酔い・急かされ感・読み取りづらさ・思考の余白。試読・散策・改訂前との比較、定点・環境受動の違いを識別できることを採否条件とする。自動テストの代替にしない。 |

T11が未達の場合は見た目を装飾で補わず、密度分布、距離範囲、軌道振幅、透過率閾値、文字数のうち一変数ずつ調整する。身体の移動禁止、無操作、前後文脈非開示、原文、アクセシビリティ、非保存は調整してよい変数ではない。

## 8. 設計根拠・境界

初版の調査を継承：WMO [Radiation fog](https://cloudatlas.wmo.int/en/radiation-fog.html)、PBRT [Transmittance](https://www.pbr-book.org/4ed/Volume_Scattering/Transmittance)・[Phase Functions](https://www.pbr-book.org/4ed/Volume_Scattering/Phase_Functions)、[CLOUD FOREST](https://www.ycam.jp/en/archive/works/cloud-forest-fog-installation-47784/)、[Blur Building](https://www.moma.org/collection/works/105183)、WCAG [1.4.3](https://www.w3.org/TR/WCAG22/#contrast-minimum)・[2.2.2](https://www.w3.org/TR/WCAG22/#pause-stop-hide)。自然現象・光学・環境芸術を参照した独自のUI設計であり、霧の知覚効果を実証する資料ではない。言葉は実物の光学的粒子ではない。3Dモデルと透過率を認識の顕在条件として利用する設計仮説。数値は知覚レビューで校正し、根拠なく物理的実測値と称しない。
