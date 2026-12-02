#!/usr/bin/env python3
"""KG1: ゲームの画面を決まった状態で開き、全部の要素の計算後のスタイルを記録する。
CSS を整理する前と後で比べ、見た目が変わっていないことを確かめるための道具。

使い方: python3 gen/style_snapshot.py <html> <出力.json>
        python3 gen/style_snapshot.py --diff <前.json> <後.json>
乱数と日時を固定し、動き（transition・animation）を止めてから記録する。
"""
import asyncio, hashlib, json, pathlib, sys
from playwright.async_api import async_playwright

CHROME = "/usr/bin/google-chrome"
INIT = """
(() => { let s = 12345; Math.random = () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
  const T = new Date('2026-12-02T10:00:00+09:00').valueOf(); const D = Date;
  window.Date = class extends D { constructor(...a) { super(...(a.length ? a : [T])); } static now() { return T; } };
  try { localStorage.clear(); } catch (e) {} })();
"""
FREEZE = "*,*::before,*::after{transition:none!important;animation:none!important;caret-color:transparent!important}"
SNAP = r"""
(() => { const P = ['display','position','top','right','bottom','left','width','height','min-height','max-width','margin-top','margin-right','margin-bottom','margin-left','padding-top','padding-right','padding-bottom','padding-left','border-top-width','border-right-width','border-bottom-width','border-left-width','border-top-style','border-bottom-style','border-left-style','border-top-color','border-right-color','border-bottom-color','border-left-color','border-top-left-radius','border-top-right-radius','border-bottom-left-radius','border-bottom-right-radius','background-color','background-image','color','opacity','box-shadow','outline-style','outline-color','outline-width','font-family','font-size','font-weight','line-height','letter-spacing','text-align','white-space','text-overflow','overflow-x','overflow-y','flex-direction','flex-grow','flex-basis','justify-content','align-items','gap','grid-template-columns','grid-template-rows','grid-column-start','grid-row-start','order','z-index','visibility','transform','backdrop-filter','font-variant-numeric','text-decoration-line','cursor','content','fill','stroke','accent-color','aspect-ratio','object-fit','pointer-events'];
  const out = []; const all = document.querySelectorAll('body *');
  for (const el of all) { if (el.tagName === 'SCRIPT' || el.tagName === 'STYLE') continue; if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    let h = el.tagName + '#' + (el.id || '') + '.' + (typeof el.className === 'string' ? el.className : '');
    for (const pe of [null, '::before', '::after']) { const cs = getComputedStyle(el, pe); if (pe && cs.content === 'none') continue;
      let v = ''; for (const k of P) v += cs.getPropertyValue(k) + ';'; h += '|' + (pe || '') + v; }
    out.push(h); }
  return out; })()
"""
SIZES = [("phone", 390, 844, True), ("land", 844, 390, True), ("tab", 1000, 800, False), ("pc", 1440, 900, False)]


async def snap(path, outp):
    url = pathlib.Path(path).resolve().as_uri()
    res = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--disable-gpu", "--disable-3d-apis"])
        for mode in ("light", "dark"):
            for name, w, h, touch in SIZES:
                ctx = await b.new_context(viewport={"width": w, "height": h}, has_touch=touch, is_mobile=touch, color_scheme=mode)
                await ctx.add_init_script(INIT)
                pg = await ctx.new_page()
                await pg.goto(url); await pg.wait_for_timeout(700)
                await pg.add_style_tag(content=FREEZE)
                async def rec(label):
                    v = await pg.evaluate(SNAP)
                    res[f"{mode}/{name}/{label}"] = [hashlib.md5(x.encode()).hexdigest()[:12] + " " + x.split("|")[0] for x in v]
                await rec("start")
                await pg.evaluate("[...document.querySelectorAll('button')].find(b => b.textContent.includes('開業準備にとりかかる'))?.click()")
                await pg.wait_for_timeout(900); await pg.add_style_tag(content=FREEZE)
                await rec("play")
                ntab = await pg.evaluate("[...document.querySelectorAll('.tabs button')].filter(b => b.offsetParent).length")
                for i in range(ntab):
                    await pg.evaluate("(i) => [...document.querySelectorAll('.tabs button')].filter(b => b.offsetParent)[i].click()", i)
                    await pg.wait_for_timeout(120)
                    await rec(f"tab{i}")
                    nsub = await pg.evaluate("[...document.querySelectorAll('.subtabs button')].filter(b => b.offsetParent).length")
                    for k in range(1, nsub):
                        await pg.evaluate("(k) => [...document.querySelectorAll('.subtabs button')].filter(b => b.offsetParent)[k].click()", k)
                        await pg.wait_for_timeout(100)
                        await rec(f"tab{i}sub{k}")
                for cls in ("summer", "g3d"):
                    await pg.evaluate("(c) => document.getElementById('app')?.classList.add(c)", cls); await pg.wait_for_timeout(80)
                    await rec(cls)
                    await pg.evaluate("(c) => document.getElementById('app')?.classList.remove(c)", cls)
                if name == "phone":
                    for st in ("peek", "half", "full"):
                        await pg.evaluate("(s) => document.getElementById('app')?.setAttribute('data-sheet', s)", st); await pg.wait_for_timeout(80)
                        await rec("sheet-" + st)
                await pg.evaluate("document.getElementById('menuBtn')?.click()"); await pg.wait_for_timeout(200)
                await rec("menu")
                await ctx.close()
        await b.close()
    json.dump(res, open(outp, "w"), ensure_ascii=False)
    print(len(res), "状態を記録")


def diff(a, b):
    A, B = json.load(open(a)), json.load(open(b)); bad = 0
    for k in A:
        if k not in B: print("状態がない:", k); bad += 1; continue
        if len(A[k]) != len(B[k]): print(k, "要素の数が違う", len(A[k]), len(B[k])); bad += 1; continue
        d = [(x, y) for x, y in zip(A[k], B[k]) if x != y]
        if d:
            bad += 1; print(k, f"{len(d)} 要素が違う 例:", d[0][0][13:80])
    print("違いのある状態", bad, "/", len(A)); return bad


if __name__ == "__main__":
    if sys.argv[1] == "--diff":
        sys.exit(1 if diff(sys.argv[2], sys.argv[3]) else 0)
    asyncio.run(snap(sys.argv[1], sys.argv[2]))
