# 遊び / Play

遊びは、ゲームごとに変えてよい見た目の層である。部品の HTML は同じまま、`<html>` に付ける属性で切り替える。

```html
<html lang="ja" data-kg1="gelande"
      data-kg1-shape="soft" data-kg1-surface="ledger" data-kg1-select="ink"
      data-kg1-heading="rule" data-kg1-display="gothic" data-kg1-hud="glass"
      data-kg1-density="cozy" data-kg1-motion="calm">
```

属性を付けなければ、それぞれ標準の値になる。見本の画面（`index.html`）の「遊びを変える」で、全部の組み合わせを試せる。

## 遊びの軸 / Play axes

| 軸 | 属性 | 値 | 変わるもの |
|---|---|---|---|
| 色 | `data-kg1` | 題材ごと（`themes.md`） | 色の役割の値 |
| 形 | `data-kg1-shape` | `sharp`・`soft`（標準）・`round` | ボタン・カード・情景の枠・シート・浮かべる帯の角丸 |
| 面 | `data-kg1-surface` | `ledger`（標準）・`card`・`paper` | 行・今日のひと手・施設・表・指標帯の載せ方 |
| 選択 | `data-kg1-select` | `ink`（標準）・`accent`・`outline` | セグメント・ナビ・視点の選んだ項目、主ボタンの塗り |
| 見出し | `data-kg1-heading` | `rule`（標準）・`band`・`large`・`stamp` | 区切りの小見出し |
| 題字 | `data-kg1-display` | `gothic`（標準）・`maru`・`mincho`・`pixel` | 題名・シートの見出し・名前・記章・大きな見出し |
| 情景の上 | `data-kg1-hud` | `glass`（標準）・`solid` | 再生の帯・視点・ひと言などの面 |
| 密度 | `data-kg1-density` | `cozy`（標準）・`compact` | 行の上下の余白 |
| 動き | `data-kg1-motion` | `calm`（標準）・`lively` | 押したときの動き・トーストの出方 |

### 形 / shape

| 値 | 操作 | カード | 情景 | 浮かべる帯 | 合う題材 |
|---|---|---|---|---|---|
| `sharp` | 2 px | 3 px | 4 px | 4 px | 帳面・書類・機械・鉄道 |
| `soft` | 4 px | 6 px | 10 px | 丸い錠剤 | 案内板・地図・経営 |
| `round` | 10 px | 14 px | 18 px | 丸い錠剤 | 病院・子ども向け・生き物 |

### 面 / surface

- `ledger`（台帳）: 枠を使わず、罫線で区切る。数字の多い経営ゲーム向け。
- `card`（カード）: 1 件ずつ面に載せる。項目が少なく、1 つずつ判断するゲーム向け。
- `paper`（帳面）: 点線で区切り、合計と見出しに二重線。お金や記録を扱うゲーム向け。

### 選択 / select

- `ink`: 墨で塗る。どの題材でもいちばん強く目立つ。
- `accent`: 操作色で塗る。題材の色を前に出したいとき。主ボタンも操作色になる。
- `outline`: 面の上に 2 px の墨の枠と太字。紙の上に印を付けたような見た目。主ボタンは墨のまま。

どれも色の変化に加えて形の変化（塗り・枠・太字）があるので、色が見分けにくくても選んだ項目がわかる（基準 V3）。

### 見出し / heading

- `rule`: 小さな灰色の太字と墨の下線。情報の始まりを静かに示す。
- `band`: 墨の帯に地の色の文字。区切りを強く見せたいとき。
- `large`: 題字の書体で大きく、線なし。ゆったりした画面に。
- `stamp`: 操作色の丸印と題字の書体。帳面・記録の題材に。

### 題字 / display

| 値 | 書体 | 合う題材 |
|---|---|---|
| `gothic` | Zen Kaku Gothic New | 標準。案内板・経営 |
| `maru` | Zen Maru Gothic | 病院・暮らし・やさしい題材 |
| `mincho` | Shippori Mincho B1 | 帳面・歴史・和の題材 |
| `pixel` | DotGothic16 | レトロ・ドット絵の題材 |

題字の書体は 18 px 以上の文字にだけ使う（基準 V7）。本文（Zen Kaku Gothic New）と数字（Barlow Semi Condensed）は土台なので変えない。使う書体だけを Google Fonts から読み込む。

## 題材ごとの組み合わせ / Recipes

| | ゲレンデ | 診療（見本） | 通帳（見本） |
|---|---|---|---|
| 形 | soft | round | sharp |
| 面 | ledger | card | paper |
| 選択 | ink | accent | outline |
| 見出し | rule | large | stamp |
| 題字 | gothic | maru | mincho |
| 情景の上 | glass | solid | solid |
| 密度 | cozy | cozy | compact |
| 動き | calm | calm | calm |

診療と通帳は、仕組みを見せるための架空の題材（G13）。

## 組み合わせの決め方 / Choosing

1. 題材の「現物」を思い浮かべる。スキー場の案内板、病院の案内表示、通帳の紙面など。
2. 現物の角・線・紙の感じから、形と面を選ぶ。
3. 現物の文字の感じから、題字を選ぶ。迷ったら `gothic`。
4. 選択と見出しは、面との相性で選ぶ（台帳なら `ink`・`rule`、カードなら `accent`・`large`、帳面なら `outline`・`stamp` が合いやすい）。
5. 3D や動きの多い情景なら、情景の上は `solid` にすると読みやすい。
6. 決めた組み合わせは、そのゲームの README に書いておく。

## 新しい値を足す / Adding a value

遊びの値は増やしてよい。足すときは次の手順にする。

1. `components/bundle.css` の「遊びの変数」か「遊び：面と見出し」の欄に、属性の値として書く。部品のルールは直接書き換えない。
2. 土台の変数（色の役割・文字の大きさ・操作の高さ）は変えない。
3. `index.html` の「遊びを変える」に値を足し、`python3 gen/a11y_check.py` を通す。
4. `decisions.md` に記録する。
