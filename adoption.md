# 適用記録 / Adoption

KG1 を当てたゲームと、どこまで移したか。

## ゲレンデ支配人（kami2news/gelande-shihainin）

遊びの組み合わせ: `soft`・`ledger`・`ink`・`rule`・`gothic`・`glass`・`cozy`・`calm`（`play.md` のゲレンデ）。

| 段 | 版 | 中身 | 状態 |
|---|---|---|---|
| 第 1 段 | v62・v63（2026-12-02） | 色を KG1 のトークンに、数と単位の空白、負の数の書き方、文字の大きさ・操作の高さ・情景の上のバッジを土台の基準に | 済み。`gen/a11y_game.py` で問題なし |
| 第 2 段 | v64（2026-12-02） | 上書きで効かなくなっていた宣言 376 個を取り除いた（`gen/css_prune.py`）。角丸・選んだ状態・主ボタン・題字を遊びの変数に通した（`gen/play_bridge.py`）。`data-kg1-shape`・`select`・`display` で見た目を差し替えられる | 済み。156 通りの画面で計算後のスタイルが前と同じ（`gen/style_snapshot.py`） |
| 第 3 段 | v64（2026-12-02） | シートで Tab のフォーカスを閉じ込め、Esc で閉じ（「閉じる」があるときだけ）、閉じたら元の場所へ戻す。タブとサブタブを矢印キーで移動 | 済み |
| 第 4 段 | 未定 | 部品のクラス名を KG1 の `kg1-` にそろえ、面（`surface`）と見出し（`heading`）の遊びも効くようにする | これから |

第 1 〜3 段では、ゲームの部品のクラス名（`.btn`・`.seg`・`.tile` など）はそのままにして、色と土台の基準だけを KG1 に合わせた。ゲームは 1 ファイルで 7,000 行近くあり、別の作業（BGM など）も並んで進んでいるため、部品の置き換えは段に分けて進める。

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

### CSS を整理するときの確かめ方

CSS を消す・書き換えるときは、前と後で計算後のスタイルを比べる。乱数と日時を固定し、動きを止め、3D は切って、開始画面・本編・全部のタブとサブタブ・夏の表示・3D の枠・スマホのシートの 3 段・メニューを、明暗 × 4 つの画面幅で記録する。

```sh
python3 gen/style_snapshot.py 前.html 前.json
python3 gen/style_snapshot.py 後.html 後.json
python3 gen/style_snapshot.py --diff 前.json 後.json   # 違いのある状態 0 なら見た目は同じ
```

トーストは表示の時間で揺れることがあるので、トーストだけの違いは見なくてよい。

### 失敗の記録

- 2026-12-02 の v63 で、数と単位の空白を入れる道具が、ゲームに埋め込んだ BGM の base64 の中にも空白を入れて壊した（BGM が読めない）。直後に別の作業で BGM が入れ直されたので、いまの版は壊れていない。道具は、長い英数字の並びと `data:` URI を触らないように直した（`fix_game_source()`）。v64 では、埋め込みデータが前後で 1 文字も変わっていないことを確かめてから上げた。
