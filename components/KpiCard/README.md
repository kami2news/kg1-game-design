# KpiCard

指標カード。いま見るべき指標を 4 つまで、枠のあるカードで出す。

## 使い方 / Usage

`kg1-kpis`（4 列は `is-4`）の中に `kg1-kpi`（`.kl` ラベル・`.kv` 値と `small` の単位・`.ks` 補足）。悪い値は `is-neg`。小さな推移 `kg1-spark`、使用率 `kg1-gauge`。

## 決まり / Rules

- 枠のあるカードはこの部品だけ。ほかの数字は台帳で並べる。
- 単位は `small` で小さく、値と詰めて書く。
- 赤字などは `is-neg` で `bad` の色にし、補足に ▼ と言葉を書く。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
