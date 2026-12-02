# NavRail

PC のナビ。画面の大きな切り替え（運営・施設・経営・収支・記録）を左の縦列に並べる。

## 使い方 / Usage

`kg1-nav is-rail` の中に「アイコン＋名前」の button。選んだものに `aria-selected="true"`。

## 決まり / Rules

- 項目は 4〜6 個。
- 選んだ項目は墨で塗る。
- アイコンは `KG1.icon(name)`（20 px・線 1.6）。名前は必ず付ける。
- `KG1.tabs(el)` で上下のキーで移動できる。
- スマホのタブ（TabBar）と同じ中身を持つ。

## 見本 / Preview

`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。
