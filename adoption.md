# 適用記録 / Adoption

KG1 を当てたゲームと、どこまで移したか。

## ゲレンデ支配人（kami2news/gelande-shihainin）

遊びの組み合わせ: `soft`・`ledger`・`ink`・`rule`・`gothic`・`glass`・`cozy`・`calm`（`play.md` のゲレンデ）。

| 段 | 版 | 中身 | 状態 |
|---|---|---|---|
| 第 1 段 | v62・v63（2026-12-02） | 色を KG1 のトークンに、数と単位の空白、負の数の書き方、文字の大きさ・操作の高さ・情景の上のバッジを土台の基準に | 済み。`gen/a11y_game.py` で問題なし |
| 第 2 段 | 未定 | 何度も上書きしてきた古い CSS を整理し、部品を KG1 の `kg1-` のクラス（`bundle.css`）に置き換える。遊びの属性で見た目を切り替えられるようにする | これから |
| 第 3 段 | 未定 | シートのフォーカスの閉じ込め・タブのキー操作など、道具（`bundle.js`）に置き換える | これから |

第 1 段では、ゲームの部品のクラス名（`.btn`・`.seg`・`.tile` など）はそのままにして、色と土台の基準だけを KG1 に合わせた。ゲームは 1 ファイルで 7,000 行近くあり、別の作業（BGM など）も並んで進んでいるため、部品の置き換えは段に分けて進める。

### 検査の流し方

```sh
python3 gen/a11y_game.py ../gelande-shihainin/index.html \
  --start "開業準備にとりかかる" --tabs ".tabs button" \
  --overlay ".zbtn, .g3v, .play, .scene-wrap, .controls" --scene ".scene-wrap" \
  --small ".badge, .tg, .bsub, .d, dt, .dt, .k, .kl, .ks, .cs-l, .stars, em, .init, .l-m, .num, .dd, .tl, .tabs button, .pips, .wk, .l3, .s3, .k-m, .k-h span, .k-c span" \
  --note "button, .btn, .zbtn, .seg, label, .lb, .pref, .muted, .l2, .nt, .lvn, .h, .cs, .wt, .sa, .sn, .sp, .g3hint, .hint, .sub, .scene-msg, .spec, .ef, .eyebrow, .small, .rank, .fc, .k-h, .k-c, .s2, .st, .grade, .chip, .roi, .lg, .mixl, .legend, .chart, .rs-h, .warnt, .agew, .goal, .ttl small, .st-lead, .st-cont, .karte, .kv, .liftsum, .rent-row, .todo, .scns, .mg-h"
```

`--small` はラベル・バッジ（11 px まで可）、`--note` は補足（12 px まで可）の場所。部品を KG1 のクラスに置き換えたら、この引数は要らなくなる。

### 数と単位の空白の当て方

ゲームは文字を JS で組み立てているので、`gen/units.py` の `fix_game_source()` で HTML と JS の両方に当てる（CSS は触らない）。何度当てても結果は変わらない。新しい文字を足したあとにもう一度当ててよい。

```sh
python3 -c "import sys; sys.path.insert(0, 'gen'); import units, pathlib; p = pathlib.Path('../gelande-shihainin/index.html'); p.write_text(units.fix_game_source(p.read_text(encoding='utf-8')), encoding='utf-8')"
```
