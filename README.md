# KG1 ゲーム用デザイン標準 / KG1 Game Design System

KG1 は、自分が作るゲームの画面をそろえるための標準である。対象は単一 HTML のブラウザゲーム（ゲレンデ支配人など）と、PC 版の 3D 表示（WebGL）の上に重ねる画面表示。

業務アプリ向けの標準 KM1 をゲームに当てはめると、どうしても事務的で落ち着かない画面になる。そこで、遊んでいてうまくいっている「ゲレンデ支配人」（v44〜v61）の画面を分解して、ほかのゲームでも使える形に直したのが KG1 である。KM1 とは互いに頼らない別の標準で、ゲームの画面は KG1、道具やアプリの画面は KM1 で作る。

**位置づけ:** 個人の標準。ライセンスは MIT（`LICENSE`）。

**正本:** GitHub の公開リポジトリ kami2news/kg1-game-design。claude.ai のデザインシステム「KG1」はその写しで、直すときは GitHub を直してから写す。

**見本:** `index.html`（見本の画面。題材と明暗を切り替えられる。診療と通帳は仕組みを見せるための架空の題材）・`catalog.html`（部品カタログ）。GitHub Pages: https://kami2news.github.io/kg1-game-design/

説明は日本語で書く。英語は見出しと部品の名前だけ。

## 土台と遊び / Base and play

ゲームを全部同じ見た目で作ると、どれも同じ道具のように見えて変な感じになる。そこで KG1 は 2 層に分ける。

- **土台**（全ゲーム共通）: アクセシビリティの基準（`accessibility.md`）、色の役割、文字と操作の大きさ、画面の骨組み、言葉と数字の書き方。
- **遊び**（ゲームごとに選ぶ）: 題材の色、形、面の作り、選択の表し方、見出し、題字の書体、情景の上の面、密度、動き（`play.md`）。`<html>` の `data-kg1-*` で切り替え、部品の HTML は変えない。

遊びをどう選んでも土台の基準に通るように作ってあり、`gen/a11y_check.py` で確かめる。

## 土台の軸 / Base axes

**前提はアクセシビリティ。そのうえで「情景が主役」「数字は読みやすく」「色は役割で使う」の 3 つ。** 詳しくは「原則」（`principles.md`）。

## 読む順 / How to read

| 章 | ファイル | 中身 |
|---|---|---|
| 原則 | `principles.md` | 目的・土台と遊びの 2 層・優先の順番・KM1 との分け方 |
| アクセシビリティ基準 | `accessibility.md` | 土台の基準（見える・操作できる・わかる・読み上げ・音）と検査の方法 |
| 遊び | `play.md` | ゲームごとに変えてよい軸と値、題材ごとの組み合わせ、新しい値の足し方 |
| 題材テーマ | `themes.md` | 色の役割（土台）と、題材ごとの色の値（遊び）。新しい題材の作り方 |
| 基礎 | `foundations.md` | 書体・文字の大きさ・余白・角丸・影・操作の大きさ・明暗 |
| 画面の組み立て | `layout.md` | 画面幅ごとの骨組み（スマホ・タブレット・PC 2 列・PC 3 列）、開始画面、シート |
| 3D の画面表示 | `hud3d.md` | PC 版 3D の上に重ねる視点切り替え・案内・すりガラス |
| 部品 | `components/README.md` | 28 部品のカタログ（各部品の `README.md` と `preview.html`） |
| 言葉 | `content.md` | ゲーム内の文体・ボタンの言葉・数字と単位・日付 |
| 動きと音 | `motion-sound.md` | 動きの速さ、動きを減らす設定、効果音と BGM |
| 適用記録 | `adoption.md` | KG1 を当てたゲームと、どこまで移したか（ゲレンデ支配人は第 3 段まで） |
| 決めたこと | `decisions.md` | 判断の記録（G 番号）と、まだ相談したい点 |
| 記録 | `changelog.md` | 変更履歴 |

## すぐ使う / Quick start

単一 HTML のゲームでは、外のファイルを読み込まずに貼り付ける。

1. `tokens.css` と `components/bundle.css` を `<style>` に貼る（必要な部品の分だけでもよい）。
2. `<html lang="ja" data-kg1="gelande">` のように題材を指定し、遊びの属性（`data-kg1-shape` など、`play.md`）を選ぶ。付けなければ標準の値になる。明暗は OS の設定に従う。ゲーム内の設定で固定するときは `data-mode="light"` か `"dark"` を付ける。
3. `<body class="kg1">` にする。
4. 道具が要るときは `components/bundle.js` を `<script>` に貼る（`KG1.tabs`・`KG1.sheet`・`KG1.toast`・`KG1.sfx`・`KG1.icon` など）。
5. 書体は Google Fonts の Zen Kaku Gothic New と Barlow Semi Condensed。読めなくても system の書体で崩れずに動く。

```html
<html lang="ja" data-kg1="gelande">
<head>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&display=swap">
<style>/* tokens.css と components/bundle.css をここに */</style>
</head>
<body class="kg1"> … </body>
```

新しい題材の色を作るときは `themes.md` の手順で `tokens.json` に足し、`python3 gen/build.py` を流す（コントラストの検査に通らないと失敗する）。

## ファイル / Files

| 場所 | 内容 |
|---|---|
| `tokens.json` | トークンの正本（色は題材×明暗の 6 組） |
| `tokens.css` | 生成物（`gen/build.py`）。`data-theme="gelande-light"` 形式と `data-kg1="gelande"` 形式の両方を含む |
| `components/bundle.css` | 部品のスタイル（`kg1-` で始まるクラス） |
| `components/bundle.js` | 小さな道具（React なし） |
| `components/<部品>/` | 各部品の説明 `README.md` と見本 `preview.html` |
| `gen/build.py` | トークンの生成とコントラスト検査。結果は `gen/contrast-report.md` |
| `gen/previews.py` | 部品の見本と `catalog.html` の生成 |
| `gen/a11y_check.py` | 土台の基準の検査（全題材 × 明暗 × 画面幅 × 遊びの値）。結果は `gen/a11y-report.md` |
| `gen/a11y_game.py` | KG1 を当てたゲーム本体の検査（開始画面・本編・全タブ × 明暗 × 画面幅） |
| `gen/css_prune.py` | 上書きで効かなくなった CSS の宣言を取り除く |
| `gen/play_bridge.py` | ゲームの CSS を遊びの変数に通す |
| `gen/style_snapshot.py` | CSS を変える前後で、計算後のスタイルを比べる |
| `gen/units.py` | 数と単位の間の空白を直す・調べる（`python3 gen/units.py --check <ファイル>`） |
| `index.html` | 見本の画面（GitHub Pages のトップ） |
| `catalog.html` | 部品カタログ |
