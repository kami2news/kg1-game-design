# Viewer

情景の枠。2D の絵（canvas・SVG）や 3D をいちばん大きな場所に出す。

## 使い方 / Usage

`kg1-viewer` の中に `kg1-scene`（または canvas）、`kg1-badge is-l|is-r`、`kg1-scene-msg`、右下の `kg1-tools`（`kg1-overbtn`）。

## 決まり / Rules

- 角丸 10 px。下と四隅を少し暗くして、重ねた文字を読みやすくする（組み込み済み）。
- バッジは明暗で変えず、濃い地に白い文字（G6）。警報などは `.tg`（橙）、補足は `.mu`。
- ひと言は 1 行で、長ければ省略する。
- スマホでは全幅・角丸なしにする。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
