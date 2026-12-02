# Button

ボタン。押すと何かが起こる操作に使う。

## 使い方 / Usage

`kg1-btn` に、墨で塗る `is-primary`、要対応の `is-sig`、枠なしの `is-quiet`、全幅の `is-wide`、開始の大ボタン `is-cta` を足す。

## 決まり / Rules

- 1 つの塊に主ボタン（`is-primary`）は 1 つ。
- `is-sig` と `is-cta` は 1 画面に 1 か所（今日やること・開幕する）。
- 押せないときは `disabled` にし、理由を文字で書く（「資金が足りない」）。
- 言葉は動詞で、結果がわかるように（`content.md`）。
- 高さは PC 40 px、指で操作する端末では自動で 44 px。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
