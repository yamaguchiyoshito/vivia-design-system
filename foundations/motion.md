# モーションの現行規則

**規格版：0.2.0。基準版：vivia-v0.4.18。** この文書は現在有効な条件を示す。旧仕様と採用理由は[決定履歴](../governance/decisions.md)へ分離する。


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
