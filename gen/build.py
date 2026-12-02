#!/usr/bin/env python3
"""KG1: tokens.json（正本）から tokens.css を作り、色の組み合わせのコントラストを検査する。

使い方:  python3 gen/build.py          生成＋検査（不合格があれば終了コード 1）
         python3 gen/build.py --check  検査だけ
"""
import json, re, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
tok = json.loads((ROOT / "tokens.json").read_text(encoding="utf-8"))
themes = [t["id"] for t in tok["color"]["themes"]]
first = themes[0]
colors = tok["color"]["tokens"]


def val(t, th):
    v = t["value"]
    return v if isinstance(v, str) else v.get(th, v[first])


# ---------- コントラスト ----------
def rgba(s):
    s = s.strip()
    if s.startswith("#"):
        h = s[1:]
        return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)) + (1.0,)
    m = re.match(r"rgba?\(([^)]*)\)", s)
    p = [float(x) for x in m.group(1).split(",")]
    return (p[0] / 255, p[1] / 255, p[2] / 255, p[3] if len(p) > 3 else 1.0)


def over(fg, bg):
    a = fg[3]
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3)) + (1.0,)


def lum(c):
    f = lambda x: x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2])


def ratio(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


# （前景, 背景の一覧, 必要な比, 理由）
PAIRS = [
    ("ink", ["bg", "surface", "surface2", "hud-surface"], 4.5, "本文"),
    ("muted", ["bg", "surface", "surface2"], 4.5, "補足の文字"),
    ("accent", ["bg", "surface"], 4.5, "操作色の文字（タブ・リンク）"),
    ("accent-ink", ["accent"], 4.5, "操作色で塗った上の文字"),
    ("sig-ink", ["sig"], 4.5, "要対応の大ボタンの文字"),
    ("sig", ["bg", "surface"], 4.5, "要対応の文字"),
    ("good", ["bg", "surface"], 4.5, "良い変化の文字"),
    ("warn", ["bg", "surface"], 4.5, "注意の文字"),
    ("bad", ["bg", "surface"], 4.5, "悪い変化の文字"),
    ("bg", ["ink"], 4.5, "墨で塗った上の文字（選択中のセグメント・主ボタン）"),
    ("control-line", ["bg", "surface"], 3.0, "操作部品の枠"),
    ("accent", ["bg", "surface"], 3.0, "フォーカスの輪・メーター"),
    ("cat-1", ["bg", "surface"], 3.0, "分類の印"),
    ("cat-2", ["bg", "surface"], 3.0, "分類の印"),
    ("cat-3", ["bg", "surface"], 3.0, "分類の印"),
]


def check():
    by = {t["name"]: t for t in colors}
    rows, bad = [], 0
    for th in themes:
        base = rgba(val(by["bg"], th))
        for fg, bgs, need, why in PAIRS:
            for b in bgs:
                bc = over(rgba(val(by[b], th)), base)
                fc = over(rgba(val(by[fg], th)), bc)
                r = ratio(fc, bc)
                ok = r >= need
                bad += not ok
                rows.append((th, fg, b, round(r, 2), need, "合格" if ok else "不合格", why))
    return rows, bad


# ---------- tokens.css ----------
def css():
    L = ["/* KG1 — generated from tokens.json（直接編集しない。gen/build.py で作り直す） */", ""]
    L.append("/* 1) デザインシステムの見本ページ用：data-theme=\"<題材>-<明暗>\" */")
    for i, th in enumerate(themes):
        sel = f':root, [data-theme="{th}"]' if i == 0 else f'[data-theme="{th}"]'
        L.append(sel + " {")
        for t in colors:
            L.append(f"  --{t['name']}: {val(t, th)};")
        for t in tok["shadow"]["tokens"]:
            L.append(f"  --{t['name']}: {val(t, th)};")
        L.append("}")
    L.append("")
    L.append("/* 2) ゲームで使う形：<html data-kg1=\"gelande\">。明暗は OS の設定に従い、data-mode=\"light|dark\" で上書きできる */")
    subjects = sorted({th.rsplit("-", 1)[0] for th in themes}, key=lambda s: [t.rsplit('-', 1)[0] for t in themes].index(s))
    for s in subjects:
        lt, dk = f"{s}-light", f"{s}-dark"
        decl = lambda th: " ".join(f"--{t['name']}: {val(t, th)};" for t in colors)
        L.append(f'[data-kg1="{s}"] {{ {decl(lt)} color-scheme: light; }}')
        L.append(f'@media (prefers-color-scheme: dark) {{ [data-kg1="{s}"]:not([data-mode="light"]) {{ {decl(dk)} color-scheme: dark; }} }}')
        L.append(f'[data-kg1="{s}"][data-mode="dark"] {{ {decl(dk)} color-scheme: dark; }}')
    L.append("")
    L.append(":root {")
    for fam in ("spacing", "radius", "size", "duration"):
        for t in tok[fam]["tokens"]:
            L.append(f"  --{t['name']}: {t['value']};")
    for k, v in tok["type"]["families"].items():
        L.append(f"  --font-{k}: {v};")
    L.append("}")
    L.append("")
    for g in tok["type"]["groups"]:
        for s in g["styles"]:
            fam = s.get("family", g["family"])
            parts = [f"font-family: var(--font-{fam})", f"font-size: {s['fontSize']}",
                     f"line-height: {s['lineHeight']}", f"font-weight: {s['fontWeight']}"]
            if "letterSpacing" in s:
                parts.append(f"letter-spacing: {s['letterSpacing']}")
            if fam == "num":
                parts.append("font-variant-numeric: tabular-nums lining-nums")
            L.append(f".{s['name']} {{ " + "; ".join(parts) + "; }")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    rows, bad = check()
    if "--check" not in sys.argv:
        (ROOT / "tokens.css").write_text(css(), encoding="utf-8")
        out = ["# コントラスト検査の結果（gen/build.py の生成物）", "",
               "| 題材と明暗 | 文字・印 | 背景 | 比 | 必要 | 判定 | 用途 |", "|---|---|---|---|---|---|---|"]
        out += [f"| {a} | {b} | {c} | {d} | {e} | {f} | {g} |" for a, b, c, d, e, f, g in rows]
        (ROOT / "gen" / "contrast-report.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    for r in rows:
        if r[5] != "合格":
            print("不合格:", r)
    print(f"{len(rows)} 組を検査、不合格 {bad} 組")
    sys.exit(1 if bad else 0)
