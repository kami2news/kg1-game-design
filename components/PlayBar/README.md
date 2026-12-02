# PlayBar

再生の帯。時間の進め方（再生・一時停止・速さ・いまの日付）を、情景の下の縁に重ねて置く。

## 使い方 / Usage

`kg1-play` の中に `kg1-btn is-primary`・`kg1-seg`・`kg1-date`。

## 決まり / Rules

- 情景の下の縁にまたがせる（`kg1-controls` が上に 34 px 引き上げる）。
- すりガラス `hud-surface` と影 `shadow-float`。
- 開業前など時間が進まないときは、帯の代わりに開始の大ボタン（`kg1-btn is-cta`）を同じ場所に置く。
- スマホでは高さ 36 px まで小さくしてよい（G7）。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
