# Tabs

タブとサブタブ。操作パネルの中を分ける。

## 使い方 / Usage

`kg1-tabs`（選んだものに `accent` の下線）と、その下の `kg1-subtabs`（選んだものに墨の下線）。

## 決まり / Rules

- タブは 2〜5 個。増えたらサブタブで分ける。
- 横に収まらないときは横に動かせる（スクロールバーは隠す）。
- `role="tablist"` / `role="tab"`、`KG1.tabs(el, onChange)` で左右のキーに対応。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
