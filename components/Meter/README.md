# Meter

メーター・目盛り。進み具合（`kg1-meter`）、目標の印つきの使用率（`kg1-gauge`）、5 段階の段階（`kg1-pips`）。

## 使い方 / Usage

`kg1-meter` の中に `<i style="width:42%">`。状態は `is-good|is-warn|is-bad`。`kg1-gauge` の `<b>` が目標の印。`kg1-pips` の `<i class="on">`。

## 決まり / Rules

- メーターには何の割合かを必ず文字で添える。
- 満員に近いときは `kg1-gauge` の `<i class="is-full">` で要対応の色にする。
- 段階には `aria-label="5 段階の 4"` を付ける。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
