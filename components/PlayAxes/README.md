# PlayAxes

遊びの見本。同じ部品（上部・見出し・今日のひと手・セグメント・収支表・主ボタン）を、題材ごとの遊びの組み合わせで並べて組んだもの。

## 使い方 / Usage

部品の外側の要素（多くは `<html>`）に `data-kg1-shape`・`data-kg1-surface`・`data-kg1-select`・`data-kg1-heading`・`data-kg1-display`・`data-kg1-hud`・`data-kg1-density`・`data-kg1-motion` を付ける。中の部品の HTML は変えない。

## 決まり / Rules

- 遊びの軸と選べる値は `play.md`。
- どの組み合わせでも土台の基準（`accessibility.md`）は変わらない。
- 題字の書体を変えても、本文と数字の書体は変えない。
- 新しい値を足すときは `gen/a11y_check.py` に通す。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
