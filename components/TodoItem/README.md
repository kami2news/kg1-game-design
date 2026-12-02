# TodoItem

今日のひと手。その日にやるべきことを、要対応の印とボタンの組で並べる。

## 使い方 / Usage

`kg1-todo` の中に `.td`（`span` の文と `kg1-btn`）。済んだものは `is-done`。

## 決まり / Rules

- 左の 4 px の印が要対応の目印（KG1 で左に色の線を引くのはここだけ）。
- いちばん急ぐ 1 件だけボタンを `is-sig` にする。
- 3 件まで。多いときは記録に回す。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
