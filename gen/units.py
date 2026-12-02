#!/usr/bin/env python3
"""KG1: 数と単位・助数詞の間に半角の空白を入れる（G11）。画面に出る文字は改行しない空白（U+00A0）にする。

使い方:
  python3 gen/units.py --check FILE...   あいていない所を一覧にする（見つかれば終了コード 1）
  from units import fix_text             文字列を直す（gen/previews.py が見本を作るときに使う）

決まり:
- 「22 cm」「1,284 人」「6,000 万円」「−6.5 ℃」のように数と単位の間をあける。
- 「%」は詰める（86%）。「1億2,000 万円」のように数の途中の「億」「万」は詰める。
- 「第 1 期」のように「第」と数の間、「までの 121 日間」のように言葉と数の間もあける。
- 日付「12/14(日)」・時刻「9:20」・速さ「×2」・版「v0.1」はそのまま。
"""
import re, sys, pathlib

NB = " "
UNITS = (r"(?:万円|億円|円|万人|人/時|人|件|回|本|組|個|台|枚|か所|か月|ヶ月|年目|日目|年|月|週|日|時間|分|秒|歳|期|階|"
         r"段階|割|歩|点|行|kcal|mg/dL|m/s|km|kg|cm|mm|m|px|℃|%)")
# 数（3 桁区切り・小数・億をはさむ数を含む）の直後に単位が来る所
RX = re.compile(r"(?<![A-Za-z0-9_#./-])(\d(?:[\d,]*\d)?(?:\.\d+)?)([  ]?)(" + UNITS + r")(?![A-Za-z])")
RX_DAI = re.compile(r"第[  ]?(\d+)[  ]?")
# 言葉と数の間（「までの 121 日間」「約 3 割」）。「・」「〜」の後ろはあけない
RX_JPNUM = re.compile(r"([\u3040-\u30fa\u30fc\u3400-\u9fff])(\d)")


def fix_text(s, sp=NB):
    def rep(m):
        num, _, unit = m.groups()
        if unit == "%":
            return num + unit
        return num + sp + unit
    s = RX.sub(rep, s)
    s = RX_DAI.sub(lambda m: "第" + sp + m.group(1) + sp, s)
    s = RX_JPNUM.sub(lambda m: m.group(1) + sp + m.group(2), s)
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
    for m in RX_JPNUM.finditer(text):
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


# ---- ゲーム本体の HTML（JS で文字を組み立てるもの）に当てる ----
GAME_UNITS = UNITS[:-len("|px|℃|%)")] + "|℃|シーズン|基|両)"  # px と % はゲームの CSS・canvas と混ざるので除く
RXG = re.compile(r"(?<![A-Za-z0-9_#./-])(\d(?:[\d,]*\d)?(?:\.\d+)?)([  ]?)(" + GAME_UNITS + r")(?![A-Za-z])")


def fix_game_source(src):
    """<style> の外（HTML と JS）で、数と単位の間に改行しない空白を入れる。
    - `${n}日` のような式の後ろの単位、`n + '人'` のようにつなぐ単位、文字の中の「40cm」の 3 つ
    - 「第」とその後ろの数
    CSS（<style>）は触らない。px と % は対象外。"""
    # CSS と、埋め込んだデータ（base64 の音・画像、data: URI）は触らない。
    # 2026-12-02 の v63 で BGM の base64 に空白を入れて壊した反省から、長い英数字の並びを守る
    parts = re.split(r"(<style.*?</style>|data:[^'\"`\s)]*|[A-Za-z0-9+/=_-]{80,})", src, flags=re.S)
    out = []
    for i, p in enumerate(parts):
        if i % 2:
            out.append(p); continue
        p = re.sub(r"\}(" + GAME_UNITS + r")(?![A-Za-z])", "}" + NB + r"\1", p)                 # `${n}日`
        p = re.sub(r"(\+ *['\"`])(" + GAME_UNITS + r")(?![A-Za-z])", r"\1" + NB + r"\2", p)     # n + '人'
        p = RXG.sub(lambda m: m.group(1) + NB + m.group(3), p)                                     # 40cm
        p = re.sub(r"第(['\"`]) *\+", "第" + NB + r"\1 +", p)                                     # '第' + n
        p = re.sub(r"第\$\{", "第" + NB + "${", p)                                                 # `第${n}`
        p = RX_DAI.sub(lambda m: "第" + NB + m.group(1) + NB, p)                                  # 第1期
        p = RX_JPNUM.sub(lambda m: m.group(1) + NB + m.group(2), p)                               # までの121
        p = re.sub(r'(<span class="[^"]*\bnum\b[^"]*"[^>]*>[^<]*</span>)(' + GAME_UNITS + r')', r"\1" + NB + r"\2", p)  # <span class="num">6,000</span>万円
        p = re.sub(r"<small>(" + GAME_UNITS + r")", "<small>" + NB + r"\1", p)                    # 6,000<small>万円</small>
        out.append(p)
    return "".join(out)
