// Generated from story.json. Edit the JSON, then run scripts/build_examples.py.
'use strict';
window.VIVIA_STORY = {
  "id": "notes-to-expression",
  "version": "1.0.0",
  "title": "断片のあいだに、問いを置く",
  "status": "fictional-teaching-material",
  "disclosure": "教材用に作成した架空のノートです。実際の観察・利用者データ・効果測定を含みません。",
  "question": "離れたノートを、何を比べるかという問いで結び直せるか。",
  "notes": [
    {
      "id": "N01",
      "title": "街路樹の影",
      "kind": "架空の観察記録",
      "domain": "日常",
      "text": "同じ道でも、朝と夕方では木の影が異なる形に見える。",
      "lens": "時刻と光の向き",
      "retained": "同じ道と木",
      "background": "ほかの時刻の見え方",
      "tags": [
        "光",
        "視点"
      ],
      "reflection": "対象を固定し、観察する条件を変えて比べる。"
    },
    {
      "id": "N02",
      "title": "地図の縮尺",
      "kind": "教材用の解釈",
      "domain": "道具",
      "text": "同じ街も、歩くための地図と路線図では残す情報が違う。",
      "lens": "移動の目的",
      "retained": "同じ街",
      "background": "その目的に使わない情報",
      "tags": [
        "選択",
        "視点"
      ],
      "reflection": "どの情報を残すかを、使う目的から考える。"
    },
    {
      "id": "N03",
      "title": "舞台の照明",
      "kind": "架空の観察記録",
      "domain": "表現",
      "text": "照らす場所を変えると、同じ場面でも注目する場所が変わる。",
      "lens": "照明を向ける場所",
      "retained": "同じ場面",
      "background": "暗がりに残る部分",
      "tags": [
        "光",
        "選択"
      ],
      "reflection": "何を前景にし、何を背景にするかを選ぶ。"
    },
    {
      "id": "N04",
      "title": "比較のための問い",
      "kind": "編集メモ",
      "domain": "思考",
      "text": "何を見るかを選ぶ操作は、どこで共通しているだろう。",
      "lens": "比べる観点",
      "retained": "各ノートの元の記述",
      "background": "今回の比較軸に含めない差異",
      "tags": [
        "比較",
        "視点"
      ],
      "reflection": "似ている点と残る違いを、同じ欄で記述する。"
    }
  ],
  "relations": [
    {
      "source": "N01",
      "target": "N03",
      "type": "association",
      "label": "光の向きで比べる"
    },
    {
      "source": "N02",
      "target": "N03",
      "type": "association",
      "label": "残す情報で比べる"
    },
    {
      "source": "N04",
      "target": "N01",
      "type": "association",
      "label": "比較の問いを置く"
    },
    {
      "source": "N04",
      "target": "N02",
      "type": "association",
      "label": "比較の問いを置く"
    }
  ],
  "hypothesis": {
    "id": "H01",
    "label": "注目する軸の変更",
    "text": "対象そのものを変えず、注目する軸を変えると、別の関係に気づけるかもしれない。",
    "status": "unverified",
    "basis": [
      "N01",
      "N02",
      "N03",
      "N04"
    ],
    "limitation": "共通点を見つけたという編集上の仮説であり、異なる現象が同じ仕組みで起きると証明したものではない。"
  },
  "principles": [
    {
      "id": "P01",
      "text": "元の記述を残す。"
    },
    {
      "id": "P02",
      "text": "同じ観点で共通点と相違点を記す。"
    },
    {
      "id": "P03",
      "text": "新しく置いた関係を、接続仮説として区別する。"
    },
    {
      "id": "P04",
      "text": "読む人に合わせて表現を組み立て、出どころへ戻れるようにする。"
    }
  ]
};
