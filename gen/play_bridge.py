#!/usr/bin/env python3
"""KG1: KG1 を当てたゲームの CSS を、KG1 の遊びの変数に通す（角丸・選んだ状態・主ボタン・題字）。
ゲレンデ支配人の型（.btn・.seg・aria-pressed などの書き方）のゲーム向け。標準の値なら見た目は変わらない。
使い方: python3 gen/play_bridge.py <html>   （上書きする。前後を gen/style_snapshot.py で比べること）
"""
import re,sys,pathlib
ROOT=pathlib.Path(__file__).resolve().parent.parent
p=sys.argv[1]; s=open(p,encoding='utf-8').read()
m=re.search(r'(<style>)(.*?)(</style>)',s,re.S); css=m.group(2)
# 1 角丸の値を遊びの変数に
RMAP={'3px':'var(--kg1-r-chip)','4px':'var(--kg1-r-ctl)','6px':'var(--kg1-r-card)','8px':'var(--kg1-r-sheet)','10px':'var(--kg1-r-view)','999px':'var(--kg1-r-float)'}
n_r=0
def rad(mm):
    global n_r
    vals=mm.group(2).split()
    if all(v in RMAP or v=='0' for v in vals) and any(v in RMAP for v in vals):
        n_r+=1; return mm.group(1)+' '.join(RMAP.get(v,v) for v in vals)+mm.group(3)
    return mm.group(0)
css=re.sub(r'(border-radius:\s*)([^;}!]+?)(\s*(?:!important)?\s*[;}])',rad,css)
# 2 選んだ状態と主ボタン
n_s=0
def rule(mm):
    global n_s
    sel,body=mm.group(1),mm.group(2)
    if re.search(r'\[aria-(pressed|checked|selected)="true"\]',re.sub(r':not\([^)]*\)','',sel)):
        b2=re.sub(r'background:\s*var\(--ink\)','background: var(--kg1-sel-bg)',body)
        b2=re.sub(r'(?<![-\w])color:\s*var\(--bg\)','color: var(--kg1-sel-fg)',b2)
        b2=b2.replace('border-color: var(--ink)','border-color: var(--kg1-sel-line)').replace('inset 0 0 0 1px var(--ink)','inset 0 0 0 1px var(--kg1-sel-line)')
        if b2!=body: n_s+=1; return sel+'{'+b2+'}'
    if re.search(r'\.btn\.primary(?![-\w])',sel) and ':hover' not in sel:
        b2=re.sub(r'background:\s*var\(--ink\)','background: var(--kg1-pri-bg)',body)
        b2=re.sub(r'(?<![-\w])color:\s*var\(--bg\)','color: var(--kg1-pri-fg)',b2)
        b2=b2.replace('border-color: var(--ink)','border-color: var(--kg1-pri-bg)')
        if b2!=body: n_s+=1; return sel+'{'+b2+'}'
    return mm.group(0)
css=re.sub(r'([^{}]+)\{([^{}]*)\}',rule,css)
# 3 遊びの変数と軸（KG1 bundle.css の「遊びの変数」）と書体
kg=open(ROOT/'components'/'bundle.css',encoding='utf-8').read()
a=kg.index('/* ===== 遊びの変数 / Play variables'); b=kg.index('/* ===== 土台 ===== */')
play=kg[a:b]
tk=open(ROOT/'tokens.css',encoding='utf-8').read()
root=re.findall(r'\n:root \{\n(.*?)\n\}',tk,re.S)[-1]
root='\n'.join(l for l in root.split('\n') if not l.strip().startswith('--font-'))
fonts='/* KG1 の色以外のトークン（余白・角丸・操作の大きさ・時間） */\n:root {\n'+root+'\n}\n'+'''/* 書体：題字は遊びで差し替えられる（data-kg1-display）。本文と数字は土台 */
:root { --font-display: 'Zen Kaku Gothic New', 'Hiragino Sans', 'Noto Sans JP', system-ui, sans-serif; --f-display: var(--font-display); }
'''
blk='\n/* ===== v64 KG1 の遊びの変数を通す（2026-12-02） =====\n   角丸・選んだ状態・主ボタン・題字は KG1 の遊びの変数を通す。<html> の data-kg1-* で見た目を差し替えられる。\n   標準の値（soft・ink・gothic）はこれまでの見た目と同じ。 */\n'+fonts+play
i=css.index('/* 部品の枠は control-line（KG1 G5） */') if '/* 部品の枠は control-line（KG1 G5） */' in css else len(css)
css=css[:i]+blk+'\n'+css[i:]
s=s[:m.start(2)]+css+s[m.end(2):]
open(p,'w',encoding='utf-8').write(s)
print('radius',n_r,'select',n_s)
