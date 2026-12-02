# Ledger

収支表。お金や量の表を台帳として並べる。

## 使い方 / Usage

`table.kg1-ledger`。合計の行に `is-total`、内訳の行に `is-sub`、増減の値に `is-pos|is-neg`。

## 決まり / Rules

- 数字の列は右寄せ・等幅。
- 見出しの下と合計の上に墨の線。
- 単位は表の題（caption）に書き、セルには書かない（12 月の収支（万円））。
- 負の数は「−」を付ける。色だけにしない。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
