# Chart

簡易グラフ。日々の推移を SVG の棒と線で出す。

## 使い方 / Usage

`svg.kg1-chart` の中で、目盛りの線 `.ax`、0 の線 `.zero`、棒 `.bar`（負は `is-neg`）、線 `.ln`（2 本目は `is-2` で破線）、面 `.ar`、いまの点 `.mk`。凡例は `kg1-chart-legend`。

## 決まり / Rules

- 線は 2 本まで。2 本目は色だけでなく破線にする。
- いまの値に要対応の色の点を 1 つ。
- `role="img"` と `aria-label` に何のグラフかを書く。
- 幅は 640 px まで（大きくしすぎない）。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
