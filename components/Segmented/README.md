# Segmented

セグメント。少ない選択肢から 1 つを選ぶ切り替え（難易度・速さ・表示）。

## 使い方 / Usage

`kg1-seg` の中に button を並べ、選んだものに `aria-pressed="true"`（または radiogroup の `aria-checked`）。幅いっぱいは `is-wide`。

## 決まり / Rules

- 選択肢は 2〜5 個。それ以上はタブか選択カードにする。
- 選んだものは墨で塗る。
- 数字の選択肢（×1 ×2 ×4）は `kg1-num` で等幅にする。
- 道具 `KG1.seg(el, onChange)` で切り替えられる。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
