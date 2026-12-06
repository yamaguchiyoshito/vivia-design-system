# FIG / 元の記述を保ち、表現をつくる

[SVG](figure.svg) · [関係表](figure.table.md) · [FIG-IR正本](example.fig.json) · [制作ブリーフ](brief.json)

**教材用に定義した制作モデル。実際の観察や効果の実証を表す図ではない。** 既存のFIG Design System v0.1.0に従い、ノート・活動・仮説の記録・記事を分ける。

![元のノートを比較と編集の活動へ入力し、仮説の記録と記事を生成する制作モデル](figure.svg)

## 共通ストーリーとの対応

| FIGの要素 | 型・意味 | ストーリーとの対応 |
| --- | --- | --- |
| 元のノート | `artifact` | [story.json](../story.json)のN01〜N04。P01に従って保持する |
| 比較し関係を記す | `activity` | P02〜P04。比較と編集を一つの活動として抽象化 |
| 接続仮説の記録 | `artifact` | H01を記録した成果物。仮説の内容は未確認 |
| 読む人に伝える記事 | `artifact` | [play記事](../02-play-article/index.html)。読み手に合わせた表現 |
| 原文を入力 | `input` | 元のノートを活動へ渡す |
| 仮説を記録・記事を生成 | `produces` | 活動から新しい成果物をつくる |

図全体の`definition / not_applicable`は、この制作モデルを定義したという位置付けである。H01の内容が正しいという主張に変更しない。矢印は成果物と活動の役割を表す。因果の証明、所要時間、効果量を表さない。入力元を上書きする操作も含めない。

## 生成と検査

```bash
python3 integrations/fig/vendor/scripts/fig.py validate examples/05-figure/example.fig.json
python3 integrations/fig/vendor/scripts/fig.py render examples/05-figure/example.fig.json --format svg --output examples/05-figure/figure.svg
python3 integrations/fig/vendor/scripts/fig.py render examples/05-figure/example.fig.json --format table --output examples/05-figure/figure.table.md
```

同じ処理は`python3 scripts/build_examples.py`でも実行する。[固定版連携](../../integrations/fig/README.md)のvendorを使い、既存FIGのスキーマ・CLI・プロファイルを変更しない。本例は`default`プロファイルを明示する。記事内では白い図領域へ置き、playの雰囲気表現から切り分ける。

FIG検査で確かめるのはスキーマ、型、参照、関係の整合性である。仮説の真偽は検査しない。狭い画面では図をスクロールして読み、[関係表](figure.table.md)と代替説明からも同じ内容へアクセスできる。生成画像の文字・線・ラベルを確認した実施範囲は[検証記録](../../docs/verification.md)にまとめる。
