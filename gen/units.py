#!/usr/bin/env python3
"""KG1: 数と単位・助数詞の間に半角の空白を入れる（G11）。画面に出る文字は改行しない空白（U+00A0）にする。

使い方:
  python3 gen/units.py --check FILE...   あいていない所を一覧にする（見つかれば終了コード 1）
  from units import fix_text             文字列を直す（gen/previews.py が見本を作るときに使う）

決まり:
- 「22 cm」「1,284 人」「6,000 万円」「−6.5 ℃」のように数と単位の間をあける。
- 「%」は詰める（86%）。「1億2,000 万円」のように数の途中の「億」「万」は詰める。
- 「第 1 期」のように「第」と数の間もあける。
- 日付「12/14(日)」・時刻「9:20」・速さ「×2」・版「v0.1」はそのまま。
"""
import re, sys, pathlib

NB = " "
UNITS = (r"(?:万円|億円|円|万人|人/時|人|件|回|本|組|個|台|枚|か所|か月|ヶ月|年目|日目|年|月|週|日|時間|分|秒|歳|期|階|"
         r"段階|割|歩|点|行|kcal|mg/dL|m/s|km|kg|cm|mm|m|px|℃|%)")
# 数（3 桁区切り・小数・億をはさむ数を含む）の直後に単位が来る所
RX = re.compile(r"(?<![A-Za-z0-9_#./-])(\d[\d,]*(?:\.\d+)?)([  ]?)(" + UNITS + r")(?![A-Za-z])")
RX_DAI = re.compile(r"第[  ]?(\d+)[  ]?")


def fix_text(s, sp=NB):
    def rep(m):
        num, _, unit = m.groups()
        if unit == "%":
            return num + unit
        return num + sp + unit
    s = RX.sub(rep, s)
    s = RX_DAI.sub(lambda m: "第" + sp + m.group(1) + sp, s)
    return s


def fix_html_text(html, sp=NB):
    """HTML の文字の部分（タグの外）と aria-label だけを直す。<style>・<script>・属性値の寸法は触らない。"""
    parts = re.split(r"(<style.*?</style>|<script.*?</script>|<[^>]+>)", html, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 0:
            out.append(fix_text(p, sp))
        elif p.startswith("<") and "aria-label=" in p and not p.startswith(("<style", "<script")):
            out.append(re.sub(r'aria-label="([^"]*)"', lambda m: 'aria-label="' + fix_text(m.group(1), sp) + '"', p))
        else:
            out.append(p)
    return "".join(out)


def fix_markdown(md):
    """Markdown の地の文だけを直す（` ` で囲んだコードとコードの塊は触らない）。空白は普通の半角。"""
    blocks = re.split(r"(```.*?```)", md, flags=re.S)
    out = []
    for i, b in enumerate(blocks):
        if i % 2:
            out.append(b); continue
        segs = re.split(r"(`[^`]*`)", b)
        out.append("".join(s if j % 2 else fix_text(s, " ") for j, s in enumerate(segs)))
    return "".join(out)


def missing(text):
    """あいていない所（数のすぐ後に単位）を返す"""
    bad = []
    for m in RX.finditer(text):
        if m.group(3) != "%" and m.group(2) == "":
            bad.append(m.group(0))
    for m in re.finditer(r"第\d", text):
        bad.append(m.group(0))
    return bad


if __name__ == "__main__":
    files = [a for a in sys.argv[1:] if not a.startswith("--")]
    n = 0
    for f in files:
        t = pathlib.Path(f).read_text(encoding="utf-8")
        if f.endswith(".md"):
            t = "".join(s for j, s in enumerate(re.split(r"(```.*?```|`[^`]*`)", t, flags=re.S)) if j % 2 == 0)
        elif f.endswith(".html"):
            t = "\n".join(p for i, p in enumerate(re.split(r"(<style.*?</style>|<script.*?</script>|<[^>]+>)", t, flags=re.S)) if i % 2 == 0)  # 要素をまたぐ所（単位を small にした所）は CSS の間であけるので数えない
        b = missing(t)
        if b:
            n += len(b)
            print(f, "：", " ".join(sorted(set(b)))[:300])
    print(f"数と単位があいていない所 {n} か所")
    sys.exit(1 if n else 0)
