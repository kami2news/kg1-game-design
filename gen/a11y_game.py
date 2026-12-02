#!/usr/bin/env python3
"""KG1: KG1 を当てたゲーム本体を開き、土台の基準（V1・V5・O1・O2・R1）を調べる。

使い方: python3 gen/a11y_game.py <ゲームの index.html> [--start "開始ボタンの文字"] [--tabs "タブの CSS セレクタ"]
          [--overlay "情景に重ねる操作の CSS セレクタ"] [--skip "調べない場所の CSS セレクタ"]
ゲームごとの部品の名前が違っても使えるように、場所は CSS セレクタで渡す。
"""
import argparse, asyncio, os, pathlib, re, sys
from playwright.async_api import async_playwright
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import a11y_check as base

ap = argparse.ArgumentParser()
ap.add_argument("page"); ap.add_argument("--start", default=""); ap.add_argument("--tabs", default="")
ap.add_argument("--overlay", default=""); ap.add_argument("--skip", default=""); ap.add_argument("--scene", default=""); ap.add_argument("--small", default=""); ap.add_argument("--note", default="")
a = ap.parse_args()
JS = base.JS
# ゲームごとの部品の名前で、ラベル（11 px 可）と補足（12 px 可）の場所を足す
if a.small:
    JS = JS.replace('.kg1-tile .kg1-stars, .kg1-pips");', '.kg1-tile .kg1-stars, .kg1-pips, ' + a.small + '");')
if a.note:
    JS = JS.replace('.kg1-choice span, .kg1-overbtn") ? 12 : 14);', '.kg1-choice span, .kg1-overbtn, ' + a.note + '") ? 12 : 14);')
JS = JS.replace('document.querySelector(".kg1-shell")', "document.body").replace(".kg1-shell button, .kg1-shell input, .kg1-shell select, .kg1-shell a[href]", "button, input, select, a[href]")
JS = JS.replace('const skip = el => el.closest(".demo-bar") || el.closest("svg");', 'const skip = el => el.closest("svg") || el.closest("canvas") ' + (f'|| el.closest({a.skip!r})' if a.skip else "") + ';')
JS = JS.replace('el.closest(".kg1-overbtn, .kg1-camseg, .kg1-play, .kg1-viewer") || (innerWidth < 600 && el.closest("header"))', f'el.closest({(a.overlay or ".kg1-overbtn")!r}) || (innerWidth < 600 && el.closest("header"))')
if a.scene:
    JS = JS.replace('if (e.classList && e.classList.contains("kg1-viewer")) return null;', f'if (e.matches && e.matches({a.scene!r})) return null;')
    JS = JS.replace('if (innerWidth < 600 && el.closest(".kg1-shell > header")) return null;', 'if (innerWidth < 600 && el.closest("header")) return null;')


async def main():
    url = pathlib.Path(a.page).resolve().as_uri()
    probs = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=base.CHROME, args=["--no-sandbox"])
        for mode in ("light", "dark"):
            for w, h, touch in ((390, 844, True), (1440, 900, False)):
                ctx = await b.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch, color_scheme=mode)
                pg = await ctx.new_page()
                await pg.goto(url); await pg.wait_for_timeout(1200)
                screens = [("開始", None)]
                for name, _ in screens:
                    pass
                async def run(label):
                    for r in await pg.evaluate(JS):
                        key = (r[0], (r[1] or "").split(" ")[0])
                        probs.setdefault(key, []).append(f"{mode}/{w}px/{label}：{r[2]} {r[3]}")
                await run("開始")
                if a.start:
                    await pg.evaluate("(t) => [...document.querySelectorAll('button')].find(b => b.textContent.includes(t))?.click()", a.start)
                    await pg.wait_for_timeout(2000)
                    await run("本編")
                    if a.tabs:
                        n = await pg.evaluate("(s) => [...document.querySelectorAll(s)].filter(b => b.offsetParent).length", a.tabs)
                        for i in range(n):
                            lab = await pg.evaluate("([s,i]) => { const b = [...document.querySelectorAll(s)].filter(b => b.offsetParent)[i]; b.click(); return b.textContent.trim(); }", [a.tabs, i])
                            await pg.wait_for_timeout(300)
                            await run("タブ:" + lab)
                await ctx.close()
        await b.close()
    lines = [f"# {pathlib.Path(a.page).parent.name} の土台の基準の検査（gen/a11y_game.py）", ""]
    if not probs:
        lines.append("問題は見つからなかった。")
    for (code, cls), items in sorted(probs.items()):
        lines.append(f"- **{code}** `{cls}` — {len(items)} 件。例: {items[0]}")
    print("\n".join(lines))
    return 1 if probs else 0

sys.exit(asyncio.run(main()))
