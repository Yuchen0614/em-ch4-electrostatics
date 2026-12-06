# -*- coding: utf-8 -*-
"""A4 兩面：中英翻譯（半面）+ 押題 5 題（一面半）"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "sheet.html")

TERMS = [
    ("electric field intensity <b>E</b>", "電場強度"),
    ("electric flux density <b>D</b>", "電通密度（電位移）"),
    ("charge density ρ<sub>v</sub>", "電荷密度（體）"),
    ("surface charge density ρ<sub>s</sub>", "面電荷密度"),
    ("line charge density ρ<sub>ℓ</sub>", "線電荷密度"),
    ("current density <b>J</b>", "電流密度"),
    ("convection current", "對流電流"),
    ("conduction current", "傳導電流"),
    ("Coulomb's law", "庫侖定律"),
    ("Gauss's law", "高斯定律"),
    ("Gaussian surface", "高斯面"),
    ("divergence", "散度"),
    ("conservative field", "保守場"),
    ("electric potential V", "電位"),
    ("potential difference", "電位差"),
    ("equipotential", "等位（面）"),
    ("permittivity ε", "介電係數"),
    ("relative permittivity ε<sub>r</sub>", "相對介電係數"),
    ("dielectric material", "介電材料"),
    ("polarization <b>P</b>", "極化"),
    ("conductor / perfect conductor", "導體／理想導體"),
    ("conductivity σ", "導電率"),
    ("drift velocity <b>u</b>", "漂移速度"),
    ("mobility μ", "遷移率"),
    ("semiconductor", "半導體"),
    ("Ohm's law", "歐姆定律"),
    ("electrostatic equilibrium", "靜電平衡"),
    ("boundary condition", "邊界條件"),
]

PICKS = [
    dict(
        rank="1", no="4.11", sec="4-3", title="四電荷對稱疊加",
        why="最典型的「對稱讓向量抵消」題：8 分鐘寫得完、評分點清楚、幾乎每屆都出類似款。",
        core="E = Σ kq<b>R̂</b>/R²　→　對稱只剩軸向，乘 cos = h/R",
        steps=[
            "R = √(半對角線² + 5²) = √((√2)²+5²) = √27 = 5.196 m",
            "每顆的軸向分量 = kQ/R² × (5/R)",
            "四顆相加（水平兩兩抵消）：E = 4 × 9×10⁹×40×10⁻⁶/27 × 5/5.196",
        ],
        ans="<b>E</b> = <b>ẑ</b> 51.2 kV/m（向上）",
        trap="水平距離是<b>半對角線 √2 m</b>，不是 1 m 也不是 2 m。",
    ),
    dict(
        rank="2", no="4.27", sec="4-4", title="圓柱殼分三區",
        why="高斯定律最愛出的「分區」題：三個區域各一段，助教照點給分，最適合當大題。",
        core="D·2πrL = Q<sub>enc</sub>　　Q<sub>enc</sub> = ρ<sub>v0</sub> × <b>殼</b>的體積",
        steps=[
            "r &lt; 1：裡面空的 → Q<sub>enc</sub> = 0 → D = 0",
            "1 &lt; r &lt; 3：Q<sub>enc</sub> = ρ<sub>v0</sub>π(r² − 1)L → D = r̂ ρ<sub>v0</sub>(r²−1)/2r",
            "r ≥ 3：Q<sub>enc</sub> = ρ<sub>v0</sub>π(9 − 1)L → D = r̂ 4ρ<sub>v0</sub>/r",
        ],
        ans="D = 0　｜　r̂ ρ<sub>v0</sub>(r²−1)/2r　｜　r̂ 4ρ<sub>v0</sub>/r",
        trap="殼的體積是 π(r² − 1)L，<b>不是</b> πr²L。三個都要寫，少一段就少一段分。",
    ),
    dict(
        rank="3", no="4.1", sec="4-2", title="立方體總電荷",
        why="最標準的三重積分題：密度可分成三個獨立因子 → 拆成三個單積分相乘，5 分鐘結束。",
        core="Q = ∫ρ<sub>v</sub> dυ　　可分離 → (∫x)(∫y²)(∫e<sup>−2z</sup>)",
        steps=[
            "dq = xy²e<sup>−2z</sup> dx dy dz，三方向都 0→2",
            "∫x dx = 2　｜　∫y²dy = 8/3　｜　∫e<sup>−2z</sup>dz = (1−e<sup>−4</sup>)/2 = 0.491",
            "相乘 2 × 2.667 × 0.491 = 2.62",
        ],
        ans="Q = 2.62 mC",
        trap="三個上下限一樣（0→2）才可以拆；有一個不同就得老實做三重積分。",
    ),
    dict(
        rank="4", no="4.32", sec="4-5", title="圓環：先 V 再求 E",
        why="一題同時考「V 用純量加法」和「E = −∇V 微分」，題目短、鑑別度高，老師最愛。",
        core="V = Σkq/R（R 都一樣 → 直接乘總電荷）　　<b>E</b> = −∇V",
        steps=[
            "環上每點到 P 距離都是 √(a²+z²)，總電荷 = ρ<sub>ℓ</sub>(2πa)",
            "V = k(2πaρ<sub>ℓ</sub>)/√(a²+z²) = ρ<sub>ℓ</sub>a/[2ε<sub>0</sub>√(a²+z²)]",
            "E<sub>z</sub> = −dV/dz = −ρ<sub>ℓ</sub>a/(2ε<sub>0</sub>)·(−z)(a²+z²)<sup>−3/2</sup>",
        ],
        ans="V = ρ<sub>ℓ</sub>a/2ε<sub>0</sub>√(a²+z²)　；　<b>E</b> = <b>ẑ</b> ρ<sub>ℓ</sub>az/[2ε<sub>0</sub>(a²+z²)<sup>3/2</sup>]",
        trap="微分 (a²+z²)<sup>−1/2</sup> 會掉出 −z(a²+z²)<sup>−3/2</sup>，兩個負號相乘才變正。z=0 時 E=0，可以自我檢查。",
    ),
    dict(
        rank="5", no="4.45", sec="4-6", title="中空圓柱電阻（＋4.41 漂移速度）",
        why="§4-6 只有兩題，4.45 三分鐘就能寫完；漂移速度常常夾在同題當 (c) 小題。",
        core="R = L/(σA)，中空 A = π(b² − a²)　｜　<b>u</b> = ±μ<b>E</b>，E = V/L",
        steps=[
            "A = π(0.03² − 0.02²) = π×5×10⁻⁴ = 1.571×10⁻³ m²",
            "R = 0.2/(3×10⁴ × 1.571×10⁻³) = 0.2/47.12",
            "4.41(c)：E = 5/0.08 = 62.5 V/m → u<sub>e</sub> = −0.13E、u<sub>h</sub> = +0.05E",
        ],
        ans="R = 4.24×10⁻³ Ω ≈ 4.2 mΩ　；　u<sub>e</sub> = −8.125、u<sub>h</sub> = +3.125 m/s",
        trap="題目給的是<b>半徑</b>不是直徑。電子逆 E、電洞順 E，正負號要寫。",
    ),
]

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#e9e7e1;font-family:"Microsoft JhengHei","PingFang TC",sans-serif;
  -webkit-print-color-adjust:exact;print-color-adjust:exact;color:#15171c}
.a4{width:210mm;height:297mm;padding:9mm 10mm 7mm;background:#fff;margin:0 auto 6mm;
  display:flex;flex-direction:column;overflow:hidden}
.shead{display:flex;align-items:flex-end;gap:10px;border-bottom:2px solid #0d6b64;padding-bottom:3mm;margin-bottom:4mm}
.shead h1{font-size:15pt;letter-spacing:.02em}
.shead .meta{margin-left:auto;text-align:right;font-size:7.6pt;color:#555;line-height:1.5}
.tagline{font-size:8pt;color:#0d6b64;font-weight:700;letter-spacing:.12em}
h2.sec{font-size:9.6pt;color:#0d6b64;letter-spacing:.06em;margin:0 0 2mm;
  display:flex;align-items:center;gap:6px}
h2.sec:after{content:"";flex:1;height:1px;background:#d8d3c7}
h2.sec em{font-style:normal;font-size:7.4pt;color:#888;font-weight:400;letter-spacing:0}

/* 翻譯表 */
.tcols{column-count:2;column-gap:6mm;font-size:8.2pt;line-height:1.55}
.trow{display:flex;gap:4px;padding:0.68mm 0;border-bottom:.5px dotted #ddd;break-inside:avoid}
.trow b{font-weight:400;font-family:Cambria,Georgia,serif;font-size:8.6pt;color:#1b1b1f;flex:1}
.trow span{color:#0d6b64;flex:1;text-align:right;font-weight:600}
.note{font-size:7.3pt;color:#666;margin-top:2mm;line-height:1.5}
.note b{color:#a4501a}

/* 題目卡 */
.q{border:1px solid #d8d3c7;border-radius:2mm;padding:2.2mm 2.8mm;margin-bottom:2.4mm;break-inside:avoid}
.qh{display:flex;align-items:baseline;gap:5px;margin-bottom:1.2mm}
.rk{background:#0d6b64;color:#fff;font-size:7.2pt;font-weight:800;border-radius:1.2mm;padding:.4mm 1.6mm}
.qh .no{font-family:Cambria,Georgia,serif;font-size:11.5pt;font-weight:700;color:#0d6b64}
.qh .ti{font-size:9pt;font-weight:700}
.qh .sc{font-size:7pt;color:#888;margin-left:auto}
.why{font-size:7.8pt;color:#555;line-height:1.45;margin-bottom:1.1mm}
.core{font-family:Cambria,Georgia,serif;font-size:8.6pt;background:#f2f6f5;border-left:2px solid #0d6b64;
  padding:1mm 2mm;margin-bottom:1.1mm;line-height:1.45}
ol{list-style:none;counter-reset:s}
ol li{position:relative;padding-left:4.6mm;font-size:8.1pt;line-height:1.5;margin-bottom:.3mm;
  font-family:Cambria,Georgia,serif}
ol li:before{counter-increment:s;content:"①②③④⑤";position:absolute;left:0;color:#0d6b64;font-size:8pt}
ol li:nth-child(1):before{content:"①"}ol li:nth-child(2):before{content:"②"}
ol li:nth-child(3):before{content:"③"}ol li:nth-child(4):before{content:"④"}
.ans{display:flex;gap:2mm;align-items:baseline;margin-top:1.4mm;background:#0d6b64;color:#fff;
  border-radius:1.2mm;padding:1.2mm 2mm;font-size:8.6pt;font-family:Cambria,Georgia,serif}
.ans b{font-family:"Microsoft JhengHei",sans-serif;font-size:7pt;letter-spacing:.1em;opacity:.85}
.trap{font-size:7.4pt;color:#a4501a;margin-top:1.2mm;line-height:1.45}
.trap:before{content:"⚠ ";font-weight:700}

.side{display:flex;gap:3mm;margin-top:3mm}
.strip{display:flex;gap:3mm;border-top:1px solid #e6e2d9;padding-top:2mm;margin-top:2mm}
.strip>div{flex:1}
.strip h3{font-size:7.6pt;color:#0d6b64;letter-spacing:.06em;margin-bottom:.8mm}
.strip p{font-size:7.3pt;color:#444;line-height:1.5}
.side .box{flex:1;border:1px dashed #c9c4b8;border-radius:2mm;padding:2.4mm 2.8mm}
.side h3{font-size:8pt;color:#0d6b64;margin-bottom:1mm;letter-spacing:.05em}
.side p{font-size:7.4pt;color:#444;line-height:1.62}
.side .no{color:#a4501a}
.foot{margin-top:auto;padding-top:2mm;border-top:1px solid #e6e2d9;font-size:6.8pt;color:#999;
  display:flex;justify-content:space-between}
@media print{
  @page{size:A4 portrait;margin:0}
  body{background:#fff}
  .a4{margin:0;page-break-after:always;box-shadow:none}
  .a4:last-child{page-break-after:auto}
}
"""


def q_block(q):
    steps = "".join(f"<li>{s}</li>" for s in q["steps"])
    return f"""<div class="q">
  <div class="qh"><span class="rk">押 {q['rank']}</span><span class="no">{q['no']}</span>
    <span class="ti">{q['title']}</span><span class="sc">§{q['sec']}</span></div>
  <div class="why">{q['why']}</div>
  <div class="core">{q['core']}</div>
  <ol>{steps}</ol>
  <div class="ans"><b>ANS</b><span>{q['ans']}</span></div>
  <div class="trap">{q['trap']}</div>
</div>"""


terms_html = "".join(f'<div class="trow"><b>{a}</b><span>{b}</span></div>' for a, b in TERMS)

page1 = f"""<div class="a4">
  <div class="shead">
    <div><div class="tagline">EM CH.4 · ELECTROSTATICS</div><h1>考前兩頁：翻譯 + 押題 5 題</h1></div>
    <div class="meta">12/07（一）10:10–11:00　50 分鐘<br>範圍 §4-1 ~ §4-6　題目為英文</div>
  </div>

  <h2 class="sec">A. 中英對照 <em>　考卷前半面多半考這個 —— 兩邊都要會，中翻英、英翻中都可能</em></h2>
  <div class="tcols">{terms_html}</div>
  <div class="note"><b>句型提示：</b>「… is defined as …」→「…定義為…」；「Find / Determine / Obtain …」→「求…」；
  「… in the region …」→「在…區域內的…」；「with respect to the origin」→「相對於原點」。</div>

  <h2 class="sec" style="margin-top:4mm">B. 押題（順位＝我認為出現的機率）</h2>
  {q_block(PICKS[0])}
  {q_block(PICKS[1])}
  <div class="strip">
    <div><h3>常數</h3><p>ε<sub>0</sub> = 8.854×10<sup>−12</sup> F/m<br>k = 1/4πε<sub>0</sub> = 9×10<sup>9</sup><br>e = 1.6×10<sup>−19</sup> C</p></div>
    <div><h3>單位換算</h3><p>μC → ×10<sup>−6</sup>　nC → ×10<sup>−9</sup>　mC → ×10<sup>−3</sup><br>cm → ×10<sup>−2</sup>　mm → ×10<sup>−3</sup><br>S/m = 1/(Ω·m)</p></div>
    <div><h3>代數字前的三件事</h3><p>① 全部換成 SI（m、C、V）<br>② 半徑還是直徑看清楚<br>③ 答案要有方向或正負號</p></div>
  </div>
  <div class="foot"><span>Fundamentals of Applied Electromagnetics, 8e, Ch.4</span><span>1 / 2</span></div>
</div>"""

page2 = f"""<div class="a4">
  <div class="shead" style="border-color:#d8d3c7">
    <div><div class="tagline">PRIORITY 3 – 5</div><h1>押題續：後三題＋備位</h1></div>
    <div class="meta">每題約 8–10 分鐘　先寫公式再代數字</div>
  </div>
  {q_block(PICKS[2])}
  {q_block(PICKS[3])}
  {q_block(PICKS[4])}

  <div class="strip">
    <div><h3>50 分鐘怎麼分</h3><p><b>0–5</b> 翻譯（先寫，穩拿）　<b>5–14</b> 4.11　<b>14–24</b> 4.27　<b>24–34</b> 4.1　<b>34–44</b> 4.32　<b>44–50</b> 4.45＋檢查</p></div>
  </div>

  <div class="side">
    <div class="box"><h3>備位（若前面那題被換掉）</h3>
      <p><b>4.13</b> 反解 q<sub>2</sub>：令 E<sub>y1</sub>+E<sub>y2</sub>=0 → −94.7 μC<br>
      <b>4.30</b> 四電荷電位：V=Σkq/R；x=a/2 → 0.55Q/πε<sub>0</sub>a<br>
      <b>4.23</b> 散度＋通量：ρ<sub>v</sub>=y³z³，Q=32 C（兩路一致）<br>
      <b>4.39</b> 電位差：(ρ<sub>ℓ</sub>/2πε<sub>0</sub>)ln(r<sub>B</sub>/r<sub>A</sub>) → −117 V</p></div>
    <div class="box"><h3 class="no">這幾題先不要花時間</h3>
      <p><b>4.19</b> 純證明（寫對稱性即可，佔分少）<br>
      <b>4.34 / 4.37</b> 長推導，ln 整理容易錯<br>
      <b>4.17</b> ρ<sub>s</sub>∝r² 的重積分，代換不熟會卡<br>
      <b>4.15</b> 圓弧分量積分，容易符號錯<br>
      <b>4.9</b> 特殊密度 −cr²，題型冷門</p></div>
    <div class="box"><h3>如果只考 4 題</h3>
      <p>4-2 或 4-6 最可能被併掉（或縮成小題）。<br>
      優先順序改成：<b>4.11 → 4.27 → 4.32 → 4.1</b>，<br>
      4.45 只背「R = L/σA、A = π(b²−a²)」一行就夠。<br>
      翻譯半面先把 28 個名詞掃過一次，不會的空著最後再回來。</p></div>
  </div>
  <div class="strip" style="margin-top:3mm">
    <div><h3>交卷前 60 秒自問</h3><p>
      ① 高斯面選對形狀了嗎（球／柱／面）？<br>
      ② 殼的 Q<sub>enc</sub> 用 π(r²−a²)L 了嗎？<br>
      ③ 水平距離是半對角線，不是邊長吧？</p></div>
    <div><h3>　</h3><p>
      ④ V 是純量，「直接加」沒錯吧？<br>
      ⑤ E = −dV/dz 的負號還在嗎？<br>
      ⑥ 每個數字都換成 m / C / V 了嗎？</p></div>
    <div><h3>　</h3><p>
      ⑦ 答案寫了方向（ẑ、徑向、逆 E）嗎？<br>
      ⑧ 數量級合理嗎（kV/m、mΩ、μC）？<br>
      <b>先寫公式，再代數字 —— 公式對就有部分分。</b></p></div>
  </div>

  <div class="foot"><span>押題是機率判斷，不是保證 —— 至少把 5 題的「第一步」練到反射</span><span>2 / 2</span></div>
</div>"""

html = f"""<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<title>電磁學 Ch.4 考前兩頁（翻譯＋押題）</title>
<style>{CSS}</style></head>
<body>{page1}{page2}</body></html>"""

io.open(OUT, "w", encoding="utf-8").write(html)
print("written", OUT, len(html))
