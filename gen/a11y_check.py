#!/usr/bin/env python3
"""KG1: 見本の画面（index.html）を、全題材 × 明暗 × スマホ幅・PC 幅 × 遊びの値で開き、土台の基準を調べる。

調べる基準（accessibility.md）:
  V1 文字のコントラスト（情景の上は除く。V4 は目で見る）
  V5 文字の大きさ（本文 14 px・補足 12 px・バッジと前回差 11 px）
  O1 操作の高さ（指 44 px・PC 40 px）／O2 情景に重ねる補助の操作 36 px
  O4 フォーカスの輪
  R1 操作の名前／R2 選択の状態の属性／R4 情景の role と名前

使い方: python3 gen/a11y_check.py [--quick]
要るもの: pip install playwright と、Chrome（環境変数 KG1_CHROME で場所を指定できる）
"""
import asyncio, json, os, pathlib, sys
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
URL = (ROOT / "index.html").as_uri()
CHROME = os.environ.get("KG1_CHROME", "/usr/bin/google-chrome")
AXES = {
    "shape": ["sharp", "soft", "round"], "surface": ["ledger", "card", "paper"], "select": ["ink", "accent", "outline"],
    "heading": ["rule", "band", "large", "stamp"], "display": ["gothic", "maru", "mincho", "pixel"],
    "hud": ["glass", "solid"], "density": ["cozy", "compact"], "motion": ["calm", "lively"],
}
SUBJECTS = ["gelande", "clinic", "tsucho"]

JS = r"""
(() => {
  const out = [];
  const px = v => parseFloat(v) || 0;
  const rgba = s => { const m = s.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1]; };
  const lum = c => { const f = x => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const over = (top, bot) => { const a = top[3]; return [top[0] * a + bot[0] * (1 - a), top[1] * a + bot[1] * (1 - a), top[2] * a + bot[2] * (1 - a), 1]; };
  const visible = el => { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; const s = getComputedStyle(el); return s.visibility !== "hidden" && s.display !== "none" && parseFloat(s.opacity) > 0.2 && !el.closest("[hidden]"); };
  const skip = el => el.closest(".demo-bar") || el.closest("svg");
  const coarse = matchMedia("(pointer: coarse)").matches;
  // 背景：自分から上へ、塗りを重ねていく。情景の枠に着いたら「情景の上」とする
  const bgOf = el => { if (innerWidth < 600 && el.closest(".kg1-shell > header")) return null; const stack = []; for (let e = el; e; e = e.parentElement) { if (e.classList && e.classList.contains("kg1-viewer")) return null; const c = rgba(getComputedStyle(e).backgroundColor); if (c && c[3] > 0) { stack.push(c); if (c[3] >= 0.99) break; } } let b = [255, 255, 255, 1]; for (let i = stack.length - 1; i >= 0; i--) b = over(stack[i], b); return b; };
  // 文字
  const walker = document.createTreeWalker(document.querySelector(".kg1-shell"), NodeFilter.SHOW_TEXT);
  const seen = new Set();
  while (walker.nextNode()) {
    const t = walker.currentNode; if (!t.textContent.trim()) continue;
    const el = t.parentElement; if (seen.has(el) || skip(el) || !visible(el)) continue; seen.add(el);
    const s = getComputedStyle(el), fs = px(s.fontSize), fw = parseInt(s.fontWeight);
    const small = el.closest(".kg1-badge, .kg1-tile .d, .kg1-cat, .kg1-legend, .kg1-chip, .kg1-tile .k, .kg1-kpi .kl, .kg1-kpi .ks, small, .kg1-log .dd, .kg1-nav.is-bar, .kg1-tile .kg1-stars, .kg1-pips");
    const min = small ? 11 : (el.closest(".kg1-h, .hint, .ks, .kg1-sub, .kg1-ledger th, .kg1-ledger caption, .kg1-small, .ef, .eyebrow, .aside, .kg1-seg, .kg1-play, .kg1-overbtn, .kg1-camseg, .kg1-scene-msg, .lv, .t2, .t3, .kg1-field label, .kg1-btn small, .kg1-choice span, .kg1-overbtn") ? 12 : 14);
    if (fs < min - 0.01) out.push(["V5", el.className || el.tagName, t.textContent.trim().slice(0, 16), fs + "px < " + min]);
    const bg = bgOf(el); if (!bg) continue;
    const fg = rgba(s.color); if (!fg) continue;
    const r = ratio(over(fg, bg), bg), need = (fs >= 24 || (fs >= 18.5 && fw >= 700)) ? 3 : 4.5;
    if (r < need - 0.01) out.push(["V1", el.className || el.tagName, t.textContent.trim().slice(0, 16), r.toFixed(2) + " < " + need]);
  }
  // 操作
  document.querySelectorAll(".kg1-shell button, .kg1-shell input, .kg1-shell select, .kg1-shell a[href]").forEach(el => {
    if (skip(el) || !visible(el)) return;
    if (el.tagName === "A" && getComputedStyle(el).display === "inline") return;  // 文中のリンクは O1 の対象外（WCAG 2.5.8 の例外）
    const h = el.getBoundingClientRect().height;
    const overlay = el.closest(".kg1-overbtn, .kg1-camseg, .kg1-play, .kg1-viewer") || (innerWidth < 600 && el.closest("header"));
    const range = el.type === "range";
    const need = range ? 24 : overlay ? 36 : (coarse ? 44 : 40);
    if (h < need - 0.5) out.push([overlay ? "O2" : "O1", el.className || el.tagName, (el.textContent || el.getAttribute("aria-label") || "").trim().slice(0, 16), h.toFixed(1) + "px < " + need]);
    const name = (el.textContent || "").trim() || el.getAttribute("aria-label") || (el.labels && el.labels.length && el.labels[0].textContent.trim());
    if (!name) out.push(["R1", el.className || el.tagName, "", "名前がない"]);
  });
  document.querySelectorAll(".kg1-seg button").forEach(b => { if (!skip(b) && visible(b) && !b.hasAttribute("aria-pressed") && !b.hasAttribute("aria-checked")) out.push(["R2", "kg1-seg", b.textContent.trim(), "aria-pressed/checked がない"]); });
  document.querySelectorAll(".kg1-nav button, .kg1-tabs button").forEach(b => { if (visible(b) && !b.hasAttribute("aria-selected")) out.push(["R2", "kg1-nav/tabs", b.textContent.trim(), "aria-selected がない"]); });
  document.querySelectorAll(".kg1-viewer > .kg1-scene > svg, .kg1-viewer > canvas").forEach(v => { if (v.getAttribute("role") !== "img" || !v.getAttribute("aria-label")) out.push(["R4", "scene", "", "role=img と aria-label がない"]); });
  return out;
})()
"""


async def main(quick):
    probs = {}
    combos = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
        for subj in SUBJECTS:
            for mode in ("light", "dark"):
                for w, h, touch in ((390, 844, True), (1440, 900, False)):
                    ctx = await b.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch, color_scheme=mode)
                    pg = await ctx.new_page()
                    await pg.goto(f"{URL}?s={subj}&m={mode}")
                    await pg.wait_for_timeout(700)
                    sets = [None]
                    if not quick and subj == "gelande":
                        sets += [(k, v) for k, vs in AXES.items() for v in vs]
                    for st in sets:
                        if st:
                            await pg.evaluate("([k,v]) => document.documentElement.setAttribute('data-kg1-' + k, v)", list(st))
                            await pg.wait_for_timeout(40)
                        for r in await pg.evaluate(JS):
                            key = (r[0], r[1].split(" ")[0] if r[1] else "", r[3].split(" <")[0] if r[0] in ("R1", "R2", "R4") else "")
                            probs.setdefault(key, []).append(f"{subj}/{mode}/{w}px" + (f"/{st[0]}={st[1]}" if st else "") + f"：{r[2]} {r[3]}")
                        combos += 1
                        if st:
                            await pg.evaluate("([k]) => document.documentElement.setAttribute('data-kg1-' + k, ({shape:'soft',surface:'ledger',select:'ink',heading:'rule',display:'gothic',hud:'glass',density:'cozy',motion:'calm'})[k])", list(st))
                    # O4 フォーカスの輪
                    await pg.focus(".kg1-shell .kg1-btn")
                    await pg.keyboard.press("Shift+Tab"); await pg.keyboard.press("Tab")
                    ow = await pg.evaluate("(() => { const s = getComputedStyle(document.activeElement); return s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) >= 2; })()")
                    if not ow:
                        probs.setdefault(("O4", "", ""), []).append(f"{subj}/{mode}/{w}px")
                    await ctx.close()
        await b.close()
    lines = ["# 土台の基準の検査結果（gen/a11y_check.py の生成物）", "", f"{combos} 通りの画面を調べた。", ""]
    if not probs:
        lines.append("問題は見つからなかった。")
    for (code, cls, _), items in sorted(probs.items()):
        lines.append(f"- **{code}** `{cls}` — {len(items)} 件。例: {items[0]}")
    (ROOT / "gen" / "a11y-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 1 if probs else 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main("--quick" in sys.argv)))
