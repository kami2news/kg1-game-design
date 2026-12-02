# PickCard

選択カード。開始画面で立地・シナリオなどの初期条件を選ぶ。

## 使い方 / Usage

`kg1-picks`（`role="radiogroup"`）の中に `kg1-pick`（`role="radio"`、`aria-checked`）。中は `.t1`（名前と特徴）・`.t2`（説明）・`.t3`（段階と `.amt` 初期資金）。

## 決まり / Rules

- 選んだカードは墨の 2 px の枠と面の色。
- 比べる項目（規模・雪・客足）はどのカードでも同じ順に並べる。
- 地域などで小見出し（`kg1-h`）を付けて分ける。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
