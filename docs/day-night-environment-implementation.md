# Diurnal Environment — Reader採用計画

**状態：proposed / 未実装。2026-12-16。**
設計の正本候補は[昼夜環境デザインルール](../media/day-night.md)（VDS-DNE-001〜032）。この文書はReader固有の初期適用と検証の提案であり、実装済みとみなさない。

## 1. 確認した現行仕様

- Design System 0.20.0（[README](../README.md)）。World Continuity、Quiet Instruments、Ambient Temporality、Epistemic Resonance、Modes of Encounterを継承する。
- Reader確認時main：`66528af0602f8c8338eddfbd00f7727bfd973932`。
- [Experience Registry](https://github.com/yamaguchiyoshito/vivia-reader/blob/66528af0602f8c8338eddfbd00f7727bfd973932/apps/reader/src/app/experiences.js) に12体験が登録され、`resolveRoute`が既知のハッシュ、`#bottle`別名、`#shidoku/<24桁hex ID>`、未知ハッシュの既定入口を解決する。
- [Reader source layout](https://github.com/yamaguchiyoshito/vivia-reader/blob/66528af0602f8c8338eddfbd00f7727bfd973932/apps/reader/README.md) にRegistry、生成ナビゲーション、lazy load、lifecycle、activation scope、公開レイアウトの責務が明記されている。
- [Renewal plan](https://github.com/yamaguchiyoshito/vivia-reader/blob/66528af0602f8c8338eddfbd00f7727bfd973932/docs/architecture/renewal-plan.md) の不変条件と、[DESIGN.md](https://github.com/yamaguchiyoshito/vivia-reader/blob/66528af0602f8c8338eddfbd00f7727bfd973932/DESIGN.md) の採用済みモチーフを保持する。
- 現行Registryに昼夜別の所属やその状態遷移は定義されていない。この提案はこれらを追加する。

## 2. 初期タブ分類（採用前の候補）

既存の12体験を失わず、追加の景観や関係計算なしに環境差を作る。

| 現行ID | ラベル | 所属 | 理由 |
| --- | --- | --- | --- |
| shidoku | 試読 | shared | どちらの環境でも原文を読み、記事の同一性と読書位置を維持する共通の足場 |
| rail | 路線 | day | 明示的な結びつきと経路を辿る |
| map | 地図 | day | 分布・地理・全体構造を把握する |
| shoka | 書架 | day | 入荷順・蓄積・記事を探す |
| trail | 道筋 | day | 関係と認識の道筋を意図して辿る |
| islands | 浮島 | day | 認識のまとまりと空間的構造を観察する |
| discovery | 発見 | day | 起点と比較対象を選び、記事間の第三の概念を構築する。現実装の明示的比較・プロンプト生成を保持 |
| observe | 観測 | day | 数値・時系列・観測結果を確認する |
| wandering | 散策 | night | 身体的な移動、出会い、寄り道と局所的な視界 |
| rain | 雨景 | night | 環境と知識の時間的共在 |
| ripple | 波紋 | night | 自律的な提示、認識の共鳴と余韻 |
| shoreline | 波際 | night | 時間的な出会い、寄せ引き、投瓶との遭遇 |

通常タブ：昼8（共通1＋専用7）、夜5（共通1＋専用4）。和集合12。投瓶は既存どおり独立タブに戻さず、`#bottle`別名を維持する。配分数を対称化しない。

目録、星座、水脈、断面、埋火、残像等は探索候補であり、上表の現行12体験には含めない。特に「発見」と夜の「干渉」を分ける。前者は意図的な記事比較と記事の構築、後者は偶然の共在から意味が生じる条件を提供することが核であり、単なるダークテーマ版の発見にはしない。

## 3. 環境選択の契約

### 3.1 状態の責務

以下は説明用の提案モデルであり、実装コードではない。

| 状態 | 意味 | 保持先の候補 |
| --- | --- | --- |
| environment | day / night。選べるタブと環境プロファイルを決定 | 共通シェル・ローカル設定 |
| appearance | 環境連動 / light / dark。アクセシビリティ用 | 共通シェル・ローカル設定 |
| entry.environment | day / night / shared | Experience Registry |
| lastEntryByEnvironment | 環境ごとの最後の有効な体験 | 共通シェル |
| observedState | 既存の選択・読書位置・シミュレーション等 | 各体験の既存lifecycle |
| environmentClock | 個別体験の既存環境時間 | 個別体験の既存runtime |

環境を変えないappearanceの変更と、environment（タブ集合を含む）の変更を区別する。初期UXでは一つの「昼／夜」切替で環境と既定の明暗を同時に変更し、外観の上書きは設定として扱う。初期段階では時刻自動切替を実装しない。後続で追加する場合は明示的な設定、時刻境界、安全な切替条件、再開・停止を定義する。

### 3.2 遷移

| 操作・入力 | 遷移後 |
| --- | --- |
| 初回・ハッシュなし | 最後の環境設定が有効なら復元、なければ昼。既存の既定`#shidoku`を維持 |
| 昼から夜／夜から昼（sharedを表示中） | 試読を維持し、タブ集合と環境を変更 |
| 昼から夜／夜から昼（専用体験を表示中） | 現在の体験をsuspendし、切替先で最後に利用した有効な体験へ移動。履歴がなければ候補既定入口（昼`#map`、夜`#rain`） |
| 既知の別環境への直接URLを開く | 指定した体験を優先し、所属する環境へ移動 |
| `#bottle` | 現行の`shoreline`へ解決し、夜へ移動 |
| `#shidoku/<article-id>` | 共有体験として現在環境を維持し、既存の直接読書位置を復元 |
| 未知ハッシュ | 既存の既定`shidoku`を維持。無効ルートから新規体験名を推測しない |
| ブラウザーBack/Forward | 専用体験の所属とハッシュを整合。共有体験では有効な履歴環境情報があれば復元し、なければ現在環境を維持 |
| 環境切替中の非同期mount | 古いmountを中止し、遅延完了・エラーをアクティブなpanelへ反映しない |
| appearanceのみ変更 | 同じ環境、タブ、対象、状態を維持 |
| 保存設定が不正 / 未使用 | 安全な既定値へ回復。操作可能にし、記事データを変更しない |

自動的に反対環境へ動かすのは**既知の専用体験への明示的なルート要求**を解決する場合に限る。通常ナビゲーションには、その時点の環境に所属しないタブや常設の全タブ一覧を置かない。時刻による勝手な切替は初期スコープ外。

### 3.3 視覚トークンの採用と表現境界

- light / darkの候補値は [tokens/day-night-proposal.json](../tokens/day-night-proposal.json) を一つの値の出所とする。仕様の採用・版更新前には正本トークン・生成CSSへ混ぜない。
- 共通環境は `data-environment`（体験所属と表現文法）と解決済みappearance（色の役割）を別属性として設計する。既定の組合せはday/light、night/dark。
- 既存 `base.css` のatlasの明色面をlightとして保持する。darkではForest系の役割ペアを使用する。既存の `world.css` / Shadow DOM / Canvas / 個別モチーフの固定色は個別に監査し、背景・材質・文字・操作・フォーカス・関係線を役割へ対応させる。一括invertや共通フィルターは禁止。
- 初期のテーマ切替がシェルのみの場合は部分実装と表記し、全モチーフへの暗色対応を主張しない。各体験の表示契約とVDS個別規則を踏まえて段階移行する。原本ロゴ・FIG・物理シミュレーション・記事の同一性は変更しない。
- 共有試読の明朝・文字サイズ・読解状態は同じ。操作の目標サイズ44pxと選択・フォーカスの手掛かりを保持する。環境切替時の文字と操作色は原子的に更新し、背景の任意遷移240msを待たせない。
- 候補値はsRGBの平坦面で指定条件を満たすことを計算で確認済み。実装時に、各モチーフの実際の合成色（背景、選択、hover、focus、エラー、意味線、Canvasと写真）を再検査する。

## 4. 実装の境界

既存ReaderのCognitive localityとR04のExperience Registry・lifecycleを再利用し、シェルに個別シーンの物理や意味の条件分岐を増やさない。

| 採用時に変更する候補 | 役割 |
| --- | --- |
| `apps/reader/src/app/experiences.js` | 環境所属をRegistryに追加。全ルート・loader・data plan・retryの互換を維持 |
| `apps/reader/src/app/index.js` | ルートと環境状態を整合。ナビゲーションと有効panelを一貫して更新。環境固有のシーン実装はしない |
| `apps/reader/src/app/lifecycle.js` | 既存のsuspend / activate / abortを使用。必要な場合のみ契約を最小拡張 |
| `tools/build/sync-experience-markup.mjs`、`apps/reader/index.html` | Registryから静的なアクセシブルなナビゲーションを生成・整合。既存全ルートとパネルを保持 |
| `apps/reader/src/styles/` | [候補トークン](../tokens/day-night-proposal.json)のlight/darkを解決済みappearanceへ割当て、既存の --vv-bg / --vv-paper / --vv-ink / --vv-muted 等を役割別に移行。機能境界と装飾罫線を分離する。ロゴ・FIG・既存景観の固有描画を一律変更しない |
| `tests/experience-registry.test.mjs`、`tests/experience-lifecycle.test.mjs`、`scripts/smoke-reader-routes.mjs` | 環境・経路・単一アクティブ状態・lazy load・状態保持を検査 |
| `DESIGN.md`、必要時の `docs/architecture/renewal-index.json` | 採用したVDS版とReader固有の判断、実装状態、検証結果を記録 |

既存のpublic hash、公開モジュールパス、アセット・データURL、記事データ、公開パイプライン、原文への導線、public/private境界は不変。環境切替が未選択の体験モジュールの一括ロードを発生させない。非表示の環境の自律演出は停止する。歴史的な別名や共有アクションを壊さない。

## 5. 段階導入案

| 段階 | 作業 | 出口条件 |
| --- | --- | --- |
| DNE-0 | コンセプト・規則・初期所属の承認 | 役割と不変条件、初期タブ集合、例外をレビュー |
| DNE-1 | 手動環境切替と既存12体験の分類 | 昼夜のタブ集合が変わり、全ルート・状態保持・単一panel・lazy loadが維持される |
| DNE-2 | 役割別の外観、切替演出、明暗上書き | VDS-DNE-021〜032および候補JSON。両appearanceの実画面で対比、意味線、材質、文字、操作、停止を確認 |
| DNE-3 | 夜の関係提示の差、共通記事に対する出会い方の差を検証 | 根拠／推定／共在、余韻、原文復帰を検証。個別の物理や意味の無断変更をしない |
| DNE-4 | 新認識行為の試作（断面、水脈、残像、埋火等から選択） | 既存UIと独立した認識行為が成立し、候補の根拠・プライバシー・体験差の証拠を確認 |

DNE-1とDNE-2は小さく戻せる変更とし、未選択の新規タブ、追加のAI API、時刻連動、履歴の永続化、物理モデルの再実装を初期スコープに混ぜない。

## 6. 検証計画（未実施）

Readerの現行手順を使用し、実装後のPRで実測を記録する。

```sh
node --test tests/experience-registry.test.mjs tests/experience-lifecycle.test.mjs
node --test tests/*.test.mjs
node tools/build/sync-experience-markup.mjs --write
node tools/build/check-public-sources.mjs
node tools/build/stage-site.mjs _site
node scripts/smoke-reader-routes.mjs _site
```

Playwright / Chromium等は現行CIの依存環境に従う。実装時にコマンドの存在・前提を再確認する。上記をこの提案で実行したとはみなさない。

| 検査 | 合格条件 |
| --- | --- |
| C01 所属 | day/shared=8、night/shared=5、和集合12。重複登録・孤立したルートがない |
| C02 ナビゲーション | 反対環境の通常タブを表示しない。色以外で現在の環境が分かる。隠したタブへ意図しないフォーカスが移らない |
| C03 互換 | 全12ハッシュ、`#bottle`、保存した`#shidoku/<id>`、未知ハッシュ、Back/Forwardが成立 |
| C04 状態 | sharedの試読、地図の選択等、既存のsuspend/activateで保持する状態が往復後も回復 |
| C05 非同期 | A→B→Aの途中の古いmountやエラーが現れない。常に可視panelとactive状態が一致 |
| C06 runtime | 非選択のモジュールの不要な初回ロードがない。非活性シーンの時計・observer・frameを停止 |
| C07 造形 | 390/768/1440px、昼/夜×明色/暗色上書き、キーボード、タッチ、軽減・停止・全画面で主要操作・原文を読める。候補トークンの標準面と各モチーフの実合成色の対比・意味線・材質を別々に確認する |
| C08 根拠 | 本文、記事ID、実リンクは同一。推定候補と共在の区別、元記事・根拠への復帰が成立 |
| C09 体験差 | 同一公開データ・同一記事起点・同じ滞在時間で比較し、利用者が選べる操作、出会いの発生条件、読後に残る問いの違いを記録 |
| C10 互換と公開 | 現行のstaging、全ルートsmoke、個別sceneの既存テスト、公開データ境界が回帰しない |
| C11 表現の差 | 同じ外観にしても昼の構造と夜の疎性・自律提示の差が残る。夜のdark表示が全体反転や高彩度の発光に依存していない |

C01〜C08/C10/C11の技術適合とC09の認識経験の評価は別の証拠とする。C09では選択記事数や継続時間を単独で成功指標にしない。昼と夜の条件順を入れ替え、同じ課題・起点でも出会い方が異なるか確かめる。効果の有無を仮説から断定しない。

## 7. 未決事項

- 昼の既定入口を地図、夜を雨景とする初期案の確認。sharedを試読のみとするか、追加の共通入口を設けるか。
- 各体験の暗色化の範囲と材質別のマッピング。共通の役割トークン候補は [day-night-proposal.json](../tokens/day-night-proposal.json) に定義済みだが、既存シーンの描画値は画面レビュー前に変更しない。
- 夜の自律的な提示をどの体験へ導入・拡張するか。現行の個別シーン規則を優先する。
- 時刻連動を採用する場合の設定と安全な遷移条件。
- 新規UIの採用順、推定関係のデータと来歴、ローカル履歴の保持・破棄、公開境界。

本提案の変更範囲はDesign Systemの提案文書のみ。Reader本体、公開環境、現行VDS規格版をまだ変更しない。
