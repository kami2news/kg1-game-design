# 部品 / Components

KG1 の部品は 28 個。スタイルは `bundle.css`、道具は `bundle.js`（`window.KG1`）。まとめて見るときは `../catalog.html`。

## 遊び / Play

| 部品 | 中身 |
|---|---|
| [PlayAxes](PlayAxes/README.md) | 遊びの見本。同じ部品（上部・見出し・今日のひと手・セグメント・収支表・主ボタン）を、題材ごとの遊びの組み合わせで並べて組んだもの。 |

## 操作 / Actions

| 部品 | 中身 |
|---|---|
| [Button](Button/README.md) | ボタン。押すと何かが起こる操作に使う。 |
| [Segmented](Segmented/README.md) | セグメント。少ない選択肢から 1 つを選ぶ切り替え（難易度・速さ・表示）。 |
| [PlayBar](PlayBar/README.md) | 再生の帯。時間の進め方（再生・一時停止・速さ・いまの日付）を、情景の下の縁に重ねて置く。 |

## 移動 / Navigation

| 部品 | 中身 |
|---|---|
| [NavRail](NavRail/README.md) | PC のナビ。画面の大きな切り替え（運営・施設・経営・収支・記録）を左の縦列に並べる。 |
| [TabBar](TabBar/README.md) | スマホのタブ。NavRail と同じ中身を画面の下に並べる。 |
| [Tabs](Tabs/README.md) | タブとサブタブ。操作パネルの中を分ける。 |

## 上部 / Header

| 部品 | 中身 |
|---|---|
| [TitleBar](TitleBar/README.md) | 上部の 1 行。記章・名前・状況・メニュー。 |
| [StatStrip](StatStrip/README.md) | 指標帯。いつも見ていたい数字を、枠のない 1 本の帯に並べる。 |
| [CategoryLegend](CategoryLegend/README.md) | 分類の凡例。題材の分類 3 つを、色と形（● ■ ◆）の組で示す。 |

## 情景 / Scene

| 部品 | 中身 |
|---|---|
| [Viewer](Viewer/README.md) | 情景の枠。2D の絵（canvas・SVG）や 3D をいちばん大きな場所に出す。 |
| [HUD3D](HUD3D/README.md) | 3D の画面表示。PC 版 3D の上に重ねる視点の切り替え・操作の案内・すりガラスの情報。 |

## 数字 / Data

| 部品 | 中身 |
|---|---|
| [KpiCard](KpiCard/README.md) | 指標カード。いま見るべき指標を 4 つまで、枠のあるカードで出す。 |
| [Meter](Meter/README.md) | メーター・目盛り。進み具合（`kg1-meter`）、目標の印つきの使用率（`kg1-gauge`）、5 段階の段階（`kg1-pips`）。 |
| [Chip](Chip/README.md) | チップ。天気や条件などの小さな値の札。 |
| [KeyValue](KeyValue/README.md) | キーと値。ラベルと値の組を格子に並べる。 |
| [Ledger](Ledger/README.md) | 収支表。お金や量の表を台帳として並べる。 |
| [Chart](Chart/README.md) | 簡易グラフ。日々の推移を SVG の棒と線で出す。 |
| [Log](Log/README.md) | 記録。日付つきの出来事を新しい順に並べる。 |

## パネル / Panel

| 部品 | 中身 |
|---|---|
| [SectionHeading](SectionHeading/README.md) | 区切りの小見出しと台帳の行。枠のカードの代わりに、見出しと罫線で内容を区切る。 |
| [TodoItem](TodoItem/README.md) | 今日のひと手。その日にやるべきことを、要対応の印とボタンの組で並べる。 |
| [SliderRow](SliderRow/README.md) | 値の調整。価格や量などを「名前・いまの値・スライダー・影響の説明」の 1 組で変える。 |
| [FacilityRow](FacilityRow/README.md) | 施設の行。建てる・増強する物を「記章・名前と段階・効果・費用つきのボタン」で並べる。 |

## 対話 / Dialogs

| 部品 | 中身 |
|---|---|
| [Sheet](Sheet/README.md) | シート・モーダル。出来事と選択肢を出す。スマホは下から、700 px 以上は真ん中に出る。 |
| [Toast](Toast/README.md) | トースト。決めたことの結果などを短く知らせ、自動で消える。 |

## 開始 / Start

| 部品 | 中身 |
|---|---|
| [Field](Field/README.md) | 入力欄。施設やプレイヤーの名前などを入れる。 |
| [PickCard](PickCard/README.md) | 選択カード。開始画面で立地・シナリオなどの初期条件を選ぶ。 |
| [StartScreen](StartScreen/README.md) | 開始画面。題名・説明・選んだ条件のまとめ・始めるボタン。 |

## 道具 / bundle.js

| 名前 | 働き |
|---|---|
| `KG1.icon(name, label?)` | 20 px の線のアイコンの SVG を返す。名前は `KG1.icons` |
| `KG1.setMode(mode, key?)` / `KG1.loadMode(key?)` | 明暗を auto・light・dark に切り替え、保存する |
| `KG1.tabs(el, onChange?)` | タブ・ナビのキー操作と選択の状態 |
| `KG1.seg(el, onChange?)` | セグメントの切り替え |
| `KG1.sheet(el, open, {required}?)` | シートの開け閉め、Esc、フォーカスの閉じ込め |
| `KG1.toast(text, ms?)` | トースト |
| `KG1.sfx(name)` ・ `KG1.sfx(true)` で入、`false` で切 | 合成の効果音、入切 |
| `KG1.reducedMotion()` | 動きを減らす設定かどうか |
