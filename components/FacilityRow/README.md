# FacilityRow

施設の行。建てる・増強する物を「記章・名前と段階・効果・費用つきのボタン」で並べる。

## 使い方 / Usage

`kg1-fac` の中に `.bd`（1 文字の記章）、`.nm`（名前・`.lv`・`kg1-pips`）、`.ef`（効果、値は `b`）、`.buy`（ボタンと `small` の費用）。

## 決まり / Rules

- 記章は施設を表す漢字 1 文字（索・灯・薬）。
- 費用はボタンの下に必ず出す。
- おすすめの 1 つだけ `is-primary`。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
