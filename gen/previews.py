#!/usr/bin/env python3
"""KG1: 部品の見本（components/<部品>/preview.html）と、まとめて見る catalog.html を作る。
見本の HTML はここが正本。部品の説明は components/<部品>/README.md に手で書く。"""
import pathlib, html, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from units import fix_html_text  # 数と単位の間に改行しない空白（G11）

ROOT = pathlib.Path(__file__).resolve().parent.parent

ICON = {
 "ops": '<path d="M3.5 13a6.5 6.5 0 1 1 13 0"/><path d="M10 13l3-4"/><circle cx="10" cy="13" r="1"/>',
 "facility": '<path d="M3.5 9.5 10 4l6.5 5.5"/><path d="M5 8.5V16h10V8.5"/><path d="M8.5 16v-4h3v4"/>',
 "manage": '<path d="M2.5 16 8 7l3 4.5 2-3 4.5 7.5z"/><path d="M7 9.5l1 1 1-1"/>',
 "money": '<path d="M4 16V11"/><path d="M8 16V6"/><path d="M12 16V9"/><path d="M16 16V4"/>',
 "log": '<path d="M5 3.5h7l3 3V16.5H5z"/><path d="M12 3.5v3h3"/><path d="M7.5 10h5M7.5 13h5"/>',
}
def ic(n): return f'<svg viewBox="0 0 20 20" aria-hidden="true">{ICON[n]}</svg>'

NAV = "".join(f'<button aria-selected="{str(i==0).lower()}">{ic(k)}<span>{t}</span></button>' for i,(k,t) in enumerate([("ops","運営"),("facility","施設"),("manage","経営"),("money","収支"),("log","記録")]))

SCENE = '''<svg class="kg1-scene" viewBox="0 0 800 400" preserveAspectRatio="xMidYMid slice" role="img" aria-label="雪山の情景">
<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fc3dd"/><stop offset="1" stop-color="#dfeaf1"/></linearGradient></defs>
<rect width="800" height="400" fill="url(#sk)"/>
<path d="M0 270 L140 170 L230 220 L330 120 L420 200 L520 90 L640 210 L800 150 V400 H0Z" fill="#c9d8e3"/>
<path d="M120 400 L400 60 L700 400Z" fill="#f4f7f9"/>
<path d="M400 60 L470 150 L440 160 L500 260 L470 270 L540 400 H700Z" fill="#dbe5ec"/>
<path d="M400 70 C380 160 330 250 250 400" stroke="#2a9d63" stroke-width="7" fill="none" opacity=".55"/>
<path d="M402 70 C420 170 400 270 430 400" stroke="#d33a3a" stroke-width="7" fill="none" opacity=".55"/>
<path d="M398 66 L330 400" stroke="#14202a" stroke-width="1.6" stroke-dasharray="5 6"/>
<g fill="#2b4a3e">''' + "".join(f'<path d="M{x} {y} l9 -26 l9 26z"/>' for x,y in [(150,330),(170,345),(560,330),(585,350),(610,335),(90,360),(640,365),(200,370),(520,372)]) + '''</g>
<rect x="300" y="345" width="70" height="30" fill="#7a3b2e"/><path d="M294 347 L335 325 L376 347Z" fill="#f4f7f9"/>
</svg>'''

C = {}  # 名前: (グループ, 高さ, 副題, HTML)

C["Button"] = ("操作 / Actions", 150, "墨・要対応・枠だけの 3 種", '''
<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center">
 <button class="kg1-btn is-primary">施設を建てる</button>
 <button class="kg1-btn">あとで決める</button>
 <button class="kg1-btn is-sig">造雪機を動かす</button>
 <button class="kg1-btn is-quiet">詳しく</button>
 <button class="kg1-btn" disabled>資金が足りない</button>
</div>
<div style="margin-top:14px"><button class="kg1-btn is-cta">第1シーズンを開幕する（12/1）</button></div>''')

C["Segmented"] = ("操作 / Actions", 130, "難易度・速度・表示の切り替え", '''
<div style="display:flex;flex-direction:column;gap:10px;max-width:460px">
 <div class="kg1-seg is-wide" role="radiogroup" aria-label="難易度"><button role="radio" aria-checked="false">やさしい</button><button role="radio" aria-checked="true">ふつう</button><button role="radio" aria-checked="false">むずかしい</button><button role="radio" aria-checked="false">リアル</button></div>
 <div class="kg1-seg" aria-label="速さ"><button aria-pressed="true" class="kg1-num">×1</button><button aria-pressed="false" class="kg1-num">×2</button><button aria-pressed="false" class="kg1-num">×4</button></div>
</div>''')

C["PlayBar"] = ("操作 / Actions", 110, "情景に重ねる再生の帯", '''
<div style="background:linear-gradient(#9fc3dd,#dfeaf1);padding:24px;border-radius:10px;display:flex;justify-content:center">
 <div class="kg1-play" aria-label="時間の進め方">
  <button class="kg1-btn is-primary">一時停止</button>
  <div class="kg1-seg"><button aria-pressed="false">×1</button><button aria-pressed="true">×2</button><button aria-pressed="false">×4</button></div>
  <span class="kg1-date">12/14(日)</span>
 </div>
</div>''')

C["NavRail"] = ("移動 / Navigation", 270, "PC の左のナビ（920px 以上）", f'<nav class="kg1-nav is-rail" aria-label="画面">{NAV}</nav>')

C["TabBar"] = ("移動 / Navigation", 90, "スマホの下のタブ（919px 以下）", f'<div style="max-width:390px;border:1px solid var(--line)"><nav class="kg1-nav is-bar" aria-label="画面">{NAV}</nav></div>')

C["Tabs"] = ("移動 / Navigation", 130, "パネルの中のタブとサブタブ", '''
<div class="kg1-tabs" role="tablist"><button role="tab" aria-selected="true">価格・営業</button><button role="tab" aria-selected="false">施策・資金</button><button role="tab" aria-selected="false">研究</button></div>
<div class="kg1-subtabs" role="tablist" style="margin-top:10px"><button role="tab" aria-selected="true">料金</button><button role="tab" aria-selected="false">レンタル</button><button role="tab" aria-selected="false">食事</button><button role="tab" aria-selected="false">駐車場</button></div>''')

C["TitleBar"] = ("上部 / Header", 80, "記章・名前・状況の 1 行", '''
<div class="kg1-titlebar">
 <div class="kg1-mark" aria-hidden="true">雪</div>
 <div class="kg1-names"><div class="kg1-name">白嶺スノーパーク</div><div class="kg1-sub">第1期<span class="kg1-vs"></span>ローカルゲレンデ<span class="kg1-vs"></span>長野・北信</div></div>
 <button class="kg1-btn">メニュー</button>
</div>''')

C["StatStrip"] = ("上部 / Header", 110, "主要な指標を 1 本の帯に", '''
<div class="kg1-stats">
 <div class="kg1-tile"><div class="k">資金</div><div class="v is-hero">6,000万円</div><div class="d">借入なし</div></div>
 <div class="kg1-tile"><div class="k">評判</div><div class="v">35<span class="kg1-stars" aria-label="5 段階の 2">★★☆☆☆</span></div><div class="d">目標 52</div></div>
 <div class="kg1-tile"><div class="k">来場者</div><div class="v">1,284人</div><div class="d is-up">＋112（前日比）</div></div>
 <div class="kg1-tile"><div class="k">積雪</div><div class="v">22cm</div><div class="d is-dn">−4（前日比）</div></div>
</div>''')

C["CategoryLegend"] = ("上部 / Header", 70, "題材の分類を色と形の組で", '''
<div class="kg1-legend"><span class="lb">コース</span><span class="kg1-cat c1">初級 3</span><span class="kg1-cat c2">中級 2</span><span class="kg1-cat c3">上級 1</span></div>''')

C["Viewer"] = ("情景 / Scene", 330, "情景の枠・バッジ・ひと言", f'''
<div class="kg1-viewer" style="max-width:720px">
 {SCENE}
 <div class="kg1-badge is-l">12/14(日)<span class="kg1-vs"></span><span class="tg">大雪注意報</span></div>
 <div class="kg1-badge is-r">営業中<span class="kg1-vs"></span><span class="mu">コース 6本</span></div>
 <div class="kg1-scene-msg">午後から混み始めた ・ 第2リフトに 20分待ち</div>
 <div class="kg1-tools"><button class="kg1-overbtn">2Dで表示</button><button class="kg1-overbtn">拡大</button></div>
</div>''')

C["HUD3D"] = ("情景 / Scene", 330, "PC 版 3D の視点・案内・すりガラス", f'''
<div class="kg1-viewer" style="max-width:720px">
 {SCENE}
 <div class="kg1-camseg" role="group" aria-label="視点"><button aria-pressed="false">眺め</button><button aria-pressed="true">全体</button><button aria-pressed="false">ふもと</button><button aria-pressed="false">リフト</button><button aria-pressed="false">山頂</button><button aria-pressed="false">巡る</button></div>
 <div class="kg1-hint3d"><b>ドラッグ</b>で回す ・ <b>ホイール</b>で寄る ・ <b>W A S D</b>で動く</div>
 <div class="kg1-glass" style="position:absolute;z-index:3;left:12px;bottom:12px;max-width:240px"><div class="t-label kg1-muted">第2リフト</div><div class="n-tile">待ち 20分</div><div class="kg1-meter is-bad" style="margin-top:6px"><i style="width:86%"></i></div></div>
</div>''')

C["KpiCard"] = ("数字 / Data", 190, "値・単位・補足・小さな推移", '''
<div class="kg1-kpis is-4">
 <div class="kg1-kpi is-neg"><div class="kl">前日の利益</div><div class="kv">−38<small>万円</small></div><div class="ks kg1-dn">▼ 赤字 2 日目</div></div>
 <div class="kg1-kpi"><div class="kl">来場者</div><div class="kv">1,284<small>人</small></div><svg class="kg1-spark" viewBox="0 0 100 28" preserveAspectRatio="none"><polygon points="0,28 0,20 15,18 30,22 45,12 60,14 75,8 90,10 100,4 100,28"/><polyline points="0,20 15,18 30,22 45,12 60,14 75,8 90,10 100,4"/></svg></div>
 <div class="kg1-kpi"><div class="kl">資金</div><div class="kv">6,000<small>万円</small></div><div class="ks">借入なし</div></div>
 <div class="kg1-kpi"><div class="kl">輸送力の使用率</div><div class="kv">86<small>%</small></div><div class="kg1-gauge"><i class="is-full" style="width:86%"></i><b style="right:0"></b></div><div class="ks">100% で満員</div></div>
</div>''')

C["Meter"] = ("数字 / Data", 150, "進み具合・目盛り・段階", '''
<div style="display:flex;flex-direction:column;gap:14px;max-width:420px">
 <div><div class="kg1-small">シーズンの目標（来場 3 万人）</div><div class="kg1-meter" style="margin-top:4px"><i style="width:42%"></i></div></div>
 <div><div class="kg1-small">達成</div><div class="kg1-meter is-good" style="margin-top:4px"><i style="width:100%"></i></div></div>
 <div><div class="kg1-small">リフトの混み具合（印は目標の 80%）</div><div class="kg1-gauge"><i style="width:64%"></i><b style="left:80%"></b></div></div>
 <div class="kg1-small">山の規模 <span class="kg1-pips" aria-label="5 段階の 4"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span></div>
</div>''')

C["Chip"] = ("数字 / Data", 70, "小さな値の札", '''
<div class="kg1-chips"><span class="kg1-chip">気温 <b>−6.5℃</b></span><span class="kg1-chip">新雪 <b>18cm</b></span><span class="kg1-chip">風 <b>4m/s</b></span><span class="kg1-chip is-sig">検査まで 3 日</span></div>''')

C["KeyValue"] = ("数字 / Data", 110, "ラベルと値の格子", '''
<dl class="kg1-kv">
 <div><dt>1日券（昼）</dt><dd>5,500円</dd></div><div><dt>客単価</dt><dd>7,820円</dd></div><div><dt>外国客の割合</dt><dd>18%</dd></div><div><dt>満足度</dt><dd>72</dd></div>
</dl>''')

C["Ledger"] = ("数字 / Data", 290, "収支表（右寄せ・等幅・合計に太線）", '''
<table class="kg1-ledger" style="max-width:480px">
 <caption>12月の収支（万円）</caption>
 <thead><tr><th>項目</th><th>今月</th><th>前年</th></tr></thead>
 <tbody>
  <tr><td>リフト券</td><td>2,140</td><td>1,980</td></tr>
  <tr class="is-sub"><td>うち外国客</td><td>410</td><td>290</td></tr>
  <tr><td>レンタル・食事</td><td>880</td><td>860</td></tr>
  <tr><td>人件費</td><td class="is-neg">−1,620</td><td>−1,540</td></tr>
  <tr><td>索道の維持</td><td class="is-neg">−540</td><td>−520</td></tr>
  <tr class="is-total"><td>営業利益</td><td class="is-pos">＋860</td><td>＋780</td></tr>
 </tbody>
</table>''')

C["Chart"] = ("数字 / Data", 230, "棒と線の簡易グラフ（SVG）", '''
<svg class="kg1-chart" viewBox="0 0 420 150" role="img" aria-label="12月の日ごとの来場者と利益" style="max-width:520px">
 <line class="ax" x1="30" y1="20" x2="410" y2="20"/><line class="ax" x1="30" y1="70" x2="410" y2="70"/>
 <line class="zero" x1="30" y1="120" x2="410" y2="120"/>
 <text x="24" y="124" text-anchor="end">0</text><text x="24" y="74" text-anchor="end">1千</text><text x="24" y="24" text-anchor="end">2千</text>
 ''' + "".join(f'<rect class="bar" x="{36+i*25}" y="{120-h}" width="16" height="{h}"/>' for i,h in enumerate([40,52,48,70,95,88,60,55,72,98,90,64,58,80,100])) + '''
 <polyline class="ln" points="44,96 69,92 94,95 119,84 144,70 169,74 194,88 219,90 244,80 269,66 294,70 319,86 344,88 369,76 394,62"/>
 <circle class="mk" cx="269" cy="66" r="3.5"/>
 <text x="44" y="140">1</text><text x="194" y="140">7</text><text x="394" y="140" text-anchor="end">15日</text>
</svg>
<div class="kg1-chart-legend"><span><i class="is-bar"></i>来場者</span><span><i></i>利益</span></div>''')

C["Log"] = ("数字 / Data", 200, "日付つきの出来事の記録", '''
<ul class="kg1-log" style="max-width:520px">
 <li class="is-event"><span class="dd">12/14</span><span class="t">大雪注意報。夜のうちに 40cm 積もった</span></li>
 <li class="is-good"><span class="dd">12/13</span><span class="t">週末の来場が 1,500人を超えた</span></li>
 <li class="is-bad"><span class="dd">12/12</span><span class="t">第1リフトが強風で 2 時間止まった</span></li>
 <li><span class="dd">12/11</span><span class="t">レンタルの在庫を 40 組足した</span></li>
</ul>''')

C["SectionHeading"] = ("パネル / Panel", 170, "区切りの小見出しと台帳の行", '''
<div style="max-width:480px">
 <h3 class="kg1-h">今日のひと手<span class="aside">3 件</span></h3>
 <div class="kg1-row">枠で囲まず、罫線で区切って読ませる。</div>
 <div class="kg1-row">行どうしの線は line、見出しの下は墨（ink）。</div>
</div>''')

C["TodoItem"] = ("パネル / Panel", 170, "今日やること（要対応の色）", '''
<div class="kg1-todo" style="max-width:520px">
 <div class="td"><span>積雪が 20cm を切った。造雪機を動かすと 3 日で戻る</span><button class="kg1-btn is-sig">造雪する</button></div>
 <div class="td"><span>第2リフトの法定検査まで 3 日</span><button class="kg1-btn">予約する</button></div>
 <div class="td is-done"><span>レンタルの在庫を揃える</span><button class="kg1-btn" disabled>済み</button></div>
</div>''')

C["SliderRow"] = ("パネル / Panel", 130, "値の調整と、その影響の説明", '''
<div class="kg1-slider" style="max-width:420px">
 <div class="top"><label for="p1">1日券（昼）</label><output for="p1">5,500円</output></div>
 <input id="p1" type="range" min="3000" max="9000" step="100" value="5500">
 <div class="hint">基準 5,500円 ・ 集客 100% ・ 満足度 ＋0</div>
</div>''')

C["FacilityRow"] = ("パネル / Panel", 180, "施設の記章・段階・効果・購入", '''
<div style="max-width:520px">
 <div class="kg1-fac"><div class="bd" aria-hidden="true">索</div><div class="nm">第2リフト<span class="lv">Lv 2</span><span class="kg1-pips" aria-label="5 段階の 2"><i class="on"></i><i class="on"></i><i></i><i></i><i></i></span></div><div class="ef">輸送力 <b>1,200人/時</b> ・ 設置 12年</div><div class="buy"><button class="kg1-btn is-primary">増強</button><small>1億2,000万円</small></div></div>
 <div class="kg1-fac"><div class="bd" aria-hidden="true">灯</div><div class="nm">ナイター照明<span class="lv">未設置</span></div><div class="ef">夜の来場 <b>＋12%</b> ・ 電気代 <b>月 80万円</b></div><div class="buy"><button class="kg1-btn">建てる</button><small>3,500万円</small></div></div>
</div>''')

C["Sheet"] = ("対話 / Dialogs", 380, "出来事と選択肢（スマホは下から、PC は中央）", '''
<div style="position:relative;background:var(--scrim);padding:20px;border-radius:8px;display:grid;justify-items:center">
 <div class="kg1-sheet" role="dialog" aria-labelledby="sh1" style="border-radius:var(--radius-sheet)">
  <div class="eyebrow is-sig">12/14(日) の出来事</div>
  <h2 id="sh1">大雪で第1リフトの点検が必要になった</h2>
  <p class="lead">夜のうちに 40cm 積もった。点検に半日かかる。</p>
  <div class="kg1-choices">
   <button class="kg1-choice"><b>朝から止めて点検する</b><span>午前の売上が減る（<span class="cost">−60万円</span>）。安全の評判 ＋2</span></button>
   <button class="kg1-choice"><b>昼まで動かし、昼休みに点検する</b><span>売上は保てるが、止まる確率が少し上がる</span></button>
   <button class="kg1-choice" disabled><b>業者に急ぎで頼む</b><span>資金が足りない（<span class="cost">180万円</span>）</span></button>
  </div>
 </div>
</div>''')

C["Toast"] = ("対話 / Dialogs", 90, "短い知らせ（自動で消える）", '''
<div style="position:relative;height:60px"><div class="kg1-toast" role="status" style="position:absolute;bottom:8px">第2リフトを増強した</div></div>''')

C["Field"] = ("開始 / Start", 110, "名前の入力", '''
<div class="kg1-field" style="max-width:400px"><label for="f1">スキー場の名前</label><input id="f1" type="text" value="白嶺スノーパーク"><div class="hint">あとから変えられない</div></div>''')

C["PickCard"] = ("開始 / Start", 260, "初期条件を選ぶカード", '''
<div class="kg1-picks" role="radiogroup" aria-label="立地" style="max-width:640px">
 <button class="kg1-pick" role="radio" aria-checked="true"><div class="t1"><b>北信・野沢</b><span>バランス型・温泉</span></div><div class="t2">標準的な雪と客足。温泉街で泊まり客が付きやすい。はじめてならここから。</div><div class="t3"><span>規模 <span class="kg1-pips"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span></span><span>雪 <span class="kg1-pips"><i class="on"></i><i class="on"></i><i></i><i></i><i></i></span></span><span class="amt">6,000万円</span></div></button>
 <button class="kg1-pick" role="radio" aria-checked="false"><div class="t1"><b>ニセコ</b><span>豪雪・外国客多</span></div><div class="t2">世界有数のパウダー。外国人客が多く価格に寛容だが、遠く物価も高い。</div><div class="t3"><span>規模 <span class="kg1-pips"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i></span></span><span>雪 <span class="kg1-pips"><i class="on"></i><i class="on"></i><i class="on"></i><i class="on"></i><i></i></span></span><span class="amt">6,500万円</span></div></button>
</div>''')

C["StartScreen"] = ("開始 / Start", 300, "題名・稜線・選んだ条件のまとめ", '''
<div style="max-width:400px;display:flex;flex-direction:column;gap:14px">
 <div><svg viewBox="0 0 400 28" preserveAspectRatio="none" style="display:block;width:100%;height:28px;stroke:var(--muted);fill:none;stroke-width:1.2"><path d="M0 20 L30 14 L52 18 L80 8 L110 12 L140 5 L170 15 L200 10 L235 16 L260 7 L300 12 L330 6 L360 14 L400 9"/></svg>
 <h1 class="t-title" style="margin:6px 0 8px">ゲレンデ支配人</h1>
 <p class="kg1-muted" style="line-height:1.75">雪と天気と人の流れを読みながら、小さなスキー場を育てる。</p></div>
 <div class="kg1-karte"><div class="k-h"><b>北信・野沢</b><span>バランス型・温泉</span></div>
  <div class="k-c"><span>初期資金</span><b>6,000<small style="font-size:13px">万円</small></b></div></div>
 <button class="kg1-btn is-primary is-wide">開業準備にとりかかる</button>
</div>''')

C["PlayAxes"] = ("遊び / Play", 420, "同じ部品を題材ごとの遊びで組んだ見本", '''<style>.pa{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.pa-col{min-width:0}@media(max-width:760px){.pa{grid-template-columns:1fr}}</style>
<div class="pa">
<div class="pa-col" data-kg1-shape="soft" data-kg1-surface="ledger" data-kg1-select="ink" data-kg1-heading="rule" data-kg1-display="gothic" data-kg1-density="cozy">
 <div class="t-label kg1-muted" style="margin-bottom:8px">ゲレンデ：soft・台帳・墨・下線・ゴシック</div>
 <div class="kg1-titlebar"><div class="kg1-mark" aria-hidden="true">雪</div><div class="kg1-names"><div class="kg1-name">白嶺スノーパーク</div></div></div>
 <h3 class="kg1-h">今日のひと手<span class="aside">1 件</span></h3>
 <div class="kg1-todo"><div class="td"><span>積雪が 20 cm を切りそう</span><button class="kg1-btn is-sig">造雪する</button></div></div>
 <div class="kg1-seg" style="margin-top:10px"><button aria-pressed="true">×1</button><button aria-pressed="false">×2</button><button aria-pressed="false">×4</button></div>
 <table class="kg1-ledger" style="margin-top:10px"><tbody><tr><td>リフト券</td><td>2,140</td></tr><tr class="is-total"><td>合計</td><td class="is-pos">＋860</td></tr></tbody></table>
 <div style="margin-top:10px"><button class="kg1-btn is-primary">増強する</button></div>
</div>
<div class="pa-col" data-kg1-shape="round" data-kg1-surface="card" data-kg1-select="accent" data-kg1-heading="large" data-kg1-display="maru" data-kg1-density="cozy">
 <div class="t-label kg1-muted" style="margin-bottom:8px">診療（見本）：丸い・カード・操作色・大きく・丸ゴ</div>
 <div class="kg1-titlebar"><div class="kg1-mark" aria-hidden="true">診</div><div class="kg1-names"><div class="kg1-name">佐藤 健一（52）</div></div></div>
 <h3 class="kg1-h">今日のひと手<span class="aside">1 件</span></h3>
 <div class="kg1-todo"><div class="td"><span>朝食前の血糖測定がまだ</span><button class="kg1-btn is-sig">測る</button></div></div>
 <div class="kg1-seg" style="margin-top:10px"><button aria-pressed="true">×1</button><button aria-pressed="false">×2</button><button aria-pressed="false">×4</button></div>
 <table class="kg1-ledger" style="margin-top:10px"><tbody><tr><td>検査</td><td>6,200</td></tr><tr class="is-total"><td>合計</td><td class="is-pos">42,000</td></tr></tbody></table>
 <div style="margin-top:10px"><button class="kg1-btn is-primary">相談する</button></div>
</div>
<div class="pa-col" data-kg1-shape="sharp" data-kg1-surface="paper" data-kg1-select="outline" data-kg1-heading="stamp" data-kg1-display="mincho" data-kg1-density="compact">
 <div class="t-label kg1-muted" style="margin-bottom:8px">通帳（見本）：角ばる・帳面・枠・印・明朝</div>
 <div class="kg1-titlebar"><div class="kg1-mark" aria-hidden="true">通</div><div class="kg1-names"><div class="kg1-name">田中 葵の通帳</div></div></div>
 <h3 class="kg1-h">今日のひと手<span class="aside">1 件</span></h3>
 <div class="kg1-todo"><div class="td"><span>住民税の通知が届いた</span><button class="kg1-btn is-sig">確認する</button></div></div>
 <div class="kg1-seg" style="margin-top:10px"><button aria-pressed="true">×1</button><button aria-pressed="false">×2</button><button aria-pressed="false">×4</button></div>
 <table class="kg1-ledger" style="margin-top:10px"><tbody><tr><td>給与</td><td>147.6</td></tr><tr class="is-total"><td>合計</td><td class="is-pos">＋14.0</td></tr></tbody></table>
 <div style="margin-top:10px"><button class="kg1-btn is-primary">決める</button></div>
</div>
</div>''')

PRE = '''<!-- @dsCard group="{g}" height={h} subtitle="{s}" -->
<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&family=Zen+Maru+Gothic:wght@500;700;900&family=Shippori+Mincho+B1:wght@600;800&family=DotGothic16&display=swap">
<script>/* 単体で開いたとき（GitHub Pages）だけ、トークンと部品の CSS・道具を読み込む */
(function(){{var r=getComputedStyle(document.documentElement);if(!r.getPropertyValue("--control-line").trim()){{["../../tokens.css","../bundle.css"].forEach(function(h){{var l=document.createElement("link");l.rel="stylesheet";l.href=h;document.head.appendChild(l);}});}}
var u=new URLSearchParams(location.search).get("theme");if(u)document.documentElement.setAttribute("data-theme",u);}})();</script>
<style>body{{margin:0;padding:16px}}</style></head>
<body class="kg1">
{body}
</body></html>
'''

def main():
    for k, (g, h, sub, body) in list(C.items()):
        C[k] = (g, h, fix_html_text(sub, " "), fix_html_text(body))
    for name, (g, h, s, body) in C.items():
        d = ROOT / "components" / name
        d.mkdir(parents=True, exist_ok=True)
        (d / "preview.html").write_text(PRE.format(g=g, h=h, s=s, body=body.strip()), encoding="utf-8")
    # まとめページ
    groups = {}
    for name, (g, h, s, body) in C.items():
        groups.setdefault(g, []).append((name, s, body))
    parts = []
    for g, items in groups.items():
        parts.append(f'<h2 class="cat-g">{html.escape(g)}</h2>')
        for name, s, body in items:
            parts.append(f'<section class="cat-item" id="{name}"><div class="cat-h"><b>{name}</b><span>{html.escape(s)}</span><a href="components/{name}/README.md">説明</a></div><div class="cat-body">{body.strip()}</div></section>')
    toc = "".join(f'<a href="#{n}">{n}</a>' for n in C)
    page = CATALOG.replace("%%TOC%%", toc).replace("%%BODY%%", "\n".join(parts)).replace("%%N%%", str(len(C)))
    (ROOT / "catalog.html").write_text(page, encoding="utf-8")
    print(len(C), "部品")

CATALOG = '''<!doctype html>
<html lang="ja" data-theme="gelande-light"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>KG1 部品カタログ</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Semi+Condensed:wght@500;600;700&family=Zen+Kaku+Gothic+New:wght@400;500;700;900&family=Zen+Maru+Gothic:wght@500;700;900&family=Shippori+Mincho+B1:wght@600;800&family=DotGothic16&display=swap">
<link rel="stylesheet" href="tokens.css"><link rel="stylesheet" href="components/bundle.css">
<style>
body{margin:0}
.cat-top{position:sticky;top:0;z-index:10;background:var(--bg);border-bottom:1px solid var(--rule);padding:12px 24px;display:flex;flex-wrap:wrap;gap:10px 20px;align-items:center}
.cat-top .kg1-name a{color:inherit;text-decoration:none}
.cat-wrap{display:grid;grid-template-columns:200px minmax(0,1fr);gap:32px;max-width:1200px;margin:0 auto;padding:16px 24px 60px}
.cat-toc{position:sticky;top:76px;align-self:start;display:flex;flex-direction:column;font-size:13px;max-height:calc(100vh - 100px);overflow:auto}
.cat-toc a{color:var(--muted);text-decoration:none;padding:3px 0}.cat-toc a:hover{color:var(--ink)}
.cat-g{font-size:12.5px;color:var(--muted);border-bottom:1px solid var(--ink);padding-bottom:6px;margin:36px 0 0}
.cat-item{padding:18px 0;border-bottom:1px solid var(--line)}
.cat-h{display:flex;gap:12px;align-items:baseline;margin-bottom:12px;flex-wrap:wrap}.cat-h b{font-size:15px}.cat-h span{color:var(--muted);font-size:12.5px}.cat-h a{margin-left:auto;font-size:12.5px;color:var(--accent)}
@media(max-width:800px){.cat-wrap{grid-template-columns:1fr}.cat-toc{display:none}}
</style></head>
<body class="kg1">
<div class="cat-top">
 <div class="kg1-titlebar"><div class="kg1-mark" aria-hidden="true">G</div><div class="kg1-names"><div class="kg1-name"><a href="./">KG1</a> 部品カタログ</div><div class="kg1-sub">%%N%% 部品<span class="kg1-vs"></span>v0.1</div></div></div>
 <div class="kg1-seg" id="th" role="radiogroup" aria-label="題材"><button role="radio" aria-checked="true" data-s="gelande">ゲレンデ</button><button role="radio" aria-checked="false" data-s="clinic">診療</button><button role="radio" aria-checked="false" data-s="tsucho">通帳</button></div>
 <div class="kg1-seg" id="md" role="radiogroup" aria-label="明暗"><button role="radio" aria-checked="true" data-m="light">明</button><button role="radio" aria-checked="false" data-m="dark">暗</button></div>
</div>
<div class="cat-wrap"><nav class="cat-toc" aria-label="部品">%%TOC%%</nav><main>%%BODY%%</main></div>
<script>
var s="gelande",m=(matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light");
var RECIPES={gelande:{shape:"soft",surface:"ledger",select:"ink",heading:"rule",display:"gothic",hud:"glass",density:"cozy",motion:"calm"},clinic:{shape:"round",surface:"card",select:"accent",heading:"large",display:"maru",hud:"solid",density:"cozy",motion:"calm"},tsucho:{shape:"sharp",surface:"paper",select:"outline",heading:"stamp",display:"mincho",hud:"solid",density:"compact",motion:"calm"}};
function ap(){document.documentElement.setAttribute("data-theme",s+"-"+m);
var r=RECIPES[s];Object.keys(r).forEach(function(k){document.querySelector("main").setAttribute("data-kg1-"+k,r[k])});
document.querySelectorAll("#th button").forEach(function(b){b.setAttribute("aria-checked",String(b.dataset.s===s))});
document.querySelectorAll("#md button").forEach(function(b){b.setAttribute("aria-checked",String(b.dataset.m===m))});}
document.querySelectorAll("#th button").forEach(function(b){b.onclick=function(){s=b.dataset.s;ap()}});
document.querySelectorAll("#md button").forEach(function(b){b.onclick=function(){m=b.dataset.m;ap()}});
ap();
</script>
</body></html>
'''

if __name__ == "__main__":
    main()
