# -*- coding: utf-8 -*-
"""A4 two-page sheet: translation 28 + picks 9 (based on last-year quiz pattern)"""
import io, os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "sheet.html")

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#e9e7e1;font-family:"Microsoft JhengHei","PingFang TC",sans-serif;
  -webkit-print-color-adjust:exact;print-color-adjust:exact;color:#15171c}
.a4{width:210mm;height:297mm;padding:8mm 10mm 6mm;background:#fff;margin:0 auto 6mm;
  display:flex;flex-direction:column;overflow:hidden}
.shead{display:flex;align-items:flex-end;gap:10px;border-bottom:2px solid #0d6b64;padding-bottom:2.5mm;margin-bottom:3mm}
.shead h1{font-size:14.5pt;letter-spacing:.02em}
.shead .meta{margin-left:auto;text-align:right;font-size:7.4pt;color:#555;line-height:1.5}
.tagline{font-size:7.8pt;color:#0d6b64;font-weight:700;letter-spacing:.12em}
h2.sec{font-size:9.2pt;color:#0d6b64;letter-spacing:.06em;margin:0 0 1.8mm;
  display:flex;align-items:center;gap:6px}
h2.sec:after{content:"";flex:1;height:1px;background:#d8d3c7}
h2.sec em{font-style:normal;font-size:7.2pt;color:#888;font-weight:400;letter-spacing:0}
.tcols{column-count:2;column-gap:5mm;font-size:7.7pt;line-height:1.42}
.trow{display:flex;gap:4px;padding:.55mm 0;border-bottom:.5px dotted #ddd;break-inside:avoid}
.trow b{font-weight:400;font-family:Cambria,Georgia,serif;font-size:8pt;color:#1b1b1f;flex:1}
.trow span{color:#0d6b64;flex:1;text-align:right;font-weight:600}
.qgrid{display:grid;grid-template-columns:1fr 1fr;gap:2.2mm}
.q{border:1px solid #d8d3c7;border-radius:1.8mm;padding:2.2mm 2.4mm;break-inside:avoid}
.q.top{border-color:#d97706;border-width:1.2px}
.qh{display:flex;align-items:baseline;gap:4px;margin-bottom:1mm}
.rk{color:#fff;font-size:6.8pt;font-weight:800;border-radius:1mm;padding:.3mm 1.4mm;background:#d97706}
.rk.r2{background:transparent;color:#a4501a;border:1px solid #a4501a}
.qh .no{font-family:Cambria,Georgia,serif;font-size:10.5pt;font-weight:700;color:#0d6b64}
.qh .ti{font-size:8.2pt;font-weight:700}
.qh .sc{font-size:6.6pt;color:#888;margin-left:auto}
.core{font-family:Cambria,Georgia,serif;font-size:8pt;background:#f2f6f5;border-left:2px solid #0d6b64;
  padding:.9mm 1.6mm;margin-bottom:1.1mm;line-height:1.4}
ol{list-style:none;counter-reset:s}
ol li{position:relative;padding-left:4.2mm;font-size:7.7pt;line-height:1.42;margin-bottom:.3mm;
  font-family:Cambria,Georgia,serif}
ol li:before{position:absolute;left:0;color:#0d6b64;font-size:7.6pt}
ol li:nth-child(1):before{content:"\\2460"}
ol li:nth-child(2):before{content:"\\2461"}
ol li:nth-child(3):before{content:"\\2462"}
ol li:nth-child(4):before{content:"\\2463"}
.ans{display:flex;gap:1.6mm;align-items:baseline;margin-top:1mm;background:#0d6b64;color:#fff;
  border-radius:1mm;padding:.9mm 1.6mm;font-size:8pt;font-family:Cambria,Georgia,serif;line-height:1.4}
.ans b{font-family:"Microsoft JhengHei",sans-serif;font-size:6.6pt;letter-spacing:.08em;opacity:.85;flex:0 0 auto}
.trap{font-size:7pt;color:#a4501a;margin-top:.9mm;line-height:1.38}
.trap:before{content:"\\26A0 ";font-weight:700}
.strip{display:flex;gap:2.6mm;border-top:1px solid #e6e2d9;padding-top:1.8mm;margin-top:2mm}
.strip>div{flex:1}
.strip h3{font-size:7.4pt;color:#0d6b64;letter-spacing:.05em;margin-bottom:.7mm}
.strip p{font-size:7pt;color:#444;line-height:1.5}
.foot{margin-top:auto;padding-top:1.6mm;border-top:1px solid #e6e2d9;font-size:6.6pt;color:#999;
  display:flex;justify-content:space-between}
@media print{
  @page{size:A4 portrait;margin:0}
  body{background:#fff}
  .a4{margin:0;page-break-after:always;box-shadow:none}
  .a4:last-child{page-break-after:auto}
}
"""

TERMS = [
    ("electric field intensity <b>E</b>", "電場強度"),
    ("electric flux density <b>D</b>", "電通密度"),
    ("charge density ρ<sub>v</sub> / ρ<sub>s</sub> / ρ<sub>\u2113</sub>", "體／面／線電荷密度"),
    ("current density <b>J</b>", "電流密度"),
    ("Coulomb's law", "庫侖定律"),
    ("Gauss's law", "高斯定律"),
    ("Gaussian surface", "高斯面"),
    ("divergence", "散度"),
    ("conservative field", "保守場"),
    ("electric potential V", "電位"),
    ("potential difference", "電位差"),
    ("equipotential", "等位面"),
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
    ("first octant", "第一卦限"),
    ("round-top cone", "圓頂錐"),
    ("hollow cylinder", "中空圓柱"),
    ("per unit length", "單位長度"),
]

Q = [
    dict(rk="1", r2=False, no="4.11", sec="4-3", ti="四電荷對稱疊加",
         core="E = Σkq<b>R̂</b>/R² → 對稱只剩軸向 ×(5/R)",
         steps=["R = √((√2)²+5²) = √27 = 5.196（半對角線 √2）",
                "每顆軸向分量 = kQ/R² × 5/R",
                "×4：4×9×10⁹×40×10⁻⁶/27 × 5/5.196"],
         ans="<b>E</b> = ẑ 51.2 kV/m（↑）",
         trap="水平距離是半對角線 √2 m。"),
    dict(rk="2", r2=False, no="4.27", sec="4-4", ti="圓柱殼分三區",
         core="D·2πrL = Q<sub>enc</sub>，Q<sub>enc</sub> 用殼體積 π(r²−1)L",
         steps=["r&lt;1：空 → Q<sub>enc</sub>=0 → D = 0",
                "1≤r≤3：D = r̂ ρ<sub>v0</sub>(r²−1)/2r",
                "r≥3：D = r̂ 4ρ<sub>v0</sub>/r"],
         ans="D = 0｜r̂ρ<sub>v0</sub>(r²−1)/2r｜r̂4ρ<sub>v0</sub>/r",
         trap="三區都要寫；殼體積不是 πr²L。"),
    dict(rk="3", r2=False, no="4.1", sec="4-2", ti="立方體總電荷",
         core="Q = ∫ρ<sub>v</sub>dυ，可分離 → 三積分相乘",
         steps=["∫x dx=2｜∫y²dy=8/3｜∫e<sup>−2z</sup>dz=0.491",
                "2 × 2.667 × 0.491"],
         ans="Q = 2.62 mC",
         trap="上下限都 0→2 才能拆。"),
    dict(rk="4", r2=False, no="4.32", sec="4-5", ti="圓環：先 V 再 E",
         core="V=Σkq/R（等距直接乘）→ E=−dV/dz",
         steps=["V = k·2πaρ<sub>ℓ</sub>/√(a²+z²)",
                "= ρ<sub>ℓ</sub>a/[2ε<sub>0</sub>√(a²+z²)]",
                "E<sub>z</sub> = −dV/dz（負負得正）"],
         ans="V = ρ<sub>ℓ</sub>a/2ε<sub>0</sub>√(a²+z²)；E = ẑρ<sub>ℓ</sub>az/2ε<sub>0</sub>(a²+z²)<sup>3/2</sup>",
         trap="z=0 時 E=0 可驗算。"),
    dict(rk="5", r2=False, no="4.45", sec="4-6", ti="中空圓柱＋4.41(c)",
         core="R = L/σA，A = π(b²−a²)｜u = ±μE",
         steps=["A = π(0.03²−0.02²) = 1.571×10⁻³",
                "R = 0.2/(3×10⁴×1.571×10⁻³)",
                "4.41(c)：E=62.5 → u<sub>e</sub>=−8.125、u<sub>h</sub>=+3.125"],
         ans="R ≈ 4.2 mΩ；u<sub>e</sub>=−8.125、u<sub>h</sub>=+3.125 m/s",
         trap="半徑不是直徑；電子逆 E。"),
    dict(rk="6", r2=True, no="4.3", sec="4-2", ti="圓頂錐（球座標）",
         core="dυ = R²sinθ dR dθ dφ",
         steps=["Q = ∫∫∫ 10R²cos²θ·R²sinθ",
                "∫R⁴dR=6.4｜(1−cos³45°)/3=0.2155｜2π",
                "10×6.4×0.2155×6.28"],
         ans="Q = 86.65 mC",
         trap="θ 上限 π/4；∫cos²θsinθdθ = −cos³θ/3。"),
    dict(rk="7", r2=True, no="4.13", sec="4-3", ti="反解電荷量",
         core="令 E<sub>y1</sub>+E<sub>y2</sub> = 0 解 q<sub>2</sub>",
         steps=["R<sub>1</sub>=(−1,1,0)cm｜R<sub>2</sub>=(0,2,−4)cm",
                "E<sub>y1</sub> = kq<sub>1</sub>·0.01/(0.01414)³ = 1.91×10⁸",
                "q<sub>2</sub> = −E<sub>y1</sub>·(0.04472)³/(k·0.02)"],
         ans="q<sub>2</sub> ≈ −94.7 μC",
         trap="cm 換 m；只管 y 分量。"),
    dict(rk="8", r2=True, no="4.23", sec="4-4", ti="散度＋通量互驗",
         core="ρ<sub>v</sub> = ∇·<b>D</b>　↔　Q = ∮<b>D</b>·d<b>s</b>",
         steps=["ρ<sub>v</sub> = ∂(xy³z³)/∂x = y³z³",
                "Q = 2×(2⁴/4)×(2⁴/4) = 32",
                "只有 x=2 面通量：∫∫2y³z³ = 32"],
         ans="ρ<sub>v</sub>=y³z³；Q = 32 C（兩路一致）",
         trap="兩種都要算，一致才是重點。"),
    dict(rk="9", r2=True, no="4.30", sec="4-5", ti="四電荷電位",
         core="V = Σkq/R（純量直接加）",
         steps=["R<sub>1</sub>=√((x−a/2)²+a²/4)，R<sub>2</sub>=√((x+a/2)²+a²/4)",
                "V = 2kQ(1/R<sub>1</sub>−1/R<sub>2</sub>)",
                "x=a/2：R<sub>1</sub>=a/2、R<sub>2</sub>=a√5/2"],
         ans="V = 0.55 Q/πε<sub>0</sub>a",
         trap="+Q 正下方那一項（a/2）別漏。"),
]

def q_block(q):
    steps = "".join("<li>%s</li>" % s for s in q["steps"])
    rkcls = "rk" if not q["r2"] else "rk r2"
    top = " top" if not q["r2"] else ""
    return ('<div class="q%s">'
            '<div class="qh"><span class="%s">%s</span><span class="no">%s</span>'
            '<span class="ti">%s</span><span class="sc">§%s</span></div>'
            '<div class="core">%s</div>'
            '<ol>%s</ol>'
            '<div class="ans"><b>ANS</b><span>%s</span></div>'
            '<div class="trap">%s</div>'
            '</div>') % (top, rkcls, q["rk"], q["no"], q["ti"], q["sec"],
                         q["core"], steps, q["ans"], q["trap"])

terms_html = "".join('<div class="trow"><b>%s</b><span>%s</span></div>' % (a, b) for a, b in TERMS)
p1qs = "".join(q_block(q) for q in Q[:4])
p2qs = "".join(q_block(q) for q in Q[4:])

page1 = ('<div class="a4">'
 '<div class="shead"><div><div class="tagline">EM CH.4 &middot; 12/07 10:10</div>'
 '<h1>考前兩頁：翻譯 28 ＋ 押題 9（依上屆考古規律）</h1></div>'
 '<div class="meta">規律：每節至少一題｜同節常出兩題<br>預估 6~9 題、一題 6~7 分鐘</div></div>'
 '<h2 class="sec">A. 中英對照　<em>半面翻譯用 —— 兩向都要會</em></h2>'
 '<div class="tcols">' + terms_html + '</div>'
 '<h2 class="sec" style="margin-top:2.6mm">B. 押題　<em>橘框＝第一輪必練；白框＝二輪</em></h2>'
 '<div class="qgrid">' + p1qs + '</div>'
 '<div class="strip">'
 '<div><h3>常數</h3><p>ε<sub>0</sub>=8.854×10<sup>−12</sup> F/m<br>k=1/4πε<sub>0</sub>=9×10<sup>9</sup><br>e=1.6×10<sup>−19</sup> C</p></div>'
 '<div><h3>單位</h3><p>μC→10<sup>−6</sup>｜nC→10<sup>−9</sup>｜mC→10<sup>−3</sup><br>cm→10<sup>−2</sup>｜mm→10<sup>−3</sup><br>S/m=1/(Ω·m)</p></div>'
 '<div><h3>代數字前三件事</h3><p>① 全換 SI（m、C、V）<br>② 半徑還是直徑<br>③ 答案要有方向／正負</p></div>'
 '</div>'
 '<div class="foot"><span>Fundamentals of Applied Electromagnetics, 8e, Ch.4</span><span>1 / 2</span></div>'
 '</div>')

page2 = ('<div class="a4">'
 '<div class="shead" style="border-color:#d8d3c7">'
 '<div><div class="tagline">押 5 – 9 ＋ 備戰</div><h1>二輪題＆時間分配</h1></div>'
 '<div class="meta">第一輪沒時間就跳過二輪<br>二輪的重點是「第一步」</div></div>'
 '<div class="qgrid">' + p2qs + '</div>'
 '<div class="strip">'
 '<div><h3>50 分鐘分配</h3><p><b>0–5</b> 翻譯（先拿穩）　<b>5–12</b> 押1　<b>12–19</b> 押2　<b>19–26</b> 押3　<b>26–33</b> 押4　<b>33–40</b> 押5　<b>40–50</b> 二輪題或檢查</p></div>'
 '</div>'
 '<div class="strip">'
 '<div><h3>規律依據（上屆考古）</h3><p>① 每節至少一題星號（四場全中）　② 同節整批出（2-6 出三題、3-1 出五題）　③ 題量 5→9→11 遞增 → 本卷估 6~9 題　④ 範圍重疊的節原題重出　⑤ 不考 Smith Chart 型操作題</p></div>'
 '</div>'
 '<div class="strip">'
 '<div><h3>交卷前 60 秒</h3><p>① 高斯面形狀對嗎　② 殼的 Q<sub>enc</sub>=π(r²−a²)L　③ 水平距離=半對角線　④ V 純量直接加　⑤ E=−dV/dz 負號　⑥ 單位全換 SI　⑦ 方向／正負寫了　⑧ 數量級合理（kV/m、mΩ、μC）</p></div>'
 '</div>'
 '<div class="foot"><span>押題是機率不是保證 —— 第一步對通常就有一半分</span><span>2 / 2</span></div>'
 '</div>')

html = ('<!DOCTYPE html><html lang="zh-Hant"><head><meta charset="utf-8">'
        '<title>電磁學 Ch.4 考前兩頁（押題 9）</title>'
        '<style>' + CSS + '</style></head><body>' + page1 + page2 + '</body></html>')

io.open(OUT, "w", encoding="utf-8").write(html)
print("written", OUT, len(html))
