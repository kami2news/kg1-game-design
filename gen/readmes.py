#!/usr/bin/env python3
"""部品の説明（components/<部品>/README.md）と部品カタログ（components/README.md）を書き出す。説明の正本はこのファイル。"""
import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
R = {
"PlayAxes": ("遊びの見本。同じ部品（上部・見出し・今日のひと手・セグメント・収支表・主ボタン）を、題材ごとの遊びの組み合わせで並べて組んだもの。", "部品の外側の要素（多くは `<html>`）に `data-kg1-shape`・`data-kg1-surface`・`data-kg1-select`・`data-kg1-heading`・`data-kg1-display`・`data-kg1-hud`・`data-kg1-density`・`data-kg1-motion` を付ける。中の部品の HTML は変えない。",
 ["遊びの軸と選べる値は `play.md`。", "どの組み合わせでも土台の基準（`accessibility.md`）は変わらない。", "題字の書体を変えても、本文と数字の書体は変えない。", "新しい値を足すときは `gen/a11y_check.py` に通す。"]),
"Button": ("ボタン。押すと何かが起こる操作に使う。", "`kg1-btn` に、墨で塗る `is-primary`、要対応の `is-sig`、枠なしの `is-quiet`、全幅の `is-wide`、開始の大ボタン `is-cta` を足す。",
 ["1 つの塊に主ボタン（`is-primary`）は 1 つ。", "`is-sig` と `is-cta` は 1 画面に 1 か所（今日やること・開幕する）。", "押せないときは `disabled` にし、理由を文字で書く（「資金が足りない」）。", "言葉は動詞で、結果がわかるように（`content.md`）。", "高さは PC 40px、指で操作する端末では自動で 44px。"]),
"Segmented": ("セグメント。少ない選択肢から 1 つを選ぶ切り替え（難易度・速さ・表示）。", "`kg1-seg` の中に button を並べ、選んだものに `aria-pressed=\"true\"`（または radiogroup の `aria-checked`）。幅いっぱいは `is-wide`。",
 ["選択肢は 2〜5 個。それ以上はタブか選択カードにする。", "選んだものは墨で塗る。", "数字の選択肢（×1 ×2 ×4）は `kg1-num` で等幅にする。", "道具 `KG1.seg(el, onChange)` で切り替えられる。"]),
"PlayBar": ("再生の帯。時間の進め方（再生・一時停止・速さ・いまの日付）を、情景の下の縁に重ねて置く。", "`kg1-play` の中に `kg1-btn is-primary`・`kg1-seg`・`kg1-date`。",
 ["情景の下の縁にまたがせる（`kg1-controls` が上に 34px 引き上げる）。", "すりガラス `hud-surface` と影 `shadow-float`。", "開業前など時間が進まないときは、帯の代わりに開始の大ボタン（`kg1-btn is-cta`）を同じ場所に置く。", "スマホでは高さ 36px まで小さくしてよい（G7）。"]),
"NavRail": ("PC のナビ。画面の大きな切り替え（運営・施設・経営・収支・記録）を左の縦列に並べる。", "`kg1-nav is-rail` の中に「アイコン＋名前」の button。選んだものに `aria-selected=\"true\"`。",
 ["項目は 4〜6 個。", "選んだ項目は墨で塗る。", "アイコンは `KG1.icon(name)`（20px・線 1.6）。名前は必ず付ける。", "`KG1.tabs(el)` で上下のキーで移動できる。", "スマホのタブ（TabBar）と同じ中身を持つ。"]),
"TabBar": ("スマホのタブ。NavRail と同じ中身を画面の下に並べる。", "`kg1-nav is-bar`。選んだ項目の上に `accent` の 2px の線。",
 ["高さ 54px、名前は 11.5px。", "下の安全な領域（ホームバー）の分をあける（組み込み済み）。", "919px 以下で出し、920px 以上では隠す。"]),
"Tabs": ("タブとサブタブ。操作パネルの中を分ける。", "`kg1-tabs`（選んだものに `accent` の下線）と、その下の `kg1-subtabs`（選んだものに墨の下線）。",
 ["タブは 2〜5 個。増えたらサブタブで分ける。", "横に収まらないときは横に動かせる（スクロールバーは隠す）。", "`role=\"tablist\"` / `role=\"tab\"`、`KG1.tabs(el, onChange)` で左右のキーに対応。"]),
"TitleBar": ("上部の 1 行。記章・名前・状況・メニュー。", "`kg1-titlebar` の中に `kg1-mark`（1 文字の記章）、`kg1-names`（`kg1-name` と `kg1-sub`）、メニューの `kg1-btn`。",
 ["記章は題材を表す漢字 1 文字（雪・診・通）。", "状況は `kg1-vs` の細い縦線で区切る（第1期｜ローカルゲレンデ｜長野・北信）。", "名前が長いときは 1 行で省略する。", "スマホでは情景の上に重ね、白い文字にする。"]),
"StatStrip": ("指標帯。いつも見ていたい数字を、枠のない 1 本の帯に並べる。", "`kg1-stats` の中に `kg1-tile`（`.k` ラベル・`.v` 値・`.d` 前回差）。いちばん大事な 1 つの値に `is-hero`。",
 ["4〜5 個まで。", "帯の上は墨の 2px、下は `line` の 1px。", "前回差は `is-up`（good）/`is-dn`（bad）に、比べた相手を括弧で添える。", "スマホでは情景の上で横に並ぶ札になり、前回差は隠す。"]),
"CategoryLegend": ("分類の凡例。題材の分類 3 つを、色と形（● ■ ◆）の組で示す。", "`kg1-legend` の中に `.lb`（見出し）と `kg1-cat c1|c2|c3`。",
 ["色だけで分けない。形の印は CSS が付ける。", "凡例の色と、情景・3D の中の色をそろえる。"]),
"Viewer": ("情景の枠。2D の絵（canvas・SVG）や 3D をいちばん大きな場所に出す。", "`kg1-viewer` の中に `kg1-scene`（または canvas）、`kg1-badge is-l|is-r`、`kg1-scene-msg`、右下の `kg1-tools`（`kg1-overbtn`）。",
 ["角丸 10px。下と四隅を少し暗くして、重ねた文字を読みやすくする（組み込み済み）。", "バッジは明暗で変えず、濃い地に白い文字（G6）。警報などは `.tg`（橙）、補足は `.mu`。", "ひと言は 1 行で、長ければ省略する。", "スマホでは全幅・角丸なしにする。"]),
"HUD3D": ("3D の画面表示。PC 版 3D の上に重ねる視点の切り替え・操作の案内・すりガラスの情報。", "`kg1-camseg`（上の真ん中）、`kg1-hint3d`（下の真ん中、操作されたら `is-off`）、`kg1-glass`（すりガラスの面）。拡大は `kg1-viewer` に `is-big`。",
 ["詳しくは `hud3d.md`。", "すりガラスの上の文字は `ink` を主にする。", "案内は最初の数秒だけ出す。"]),
"KpiCard": ("指標カード。いま見るべき指標を 4 つまで、枠のあるカードで出す。", "`kg1-kpis`（4 列は `is-4`）の中に `kg1-kpi`（`.kl` ラベル・`.kv` 値と `small` の単位・`.ks` 補足）。悪い値は `is-neg`。小さな推移 `kg1-spark`、使用率 `kg1-gauge`。",
 ["枠のあるカードはこの部品だけ。ほかの数字は台帳で並べる。", "単位は `small` で小さく、値と詰めて書く。", "赤字などは `is-neg` で `bad` の色にし、補足に ▼ と言葉を書く。"]),
"Meter": ("メーター・目盛り。進み具合（`kg1-meter`）、目標の印つきの使用率（`kg1-gauge`）、5 段階の段階（`kg1-pips`）。", "`kg1-meter` の中に `<i style=\"width:42%\">`。状態は `is-good|is-warn|is-bad`。`kg1-gauge` の `<b>` が目標の印。`kg1-pips` の `<i class=\"on\">`。",
 ["メーターには何の割合かを必ず文字で添える。", "満員に近いときは `kg1-gauge` の `<i class=\"is-full\">` で要対応の色にする。", "段階には `aria-label=\"5 段階の 4\"` を付ける。"]),
"Chip": ("チップ。天気や条件などの小さな値の札。", "`kg1-chips` の中に `kg1-chip`（値は `b`）。期限などの要対応は `is-sig`（「!」が付く）。",
 ["押せる部品には使わない（押せるものはボタンかセグメント）。", "1 行に 3〜5 個まで。"]),
"KeyValue": ("キーと値。ラベルと値の組を格子に並べる。", "`dl.kg1-kv`（2 列は `is-2`）の中に `div > dt + dd`。",
 ["PC は 4 列、スマホは 2 列。", "値は数字の書体。"]),
"Ledger": ("収支表。お金や量の表を台帳として並べる。", "`table.kg1-ledger`。合計の行に `is-total`、内訳の行に `is-sub`、増減の値に `is-pos|is-neg`。",
 ["数字の列は右寄せ・等幅。", "見出しの下と合計の上に墨の線。", "単位は表の題（caption）に書き、セルには書かない（12月の収支（万円））。", "負の数は「−」を付ける。色だけにしない。"]),
"Chart": ("簡易グラフ。日々の推移を SVG の棒と線で出す。", "`svg.kg1-chart` の中で、目盛りの線 `.ax`、0 の線 `.zero`、棒 `.bar`（負は `is-neg`）、線 `.ln`（2 本目は `is-2` で破線）、面 `.ar`、いまの点 `.mk`。凡例は `kg1-chart-legend`。",
 ["線は 2 本まで。2 本目は色だけでなく破線にする。", "いまの値に要対応の色の点を 1 つ。", "`role=\"img\"` と `aria-label` に何のグラフかを書く。", "幅は 640px まで（大きくしすぎない）。"]),
"Log": ("記録。日付つきの出来事を新しい順に並べる。", "`ul.kg1-log` の中に `li`（`.dd` 日付・`.t` 文）。良い出来事は `is-good`（▲）、悪い出来事は `is-bad`（▼）、大きな出来事は `is-event`（太字）。",
 ["文は常体で 1 行に収まる長さ。", "▲▼ は良し悪しで付ける（増減の向きではない）。"]),
"SectionHeading": ("区切りの小見出しと台帳の行。枠のカードの代わりに、見出しと罫線で内容を区切る。", "`h3.kg1-h`（右に `.aside` で件数など）と、その下の `kg1-row`。",
 ["見出しは muted の小さな太字で、下に墨の 1px の線。", "見出しの上は 22px あける。", "行どうしは `line` の線で区切る。"]),
"TodoItem": ("今日のひと手。その日にやるべきことを、要対応の印とボタンの組で並べる。", "`kg1-todo` の中に `.td`（`span` の文と `kg1-btn`）。済んだものは `is-done`。",
 ["左の 4px の印が要対応の目印（KG1 で左に色の線を引くのはここだけ）。", "いちばん急ぐ 1 件だけボタンを `is-sig` にする。", "3 件まで。多いときは記録に回す。"]),
"SliderRow": ("値の調整。価格や量などを「名前・いまの値・スライダー・影響の説明」の 1 組で変える。", "`kg1-slider` の中に `.top`（label と output）、`input[type=range]`、`.hint`。",
 ["影響の説明には、変えると何がどれだけ動くかを書く（集客 ＋4.5%）。", "基準の値をヒントに書く。", "スライダーのつまみは墨（`accent-color: var(--ink)`）。"]),
"FacilityRow": ("施設の行。建てる・増強する物を「記章・名前と段階・効果・費用つきのボタン」で並べる。", "`kg1-fac` の中に `.bd`（1 文字の記章）、`.nm`（名前・`.lv`・`kg1-pips`）、`.ef`（効果、値は `b`）、`.buy`（ボタンと `small` の費用）。",
 ["記章は施設を表す漢字 1 文字（索・灯・薬）。", "費用はボタンの下に必ず出す。", "おすすめの 1 つだけ `is-primary`。"]),
"Sheet": ("シート・モーダル。出来事と選択肢を出す。スマホは下から、700px 以上は真ん中に出る。", "`kg1-overlay` の中に `kg1-sheet`（`.eyebrow`・`h2`・`.lead`・`kg1-choices` の `kg1-choice`・`.foot`）。開け閉めは `KG1.sheet(el, true|false, {required})`。",
 ["選択肢は「太字の名前＋結果の見込み」。", "選べない選択肢は消さずに無効にし、理由を書く。", "Esc と背景のタップで閉じる。必ず選ばせるときは `required`。", "開いている間はフォーカスを中に閉じ込める（道具が行う）。"]),
"Toast": ("トースト。決めたことの結果などを短く知らせ、自動で消える。", "`KG1.toast(\"文\")`。`role=\"status\"` で読み上げにも伝わる。",
 ["1 行で済む知らせだけ。判断が要るものはシートにする。", "出しておく時間は `dur-toast`（2.6 秒）。"]),
"Field": ("入力欄。施設やプレイヤーの名前などを入れる。", "`kg1-field` の中に label と `input[type=text]`、`.hint`。",
 ["文字は 16px（iPhone で拡大されないため）。", "あとから変えられないときはヒントに書く。"]),
"PickCard": ("選択カード。開始画面で立地・シナリオなどの初期条件を選ぶ。", "`kg1-picks`（`role=\"radiogroup\"`）の中に `kg1-pick`（`role=\"radio\"`、`aria-checked`）。中は `.t1`（名前と特徴）・`.t2`（説明）・`.t3`（段階と `.amt` 初期資金）。",
 ["選んだカードは墨の 2px の枠と面の色。", "比べる項目（規模・雪・客足）はどのカードでも同じ順に並べる。", "地域などで小見出し（`kg1-h`）を付けて分ける。"]),
"StartScreen": ("開始画面。題名・説明・選んだ条件のまとめ・始めるボタン。", "`kg1-start` の 2 列（左 `.side`、右 `.main`）。まとめは `kg1-karte`。題名は `t-title`、上に題材の線（稜線など）`.ridge`。",
 ["題名の上の線は題材を表す細い線 1 本だけ（山なら稜線）。", "難易度の下に、何が変わるかを必ず書く。", "始めるボタンは左の列の下に固定する（PC）。", "詳しくは `layout.md`。"]),
}
GROUP_ORDER = ["遊び / Play","操作 / Actions","移動 / Navigation","上部 / Header","情景 / Scene","数字 / Data","パネル / Panel","対話 / Dialogs","開始 / Start"]
import importlib.util, sys
sys.path.insert(0, str(ROOT / "gen"))
from units import fix_markdown  # 数と単位の間をあける（G11）
spec = importlib.util.spec_from_file_location("pv", ROOT/"gen"/"previews.py"); pv = importlib.util.module_from_spec(spec); spec.loader.exec_module(pv)
assert set(R) == set(pv.C), set(R) ^ set(pv.C)
for n,(summary, markup, rules) in R.items():
    txt = f"# {n}\n\n{summary}\n\n## 使い方 / Usage\n\n{markup}\n\n## 決まり / Rules\n\n" + "\n".join("- "+r for r in rules) + f"\n\n## 見本 / Preview\n\n`preview.html`（単体で開ける。`?theme=clinic-dark` のように題材と明暗を指定できる）。\n"
    (ROOT/"components"/n/"README.md").write_text(fix_markdown(txt), encoding="utf-8")
lines = ["# 部品 / Components", "", f"KG1 の部品は {len(R)} 個。スタイルは `bundle.css`、道具は `bundle.js`（`window.KG1`）。まとめて見るときは `../catalog.html`。", ""]
for g in GROUP_ORDER:
    lines += [f"## {g}", "", "| 部品 | 中身 |", "|---|---|"]
    for n,(gg,h,s,b) in pv.C.items():
        if gg == g: lines.append(f"| [{n}]({n}/README.md) | {R[n][0]} |")
    lines.append("")
lines += ["## 道具 / bundle.js", "", "| 名前 | 働き |", "|---|---|",
 "| `KG1.icon(name, label?)` | 20px の線のアイコンの SVG を返す。名前は `KG1.icons` |",
 "| `KG1.setMode(mode, key?)` / `KG1.loadMode(key?)` | 明暗を auto・light・dark に切り替え、保存する |",
 "| `KG1.tabs(el, onChange?)` | タブ・ナビのキー操作と選択の状態 |",
 "| `KG1.seg(el, onChange?)` | セグメントの切り替え |",
 "| `KG1.sheet(el, open, {required}?)` | シートの開け閉め、Esc、フォーカスの閉じ込め |",
 "| `KG1.toast(text, ms?)` | トースト |",
 "| `KG1.sfx(name)` ・ `KG1.sfx(true)` で入、`false` で切 | 合成の効果音、入切 |",
 "| `KG1.reducedMotion()` | 動きを減らす設定かどうか |", ""]
(ROOT/"components"/"README.md").write_text(fix_markdown("\n".join(lines)), encoding="utf-8")
print("ok", len(R))
