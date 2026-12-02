# Sheet

シート・モーダル。出来事と選択肢を出す。スマホは下から、700 px 以上は真ん中に出る。

## 使い方 / Usage

`kg1-overlay` の中に `kg1-sheet`（`.eyebrow`・`h2`・`.lead`・`kg1-choices` の `kg1-choice`・`.foot`）。開け閉めは `KG1.sheet(el, true|false, {required})`。

## 決まり / Rules

- 選択肢は「太字の名前＋結果の見込み」。
- 選べない選択肢は消さずに無効にし、理由を書く。
- Esc と背景のタップで閉じる。必ず選ばせるときは `required`。
- 開いている間はフォーカスを中に閉じ込める（道具が行う）。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
