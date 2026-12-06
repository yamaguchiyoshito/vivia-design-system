# AIへ導入する

規格の正本は共通です。各AIが実際に参照した版を記録します。GitHubへ置いただけで自動読込されるとは仮定しません。

| 環境 | 導入方法 |
| --- | --- |
| ChatGPT | design-create / design-review Skill、または参照Markdownを添付し適用版を指定 |
| Claude Code | プロジェクトの `.claude/skills/` に展開。共通入口はCLAUDE.mdから参照 |
| Codex | プロジェクトの `.agents/skills/` に展開し、AGENTS.mdから共通規格を案内 |
| GitHub Copilot | 対応環境の `.github/skills/` に展開し、Copilot指示から共通規格を案内 |
| その他のLLM / API | 参照Markdownとユーザーの制作依頼を入力し、必要なブランド・媒体規則を選択 |

製品のSkill読込機能が使えない場合は、[AGENTS.md](../AGENTS.md)と必要な規格を明示して読み込ませます。使用できないCLIや画像確認を実行済みと報告させません。

## 配布物

[バージョン別Release](https://github.com/yamaguchiyoshito/vivia-design-system/releases)には参照Markdown、生成CSS、design-create / design-reviewのZIP、manifestとSHA256SUMSを置きます。リポジトリからは以下で生成・導入できます。

```bash
python scripts/build.py --all
python scripts/install_skill.py --skill design-create --target /path/to/project/.claude/skills
python scripts/install_skill.py --skill design-review --target /path/to/project/.claude/skills
```

既存の同名Skillは上書きしません。更新前に適用版・変更内容を確認してください。

## 参照を確認する

導入後に『規格版、ブランド基準版、ロゴ原本、FIGとUIの囲いの意味の違いを説明して』と指示し、回答を実ファイルと照合します。自己申告だけで参照成功を判定しません。必要な作業では `resolve` の参照一覧も確認します。

## 制作依頼の例

```text
design-createを使い、play.の記事をブラウザ向けに作成する。
比較を通じて読者が新しい関係に気づく構成にする。
vivia-v0.4.18をブランド基準とし、図解にはFIG 0.1.0を適用する。
編集できるソース、表示用成果物、適用版、確認結果を渡す。
```

## 製品別の参照資料

対応方式の背景と確認日は[既存FIGの互換性資料](https://github.com/yamaguchiyoshito/fig-design-system/blob/v0.1.0/docs/compatibility.md)を参照してください。複数製品の実機比較は本リリースの検証結果に含めません。
