# -*- coding: utf-8 -*-
import sys, os, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import content as C
from content import fr, il

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "index.html")

# ---------- 統計 ----------
SEC_CNT = {}
for p in C.P:
    SEC_CNT[p["sec"]] = SEC_CNT.get(p["sec"], 0) + 1
TOTAL = len(C.P)

SEC_NAME = {"4-2": "電荷・電流分佈", "4-3": "Coulomb", "4-4": "Gauss",
            "4-5": "電位", "4-6": "導體"}

FORMULAS = [
    ("常數", "k = 1/4πε₀ = 9×10⁹<br>ε₀ = 8.854×10⁻¹² F/m", 1),
    ("總電荷（體）", "Q = ∫ ρ<sub>v</sub> dυ", 1),
    ("體積元素（三選一）", "dx dy dz<br>r dr dφ dz<br>R² sinθ dR dθ dφ", 1),
    ("點電荷場", "E = kq/R²　（向量：kq <b>R</b>/R³）", 1),
    ("無限長線", "E = ρ<sub>ℓ</sub>/2πε₀r", 1),
    ("無限大面", "E = ρ<sub>s</sub>/2ε₀（與距離無關）", 0),
    ("Gauss", "∮<b>D</b>·d<b>s</b> = Q<sub>enc</sub>", 1),
    ("散度", "ρ<sub>v</sub> = ∇·<b>D</b>", 1),
    ("電位", "V = kq/R，V<sub>AB</sub> = −∫<b>E</b>·d<b>l</b>", 1),
    ("線的電位", "V<sub>12</sub> = (ρ<sub>ℓ</sub>/2πε₀) ln(r₂/r₁)", 1),
    ("Ohm / 電阻", "J = σE　R = l/(σA)", 1),
    ("漂移速度", "u<sub>e</sub> = −μ<sub>e</sub>E，u<sub>h</sub> = +μ<sub>h</sub>E", 0),
]

CHEAT = [
    ("ρ<sub>v</sub> 積分", "先看密度能不能分離 f(x)g(y)h(z) → 拆三個單積分", "4.1 / 4.9"),
    ("球座標", "dυ = R²sinθ dR dθ dφ；θ 從 z 軸量，0→π", "4.3"),
    ("對稱場", "軸上的點 → 只剩軸向分量；環／盤每點距離相同", "4.11 / 4.17 / 4.30"),
    ("高斯面", "球 4πR²、柱 2πrL、面 2A；Q<sub>enc</sub> 用<b>殼</b>的體積", "4.25 / 4.27"),
    ("V 與 E", "V 純量直接加；要 E 就 −∂V/∂z", "4.30 / 4.32 / 4.34"),
    ("線的電位", "ln(r₂/r₁)，r 是垂直距離；原點為零要自己定常數", "4.37 / 4.39"),
    ("導體", "R = l/(σA)；中空 A = π(b²−a²)；電子逆向", "4.41 / 4.45"),
]

PLAN = [
    ("0–25 分", "先把公式卡背下來", "12 條，邊念邊在紙上寫一次。這 12 條是 19 題裡最常用的，背完就能動筆。"),
    ("25–70 分", "§4-2 + §4-4（最好賺）", "6 題，全是「套公式 + 積分」，不需要向量分解。目標：不看解答能算出 4.1、4.7、4.25、4.27。"),
    ("70–120 分", "§4-3 + §4-5（配分最重）", "9 題。重點在「R 是場點−源點」與「對稱只留一個分量」。4.11、4.30 一定要自己算一次。"),
    ("120–150 分", "§4-6 + 遮答案自測", "4.41、4.45 十分鐘可解決。剩下時間把 19 題答案遮起來，只寫「第一步」。"),
    ("考前 10 分", "只看速記表", "下面那張 7 行表格，掃過去就好，不要再看新東西。"),
]


def fixhat(s):
    return s.replace("[HAT:z]", '<span class="hat">z</span>').replace("[HAT:R]", '<span class="hat">R</span>').replace("[HAT:x]", '<span class="hat">x</span>').replace("[HAT:y]", '<span class="hat">y</span>').replace("[HAT:r]", '<span class="hat">r</span>')

def esc(s):
    return fixhat(s)


CSS = io.open(os.path.join(HERE, "assets", "style.css"), encoding="utf-8").read()

head = f"""<!DOCTYPE html>
<html lang="zh-Hant" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>電磁學 Ch.4 靜電學 ｜ 12/07 考前衝刺</title>
<style>
@@CSS@@
</style>
</head>
<body>
<header class="top">
  <div class="brand"><b>EM</b> Ch.4 靜電學<span>｜12/07 10:10 考試</span></div>
  <div class="grow"></div>
  <div class="count" id="countdown">距離考試 <b>--</b></div>
  <button class="iconbtn" id="theme" title="切換明暗">◐</button>
</header>
<div class="wrap">
<aside class="side">
  <div class="grp">
    <h5>先看</h5>
    <a href="#top">考試資訊</a>
    <a href="#plan">三小時怎麼讀</a>
    <a href="#formula">12 條必背</a>
    <a href="#gloss">英文題目用語</a>
    <a href="#mathbox">數學工具箱</a>
  </div>
  <div class="grp">
    <h5>六大節</h5>
"""
for s in C.SECTIONS:
    head += f'    <a href="#{s["id"]}">{s["num"]}　{s["title"].split("（")[0]}</a>\n'
head += """  </div>
  <div class="grp">
    <h5>19 題演練</h5>
    <a href="#probs">全部題目</a>
    <a href="#cheat">考前速記</a>
  </div>
</aside>
<main id="top">
"""

# ---------- hero ----------
hero = f"""
<div class="hero">
  <div class="kicker">Final review · Chapter 4 Electrostatics</div>
  <h1>靜電學：只學會考的 19 題</h1>
  <p class="sub">範圍 4-1 ~ 4-6 ｜ 課本 PROBLEMS 4.1 ~ 4.47 中<b>打星號</b>的題目 ｜ 12/07（一）10:10–11:00 ｜ 題目為<b>英文原題</b>（下方每題都附原文）</p>

  <dl class="meta">
    <div><dt>考試時間</dt><dd>12/07（一）<br><small>10:10 – 11:00，共 50 分鐘</small></dd></div>
    <div><dt>範圍</dt><dd>§4-1 ~ §4-6<br><small>Maxwell → 導體</small></dd></div>
    <div><dt>題庫</dt><dd>4.1 ~ 4.47<br><small>只考打星號</small></dd></div>
    <div><dt>要準備</dt><dd>19 題<br><small>有星號＝整題都考</small></dd></div>
  </dl>

  <div class="big">
    <div class="bignum"><em>19</em><span>題</span></div>
    <div class="note">
      50 分鐘不可能出 19 題，實際大概是 <b>5–7 題</b>。所以不用每題都練到會推導 ——
      把這 19 題的<b>第一步</b>（用哪條公式、高斯面選什麼、R 怎麼算）練到反射，答案抄一次確認數量級，就夠了。
      每題都有「<b>這題在考什麼</b>」和每一步的「<b>為什麼</b>」，數學不熟就先讀那兩行。
    </div>
    <a class="dl" href="sheet.pdf" target="_blank" rel="noopener">
      <b>考前兩頁 A4</b>　中英翻譯 28 條 ＋ 押題 9 題（依上屆考古規律排序）　↓ 下載 PDF
    </a>
  </div>
</div>
"""

# ---------- 分佈 ----------
dist = '<div class="card" style="margin-top:18px"><div style="display:flex;align-items:baseline;gap:10px;margin-bottom:6px"><h3 style="font-size:15px">考題分佈</h3><span style="font-size:12.5px;color:var(--muted)">按小節看，配分重量一目了然</span></div>'
dist += '<table class="disttbl"><tr><th>小節</th><th>主題</th><th class="barcell" style="width:30%">題數</th><th>題號</th></tr>'
for sec in ["4-2", "4-3", "4-4", "4-5", "4-6"]:
    n = SEC_CNT.get(sec, 0)
    bars = "".join(
        f'<i style="display:inline-block;width:{(n*100/5):.0f}%;max-width:{n*18}px;height:10px;background:var(--acc);border-radius:3px;margin-right:2px;opacity:.85"></i>'
        for _ in range(1))
    nums = "、".join(p["no"] for p in C.P if p["sec"] == sec)
    dist += f'<tr><td style="white-space:nowrap">§{sec}</td><td>{SEC_NAME[sec]}</td><td class="barcell"><span style="display:flex;align-items:center;gap:8px"><b style="font-size:15px">{n}</b><span style="flex:1;height:8px;background:var(--line);border-radius:9px;max-width:120px"><i style="display:block;height:100%;width:{n/5*100:.0f}%;background:var(--acc);border-radius:9px"></i></span></span></td><td class="numcell">{nums}</td></tr>'
dist += '</table>'
dist += '<p style="font-size:13px;color:var(--muted);margin-top:4px">★ 有星號的題目（4.9、4.15、4.41）是<b>整題都考</b>，所有小題都要會。§4-5 題數最多（5 題）但最好算 —— 純量加法，不用管方向。</p></div>'

# ---------- 讀法 ----------
plan = '<section id="plan"><div class="sh"><span class="num">讀法</span><h2>如果今晚只剩三小時</h2><span class="cnt">照順序做，不要跳</span></div><div class="card"><ul class="tl">'
for t, h, d in PLAN:
    plan += f'<li><span class="t">{t}</span><h4>{h}</h4><p>{d}</p></li>'
plan += '</ul></div></section>'

# ---------- 老師點名 24 單字 ----------
import json as _json
TEACHER24 = _json.loads('[["static conditions", "靜態條件"], ["electric current I", "電流 I"], ["electric current <b>J</b> (current density)", "電流密度 J"], ["relative permittivity", "相對電容率"], ["dielectric constant", "介電常數"], ["linear", "線性（介質）"], ["isotropic", "各向同性"], ["electric potential energy difference", "電位能差"], ["electric potential difference", "電位差"], ["Kirchhoff\'s voltage law", "克希何夫電壓定律"], ["conservative", "保守的"], ["irrotational field", "無旋場"], ["Poisson\'s equation", "帕松方程式"], ["Laplace\'s equation", "拉普拉斯方程式"], ["electrical permittivity", "電容率（介電係數）"], ["magnetic permeability", "磁導率"], ["conductivity", "導電率"], ["homogeneous", "均勻（介質）"], ["conductors", "導體"], ["dielectrics", "介電質（絕緣體）"], ["free electrons", "自由電子"], ["resistivity", "電阻率"], ["drift velocity", "漂移速度"], ["charge carrier mobility", "載子遷移率"]]')
t24html = '<section id="teacher24"><div class="sh"><span class="num">老師</span><h2>點名會考的 24 個英文單字</h2><span class="cnt">確定分</span></div><div class="card"><div class="tgrid24">'
for a, bb in TEACHER24:
    t24html += f'<div class="trow24"><b>{a}</b><span>{bb}</span></div>'
t24html += '</div><p style="font-size:13.5px;margin-bottom:0"><b>這 24 個是老師明說會考的</b> —— 翻譯半面大概就從這裡出。兩向都要會（英→中、中→英），拼字要能寫出來。</p></div></section>'

# ---------- 公式卡 ----------
fml = '<section id="formula"><div class="sh"><span class="num">公式</span><h2>12 條必背（先背這張就好）</h2><span class="cnt">深色底＝最常出現</span></div><div class="fgrid">'
for lab, f, key in FORMULAS:
    cls = "f key" if key else "f"
    fml += f'<div class="{cls}"><div class="lab">{lab}</div><div class="eq">{f}</div></div>'
fml += '</div></section>'

# ---------- 六大節 ----------
secs = ""
for s in C.SECTIONS:
    secs += f'<section id="{s["id"]}"><div class="sh"><span class="num">{s["num"]}</span><h2>{s["title"]}</h2><span class="cnt">{SEC_CNT.get(s["num"],0)} 題</span></div>'
    secs += f'<div class="card"><p style="font-size:16px;color:var(--ink);font-weight:600;margin-top:0">{s["lead"]}</p>{s["body"]}'
    if s.get("fig"):
        name, cap = s["fig"]
        wide = " wide" if name in ("dv", "gauss3", "fields_summary", "conductor", "pot") else ""
        secs += f'<figure class="{wide.strip()}">{getattr(C.figs, name)()}<figcaption>{cap}</figcaption></figure>'
    secs += '</div></section>'

# ---------- 19 題 ----------
probs = f'<section id="probs"><div class="sh"><span class="num">演練</span><h2>19 題，一題一題過</h2><span class="cnt">先看「這題在考什麼」，再自己寫第一步</span></div>'
probs += '<div class="prog"><span id="ptxt">已自測 0 / %d</span><span class="bar"><i id="pbar"></i></span><button class="btn" id="revealall">全部展開</button><button class="btn" id="rand">隨機抽一題</button></div>' % TOTAL
probs += '<div class="chips"><button class="chip on" data-f="all">全部 %d</button>' % TOTAL
for sec in ["4-2", "4-3", "4-4", "4-5", "4-6"]:
    probs += f'<button class="chip" data-f="{sec}">§{sec}　{SEC_NAME[sec]} {SEC_CNT.get(sec,0)}</button>'
probs += '<button class="chip" data-f="pick">★ 押題 9</button>'
probs += '</div><p class="picknote"><b>押 1~5</b>＝第一輪（每節一題，優先練到反射）　<b>二輪 6~9</b>＝老師同節常出兩題（上屆 2-6 出三題、3-1 出五題）</p><div class="probs">'

for p in C.P:
    tag = p["tag"]
    _pk = f' data-pick="{p["pick"]}"' if p.get("pick") else ""
    probs += f'<article class="p" id="p{p["no"].replace(".","")}" data-sec="{p["sec"]}"{_pk}>'
    probs += '<div class="ph">'
    probs += f'<span class="no">{p["no"]}</span><span class="sec">§{p["sec"]}</span>'
    probs += f'<span class="tag">{tag}</span>'
    if p.get("pick"):
        n = int(p["pick"])
        if n <= 5:
            probs += f'<span class="pickpk">押 {n}</span>'
        else:
            probs += f'<span class="pickpk r2">二輪 {n}</span>'
    probs += '<span class="sp"></span><button class="btn rv">看答案</button></div>'
    if p.get("en"):
        probs += f'<div class="qen"><span class="endlab">ORIGINAL · EN</span>{p["en"]}</div>'
    if p.get("why"):
        probs += f'<div class="whybox"><span class="wl">這題在考什麼</span><p>{p["why"]}</p></div>'
    probs += f'<p class="ask"><span class="cnlab">中文</span>{p["ask"]}</p>'
    probs += '<div class="pbody"><ol class="steps">'
    for st in p["steps"]:
        act, why = st
        probs += f'<li>{act}<span class="swhy">{why}</span></li>'
    probs += '</ol>'
    if p["fig"]:
        probs += f'<div class="pfig">{p["fig"]}</div>'
    probs += '</div>'
    probs += '<div class="ans"><div class="lab">ANSWER</div>'
    if isinstance(p["ans"], list):
        for lab, val in p["ans"]:
            probs += f'<div class="aline"><span class="alab">{lab}</span><span class="aval eq">{val}</span></div>'
    else:
        probs += f'<div class="eq">{p["ans"]}</div>'
    if p["pit"]:
        probs += f'<p class="pit">⚠ {p["pit"]}</p>'
    probs += '</div></article>'
probs += '</div></section>'

# ---------- 數學工具箱 ----------
mb = '<section id="mathbox"><div class="sh"><span class="num">數學</span><h2>只用到這 6 個動作</h2><span class="cnt">數學不好也能照抄</span></div><div class="card"><p style="margin-top:0">這章看起來很多公式，其實只重複用六件事。看到題目先在心裡對一下是哪一個。</p><div class="fgrid">'
for t, d, ex, warn in C.MATHBOX:
    mb += f'<div class="f"><div class="lab">{t}</div><div style="font-size:14px;color:var(--ink2);line-height:1.65">{d}</div><div style="font-size:13px;color:var(--acc);margin-top:6px">{ex}</div><div style="font-size:12.5px;color:var(--muted);margin-top:4px">⚠ {warn}</div></div>'
mb += '</div></div></section>'

# ---------- 英文用語 ----------
gl = '<section id="gloss"><div class="sh"><span class="num">英文</span><h2>考卷上的英文怎麼看</h2><span class="cnt">看到這些字就知道要做什麼</span></div><div class="card"><table class="gloss"><tr><th style="width:52%">題目這樣寫</th><th>就是要你做</th></tr>'
for a, bb in C.GLOSSARY:
    gl += f'<tr><td>{a}</td><td>{bb}</td></tr>'
gl += '</table><p style="font-size:13.5px;margin-bottom:0"><b>讀題口訣</b>：先抓三樣東西 —— ① 場源是什麼（point / line / surface / volume／哪種對稱）② 要求什麼（<b>E</b>、<b>D</b>、V、I、R、u）③ 在哪裡求（軸上？原點？距原點 b？）。抓到這三樣，公式就固定了。</p></div></section>'

# ---------- 速記 ----------
cheat = '<section id="cheat"><div class="sh"><span class="num">速記</span><h2>考前 10 分鐘只看這張</h2><span class="cnt">7 行</span></div><div class="card"><table><tr><th>看到題目說…</th><th>你就做…</th><th>對應題</th></tr>'
for a, b, c in CHEAT:
    cheat += f'<tr><td>{a}</td><td>{b}</td><td style="font-size:12.5px;color:var(--muted)">{c}</td></tr>'
cheat += '</table><p style="font-size:13.5px;margin-bottom:0"><b>最後檢查三件事</b>：① 單位換算了嗎（cm→m、μC→10⁻⁶）；② 方向／正負號寫了嗎（電子逆向）；③ 答案的數量級合理嗎（kV/m、mΩ、μC）。</p></div></section>'

foot = f"""
<footer>
  <span>資料來源：<i>Fundamentals of Applied Electromagnetics</i>, 8th ed., Ch.4 ｜ 題號與星號依原書，解答對照 Appendix E 官方答案</span>
  <span>19 題 ｜ 為 12/07 複習整理</span>
</footer>
</main></div>

<script>
(function(){{
  // 主題
  var root=document.documentElement, tb=document.getElementById('theme');
  var saved=localStorage.getItem('em4.theme');
  if(saved) root.dataset.theme=saved;
  tb.addEventListener('click',function(){{
    var t=root.dataset.theme==='dark'?'light':'dark';
    root.dataset.theme=t; localStorage.setItem('em4.theme',t);
  }});

  // 倒數
  var exam=new Date('2026-12-07T10:10:00+08:00').getTime();
  var cd=document.getElementById('countdown');
  function tick(){{
    var d=exam-Date.now();
    if(d<=0){{ cd.innerHTML='已經考完，加油！'; return; }}
    var h=Math.floor(d/3600000), m=Math.floor(d%3600000/60000);
    cd.innerHTML='距離考試 <b>'+h+'</b> 小時 <b>'+m+'</b> 分';
  }}
  tick(); setInterval(tick,30000);

  // 展開答案 + 進度
  var opened=JSON.parse(localStorage.getItem('em4.open')||'[]');
  var cards=[].slice.call(document.querySelectorAll('.p'));
  function saveOpen(){{ localStorage.setItem('em4.open',JSON.stringify(opened)); }}
  function paint(){{
    var n=opened.length, bar=document.getElementById('pbar');
    document.getElementById('ptxt').textContent='已自測 '+n+' / '+cards.length;
    bar.style.width=(n/cards.length*100)+'%';
  }}
  cards.forEach(function(c){{
    var id=c.id;
    if(opened.indexOf(id)>-1){{ c.classList.add('open'); c.querySelector('.rv').textContent='收起答案'; }}
    c.querySelector('.rv').addEventListener('click',function(){{
      c.classList.toggle('open');
      var i=opened.indexOf(id);
      if(c.classList.contains('open')){{ if(i<0) opened.push(id); }}
      else if(i>-1) opened.splice(i,1);
      c.querySelector('.rv').textContent = c.classList.contains('open')?'收起答案':'看答案';
      saveOpen(); paint();
    }});
  }});
  paint();
  document.getElementById('revealall').addEventListener('click',function(){{
    var all=opened.length===cards.length;
    opened = all?[]:cards.map(function(c){{return c.id}});
    cards.forEach(function(c){{ c.classList.toggle('open',!all); c.querySelector('.rv').textContent = all?'看答案':'收起答案'; }});
    saveOpen(); paint();
    this.textContent = all?'全部展開':'全部收起';
  }});
  document.getElementById('rand').addEventListener('click',function(){{
    var c=cards[Math.floor(Math.random()*cards.length)];
    c.scrollIntoView({{behavior:'smooth',block:'center'}});
    c.style.transition='box-shadow .3s'; c.style.boxShadow='0 0 0 3px var(--acc)';
    setTimeout(function(){{c.style.boxShadow='';}},1200);
  }});

  // 篩選
  var chips=[].slice.call(document.querySelectorAll('.chip'));
  chips.forEach(function(ch){{
    ch.addEventListener('click',function(){{
      chips.forEach(function(c){{c.classList.remove('on')}});
      ch.classList.add('on');
      var f=ch.dataset.f;
      cards.forEach(function(c){{
        var show=(f==='all')||(f==='pick'?!!c.dataset.pick:c.dataset.sec===f);
        c.style.display=show?'':'none';
      }});
    }});
  }});

  // 側欄高亮
  var links=[].slice.call(document.querySelectorAll('.side a'));
  var map={{}}; links.forEach(function(a){{ map[a.getAttribute('href').slice(1)]=a; }});
  var obs=new IntersectionObserver(function(es){{
    es.forEach(function(e){{
      if(e.isIntersecting){{
        links.forEach(function(l){{l.classList.remove('on')}});
        var a=map[e.target.id]; if(a) a.classList.add('on');
      }}
    }});
  }},{{rootMargin:'-80px 0px -70% 0px'}});
  ['plan','formula','probs','cheat'].concat([].map.call(document.querySelectorAll('section[id^="s"]'),function(s){{return s.id}}))
    .forEach(function(id){{ var el=document.getElementById(id); if(el) obs.observe(el); }});
}})();
</script>
</body>
</html>
"""

head = head.replace("@@CSS@@", CSS)
html = head + hero + dist + plan + t24html + fml + gl + mb + secs + probs + cheat + foot

import re as _re
html = _re.sub(r"\[HAT:([A-Za-z])\]", lambda m: '<span class="hat">' + m.group(1) + "</span>", html)

with io.open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("written", OUT, len(html), "chars")
