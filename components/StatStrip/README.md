# StatStrip

指標帯。いつも見ていたい数字を、枠のない 1 本の帯に並べる。

## 使い方 / Usage

`kg1-stats` の中に `kg1-tile`（`.k` ラベル・`.v` 値・`.d` 前回差）。いちばん大事な 1 つの値に `is-hero`。

## 決まり / Rules

- 4〜5 個まで。
- 帯の上は墨の 2 px、下は `line` の 1 px。
- 前回差は `is-up`（good）/`is-dn`（bad）に、比べた相手を括弧で添える。
- スマホでは情景の上で横に並ぶ札になり、前回差は隠す。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
