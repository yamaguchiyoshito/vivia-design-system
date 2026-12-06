# 改善する

[AGENTS.md](AGENTS.md)と[版管理](governance/versioning.md)を読み、変更する規則・ブランド・媒体・作例を特定します。

1. 問題と期待する使い方を記す。
2. 正本と影響する作例を変更する。資産の置換は原本の由来と用途を確認する。
3. `python scripts/build.py --all`、`python scripts/check.py --site`、`python -m unittest discover -s tests -v`、`python scripts/verify_bundle.py`を実行する。
4. 影響する実表示・操作を確認し、未確認を分けて記録する。
5. CHANGELOGに互換性と移行方法を書く。

単純な表記修正に検証項目を水増ししません。意味の解釈やルール選択が変わる場合、その差を再現する検査を用意します。生成物だけを手修正しません。
