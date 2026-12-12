# 制作を始める

**規格版：0.10.0。ブランド基準版：vivia-v0.4.18。** 人間とAIは、同じ正本から制作条件を選ぶ。会話の記憶やAI製品固有の設定は参照の入口として使い、規格そのものはこのリポジトリの版へ固定する。


<section class="reference-example">
<p class="sample-label">図で理解する · 架空の教材</p>
<h2>この一枚を作るなら、何を指定するか</h2>
<p>下は、既存のstudio HTMLスライドを読むための縮小した静止見本。制作条件と見た目を対応させてからブリーフを書く。</p>
<div class="example-grid"><div class="specimen "><p class="sample-label">仕上がりの構成見本</p><div style="padding:24px;background:#252E39;color:#F1EEE5"><p class="sample-meta" style="color:#B9CBD8">STUDIO / 01</p><p style="font-size:28px;line-height:1.5;font-weight:600">元の記述を残して、<br>表現を組み立てる。</p><div style="border-top:1px solid #B9CBD8;padding-top:16px"><p>入力：N01〜N04のノート</p><p>編集：同じ観点で比べる</p><p>出力：仮説の記録と記事</p></div><p style="font-size:14px;color:#B9CBD8">教材用の架空データ。H01は未確認。</p></div><p class="sample-note">図解の代わりに工程を文で説明した縮小見本。実スライドはリンク先で確認する。</p></div><div class="specimen "><p class="sample-label">見た目を決めた四つの条件</p><p><span class="sample-chip">brand: studio</span><br>青灰色、製図的な整列、部品の組立。</p><p><span class="sample-chip">artifact: slides</span><br>一枚の主題を絞り、ページ順を作る。</p><p><span class="sample-chip">delivery: projection</span><br>投影で読める文字と余白を選ぶ。</p><p><span class="sample-chip">intent: transform</span><br>入力・編集・出力と、保持する意味を示す。</p></div></div><p><a href="../examples/03-studio-slides/index.html">実際の5枚のスライドを開く</a> · <a href="visual-guide.md">図で学ぶ入口へ</a></p>
<p class="example-reading">ブランドが色と造形、媒体が構成、出力先が読みやすさの条件、intentが伝える関係を決める。studioを選んだだけではスライドにはならず、transformを選んだだけでは内容の正しさは保証されない。</p>
</section>

## 1. 制作条件を決める

| 条件 | 選択肢 | 決める内容 |
| --- | --- | --- |
| `brand` | `vivia` / `atlas` / `play` / `studio` | どのブランドの人格と資産で伝えるか |
| `artifact` | `website` / `ui` / `article` / `document` / `slides` / `brand-asset` / `figure` | 何を制作するか |
| `delivery` | `browser` / `chat` / `projection` / `print` | どこで読む・使うか |
| `intent` | `observe` / `connect` / `contrast` / `layer` / `transform` / `expand` | 読者・利用者にどの認識の操作を促すか |
| `motion` | `standard` / `reduced` / `static` | 動きの程度。省略時は`reduced` |

たとえば「studio.の投影用スライドで、断片から表現への変化を伝える」は、`studio` / `slides` / `projection` / `transform`。ブランド名から媒体を推測しない。許可された成果物・出力先・形式の組合せは[ルーティング定義](../schema/routing.json)で確認する。

`print`と`chat`では動きを静止へ解決する。本文・表紙に説明図が含まれる場合も`contains_figure: true`を指定する。写真、UIカード、採用済みロゴだけを理由にFIG規格を適用しない。

## 2. ブリーフを保存する

次を`brief.json`として保存する。JSON/YAMLの形式、任意項目、制約は[ブリーフ仕様](../schema/README.md)を参照する。

```json
{
  "version": "0.10.0",
  "brand_baseline": "vivia-v0.4.18",
  "brand": "studio",
  "artifact": "slides",
  "delivery": "projection",
  "intent": "transform",
  "title": "観測から接続へ、接続から表現へ",
  "audience": "ノートを共有可能な知識へ編集する人",
  "goal": "観測・接続・表現の各段階で何を確かめるか判断できる",
  "motion": "reduced",
  "contains_figure": true,
  "figure_spec": "fig-design-system@0.1.0",
  "outputs": ["html"],
  "identity": {"symbol": "A01", "purpose": "identification"}
}
```

`goal`には「美しくする」だけでなく、読み終えた後に何を判断・実行できるかを書く。個人の非公開ノートなどの元資料を、公開リポジトリの作例へコピーしない。

## 3. 必須参照を解決する

リポジトリのルートで実行する。Python 3.11以上と`requirements.txt`の依存を用いる。環境を分ける場合は、作成した仮想環境のPythonで同じコマンドを実行する。

```bash
python3 -m pip install -r requirements.txt
python3 scripts/design.py validate brief.json --json
python3 scripts/design.py resolve brief.json --output build/context.json
```

`validate`が不適合を返したら、診断の項目を直して再実行する。`resolve`の出力は次のように使う。

| 出力項目 | 制作時の使い方 |
| --- | --- |
| `references` | 各パスの必須文書を読む。SHA-256は参照した内容の特定に使う |
| `tokens` | ブランドと役割に合う値を使う |
| `assets` / `identity` | 採用済みロゴ原本と用途を確認する |
| `motion` | 要求と有効な動作、完成状態を確認する |
| `available_formats` / `selected_formats` | 対応している納品形式を確認する |
| `work` / `review_checklist` | 制作・レビューの確認項目にする |
| `figure` | FIGを含む場合の固定版、既存プロファイル、CLIを確認する |
| `unsupported_automation` | この版が自動生成・保証しない範囲を確認する |

このコマンドが返すのは制作条件と参照である。文章・UI・スライドを完成させたり、事実や見た目を合格判定したりはしない。

## 4. 人間・AIの入口を揃える

人間は[現在有効な仕様](../governance/current-spec.md)、[視覚表現辞典](visual-dictionary.md)、該当ブランド・媒体を順に読む。AIには[AGENTS.md](../AGENTS.md)と解決結果を渡す。ツールやリポジトリへの接続がないAIには、必要な正本文書を添付する。URLを示しただけで、そのAIが内容を読んだとは判断しない。

依頼例：

```text
vivia Design System 0.10.0、ブランド基準版vivia-v0.4.18を使う。
添付のbrief.jsonと解決結果に従い、referencesの必須文書を読んで制作する。
共通題材は「観測→接続→表現」。教材用の例と実測値を区別する。
ブランド、媒体、出力先を混同せず、ロゴは採用済みSVGを使う。
編集可能なソース、完成物、参照版、実施した検証と未実施項目を返す。
```

制作途中で目的や媒体が変わったらブリーフを更新して再解決する。会話にだけ変更を残さない。既に認められた制作を、参照ルールの存在だけを理由に再確認しない。

## 5. 作例から制作し、出力を確認する

[作例一覧](../examples/index.md)は「観測→接続→表現」を、atlas.のUI、play.の記事、studio.のHTMLスライド、vivia.の表紙、FIGへ展開する。色やロゴの配置だけでなく、同じ内容を媒体の目的に応じてどう組み替えるかを比較する。

規格・トークン・資産・作例の正本を変更したら、ルートから生成物を更新する。

```bash
python3 scripts/build.py --all
python3 -m http.server 8000 --directory site
```

`http://localhost:8000/`で生成サイトを開く。閲覧用HTML、トークンCSS、配布物を直接修正せず、元の文書・JSON・作例を修正する。公開する場合は参照したコミットまたはタグを記録する。

最終確認は[検証手順と記録](verification.md)に沿って行う。構造検査、原本照合、操作確認、画面・印刷確認を分けて記録し、実施していない項目は未実施とする。

**参照**：[版管理](../governance/versioning.md)、[基準版監査](../governance/baseline-audit.md)、[FIG統合](../integrations/fig/README.md)。
