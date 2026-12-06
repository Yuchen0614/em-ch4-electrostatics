# -*- coding: utf-8 -*-
"""內容資料：六大節 + 19 題"""
from assets import figs


def fr(n, d):
    return f'<span class="fr"><span class="nu">{n}</span><span class="de">{d}</span></span>'


def il(sup, sub):
    return f'<span class="il"><span>{sup}</span><span>{sub}</span></span>'


# ============================ 六大節 ============================
SECTIONS = [
    dict(
        id="s1", num="4-1", title="Maxwell's Equations（靜電版）",
        lead="靜電＝不隨時間變。四條 Maxwell 只剩下兩條，但這兩條是後面全部的根。",
        body=f"""
        <p>考卷不會叫你「寫出 Maxwell 方程式」然後給很多分，但你<b>每一題</b>都在用它：</p>
        <div class="eq b">∮<sub>S</sub> <b>D</b>·d<b>s</b> = Q<sub>enc</sub>　（積分）　　∇·<b>D</b> = ρ<sub>v</sub>　（微分）　← Gauss's law</div>
        <div class="eq b">∮<sub>C</sub> <b>E</b>·d<b>l</b> = 0　　　　　　　∇×<b>E</b> = 0　← 靜電場是保守場</div>
        <p><b>兩個材料常數</b>：ε<sub>0</sub> = 8.854×10<sup>−12</sup> F/m，
        k = 1/(4πε<sub>0</sub>) ≈ 9×10<sup>9</sup>（考場直接用 9×10<sup>9</sup> 就好算）。
        <b>D</b> = ε<b>E</b>，ε = ε<sub>r</sub>ε<sub>0</sub>。</p>
        <p class="pit">常錯：把 <b>E</b> 和 <b>D</b> 混在一起。E 單位 V/m、D 單位 C/m²。在真空／空氣裡 D = ε₀E，數值差 8.85×10⁻¹² 倍。</p>
        """,
        fig=None,
    ),
    dict(
        id="s2", num="4-2", title="電荷與電流分佈",
        lead="這一節只考一件事：把密度積起來變成總量。四題裡有三題是純積分。",
        body=f"""
        <p><b>四種密度</b>：點電荷 q、線 ρ<sub>ℓ</sub>（C/m）、面 ρ<sub>s</sub>（C/m²）、體 ρ<sub>v</sub>（C/m³）。</p>
        <div class="eq b">Q = ∫<sub>V</sub> ρ<sub>v</sub> dυ = ∫<sub>S</sub> ρ<sub>s</sub> ds = ∫<sub>L</sub> ρ<sub>ℓ</sub> dl　　　　I = ∫<sub>S</sub> <b>J</b>·d<b>s</b>，　<b>J</b> = ρ<sub>v</sub><b>u</b></div>
        <p><b>考場上唯一要背的是 dυ 長什麼樣</b>（下面這張圖就是全部）：</p>
        <p>直角 dυ = dx dy dz　｜　圓柱 dυ = r dr dφ dz　｜　球 dυ = R² sin θ dR dθ dφ</p>
        <p>球座標的 θ 是「從 z 軸量下來的角度」，0 ≤ θ ≤ π。「圓頂錐（round-top cone）」= θ 只到某個上限，其他照常。
        如果密度可以分成 f(x)g(y)h(z)，就把三重積分拆成三個單積分相乘，30 秒算完。</p>
        <p class="pit">最常見的失分：球座標忘了 sin θ，或把 θ 的上限當成 φ 的上限。ρ<sub>s</sub> 只在「面上」有意義，積的時候用 ds，不要用 dυ。</p>
        """,
        fig=("dv", "三種座標的體積元素 —— 積分前先確認你用對 dυ。球的 φ 是繞 z 軸旋轉、垂直紙面，那一段弧長 = R sinθ dφ"),
    ),
    dict(
        id="s3", num="4-3", title="Coulomb's Law",
        lead="點電荷的場 + 疊加。四題裡有兩題是「對稱讓你只算一個分量」。",
        body=f"""
        <div class="eq b"><b>E</b> = {fr('q', '4πε<sub>0</sub>R²')} <b>[HAT:R]</b>　=　{fr('q(<b>R</b> − <b>R</b>′)', '4πε<sub>0</sub>|<b>R</b> − <b>R</b>′|³')}　　（<b>R</b> = 場點，<b>R</b>′ = 電荷位置）</div>
        <p><b>分布型</b>就把 q 換成 dq = ρ<sub>v</sub>dυ′ / ρ<sub>s</sub>ds′ / ρ<sub>ℓ</sub>dl′ 再積分。方向 <b>[HAT:R]</b> 會隨積分點改變，<b>不能提出積分號</b>。</p>
        <p><b>對稱三招</b>（考試最省時間的地方）：
        ① 對稱軸上的點 → 只有軸向分量留著，垂直分量兩兩抵消；
        ② 圓環／圓盤軸上 → 每個 dq 到 P 距離都一樣，只有 z 分量相加；
        ③ 多電荷 → 先算分量再加，不要直接加大小。</p>
        <p><b>四個要背的結果</b>（推導太慢，考場直接用）：</p>
        <table>
          <tr><th>場源</th><th>電場</th><th>方向／備註</th></tr>
          <tr><td>無限長線 ρ<sub>ℓ</sub></td><td>E = ρ<sub>ℓ</sub> / (2πε<sub>0</sub>r)</td><td>徑向 [HAT:r]，跟 1/r</td></tr>
          <tr><td>無限大面 ρ<sub>s</sub></td><td>E = ρ<sub>s</sub> / (2ε<sub>0</sub>)</td><td>垂直面，<b>與距離無關</b></td></tr>
          <tr><td>圓盤（半徑 a，軸上 h）</td><td>E = (ρ<sub>s</sub>/2ε<sub>0</sub>)[1 − h/√(a²+h²)]</td><td>沿軸，h→0 得 ρ<sub>s</sub>/2ε<sub>0</sub></td></tr>
          <tr><td>圓環（半徑 a，軸上 z）</td><td>E = ρ<sub>ℓ</sub>az / [2ε<sub>0</sub>(a²+z²)<sup>3/2</sup>]</td><td>z=0 時為 0（對稱）</td></tr>
        </table>
        <p class="pit">單位！題目常給 cm、μC。先把 cm → 10⁻² m、μC → 10⁻⁶ C 再代，不然答案會差 10⁶ 倍。R 是「場點減源點」，不是源點減場點（差一個負號＝方向反了）。</p>
        """,
        fig=("superposition", "點電荷疊加：R 是場點，R′ 是電荷位置，真正進公式的是 R − R′"),
    ),
    dict(
        id="s4", num="4-4", title="Gauss's Law",
        lead="有對稱就用高斯，沒對稱才回去做積分。這一節四題，兩題是「一圈就結束」。",
        body=f"""
        <p><b>解題固定四步</b>（照著寫，助教看得懂、你也不會亂）：</p>
        <p>① 看對稱（球／柱／面）→ ② 選一個通過場點的高斯面 → ③ 算面內總電荷 Q<sub>enc</sub> →
        ④ 用 ∮<b>D</b>·d<b>s</b> = Q<sub>enc</sub> 解出 D（再乘 ε 得 E）。</p>
        <p>關鍵：高斯面上的 |<b>D</b>| 必須是常數、且 d<b>s</b> 與 <b>D</b> 平行，左邊才能寫成 D·(面積)。</p>
        <div class="eq b">球：D·4πR² = Q<sub>enc</sub>　｜　柱：D·2πrL = Q<sub>enc</sub>　｜　面：2DA = ρ<sub>s</sub>A</div>
        <p><b>另一種考法：給 D 求 ρ<sub>v</sub></b>（4.23）→ 直接取散度。直角座標：</p>
        <div class="eq b">ρ<sub>v</sub> = ∇·<b>D</b> = ∂D<sub>x</sub>/∂x + ∂D<sub>y</sub>/∂y + ∂D<sub>z</sub>/∂z</div>
        <p>然後 Q = ∫ρ<sub>v</sub>dυ，或 Q = ∮<b>D</b>·d<b>s</b>（六個面各算一次、只留非零的）。<b>兩種算法答案一定一樣</b>，題目通常就要你互相比對。</p>
        <p class="pit">殼層題（1 ≤ r ≤ 3 這種）：Q<sub>enc</sub> 要用「殼的截面積 π(r² − a²)」，不是 πr²。半徑跑到殼外時，Q<sub>enc</sub> 就固定不再變 → D 開始掉 1/r（柱）或 1/R²（球）。</p>
        """,
        fig=("gauss3", "看到什麼對稱，就用什麼形狀的高斯面"),
    ),
    dict(
        id="s5", num="4-5", title="Electric Potential",
        lead="電位是純量，可以直接加 —— 五題裡有三題只要「距離算對、加起來」。",
        body=f"""
        <div class="eq b">V = {fr('q', '4πε<sub>0</sub>R')}　（單點電荷，以無窮遠為 0）　　V<sub>12</sub> = V<sub>1</sub> − V<sub>2</sub> = −∫<sub>1</sub><sup>2</sup> <b>E</b>·d<b>l</b>　　<b>E</b> = −∇V</div>
        <p><b>兩種方向都要會</b>：已知 E → 積分得 V（注意路徑、注意參考點）；已知 V → 微分得 E（比較快，4.32 就是這樣做）。</p>
        <p><b>無限長線的電位</b>（很重要，4.37、4.39 都用它）：不能以無窮遠為 0，改成兩點差</p>
        <div class="eq b">V<sub>12</sub> = {fr('ρ<sub>ℓ</sub>', '2πε<sub>0</sub>')} ln {fr('r<sub>2</sub>', 'r<sub>1</sub>')}　　　r = 到線的<b>垂直</b>距離</div>
        <p>多電荷／連續分布：V = Σ kq/R 或 V = ∫ k dq/R。因為是純量，<b>不用管方向</b>，這是它比 E 好賺分的地方。</p>
        <p class="pit">「以原點為零」的題目（4.37）要自己把常數定掉：先寫單條線的 V = (ρ<sub>ℓ</sub>/2πε<sub>0</sub>)ln(r<sub>0</sub>/r)，再用 V(0,0)=0 解出 r<sub>0</sub>，最後答案裡會留下 √((x∓a)²+y²)。</p>
        """,
        fig=("pot", "電位＝把 +1 C 從無窮遠搬到該點所做的功"),
    ),
    dict(
        id="s6", num="4-6", title="Conductors",
        lead="兩題，全是套公式：一題漂移速度、一題電阻。20 分鐘可以全拿。",
        body=f"""
        <p><b>靜電平衡的導體</b>：內部 E = 0、電荷全在表面、表面外 E 垂直表面（E<sub>t</sub> = 0）、
        表面 D<sub>n</sub> = ρ<sub>s</sub>。這幾句是簡答題的答案，背起來。</p>
        <p><b>有電流時</b>（Ohm's law 的微觀版）：</p>
        <div class="eq b"><b>J</b> = σ<b>E</b>　　<b>u</b><sub>e</sub> = −μ<sub>e</sub><b>E</b>（電子逆向）　　<b>u</b><sub>h</sub> = +μ<sub>h</sub><b>E</b>　　R = {fr('l', 'σA')}</div>
        <p>半導體的導電率要電子＋電洞一起算：σ = e(N<sub>e</sub>μ<sub>e</sub> + N<sub>h</sub>μ<sub>h</sub>)，e = 1.6×10<sup>−19</sup> C。</p>
        <p>非均勻截面（中空圓柱、同心雙層）就用定義：R = V/I = [−∫<b>E</b>·d<b>l</b>] / [∮σ<b>E</b>·d<b>s</b>]，
        最後會變成 l/(σ × 導電截面積)。<b>4.45 就是中空圓柱：A = π(b² − a²)。</b></p>
        <p class="pit">漂移速度的<b>方向</b>是考點：電子 u 與 E 反向、電洞同向。只寫大小會扣分。σ 的單位是 S/m，1 S = 1/Ω。</p>
        """,
        fig=("conductor", "導體棒：E 與 J 同向，電子逆著 E 漂"),
    ),
]

from problems import P, MATHBOX  # 19 題與數學工具箱

# ============================ 英文原題（考試語言）============================
EN_TEXT = {
"4.1": "A cube 2 m on a side is located in the first octant in a Cartesian coordinate system with one of its corners at the origin. Find the total charge contained in the cube if the charge density is given by ρ<sub>v</sub> = xy²e<sup>−2z</sup> (mC/m³).",
"4.3": "Find the total charge contained in a round-top cone defined by R ≤ 2 m and 0 ≤ θ ≤ π/4 given that ρ<sub>v</sub> = 10R²cos²θ (mC/m³).",
"4.7": "If <b>J</b> = <b>[HAT:R]</b>5/R (A/m²), find I through the surface R = 5 m.",
"4.9": "A circular beam of charge of radius a consists of electrons moving with a constant speed u along the +z direction. The beam's axis is coincident with the z axis and the electron charge density is given by ρ<sub>v</sub> = −cr² (C/m³), where c is a constant and r is the radial distance from the axis of the beam. (a) Determine the charge density per unit length. (b) Determine the current crossing the z-plane.",
"4.11": "A square with sides of 2 m has a charge of 40 μC at each of its four corners. Determine the electric field at a point 5 m above the center of the square.",
"4.13": "Charge q<sub>1</sub> = 6 μC is located at (1 cm, 1 cm, 0) and charge q<sub>2</sub> is located at (0, 0, 4 cm). What should q<sub>2</sub> be so that <b>E</b> at (0, 2 cm, 0) has no y component?",
"4.15": "Electric charge is distributed along an arc located in the x–y plane and defined by r = 2 cm and 0 ≤ φ ≤ π/4. If ρ<sub>ℓ</sub> = 5 (μC/m), find <b>E</b> at (0,0,z) and then evaluate it at (a) the origin, (b) z = 5 cm, and (c) z = −5 cm.",
"4.17": "Repeat Example 4-5 for the circular disk of charge of radius a, but in the present case, assume the surface charge density to vary with r as ρ<sub>s</sub> = ρ<sub>s0</sub>r² (C/m²), where ρ<sub>s0</sub> is a constant.",
"4.19": "Three infinite lines of charge, all parallel to the z axis, are located at the three corners of the kite-shaped arrangement shown in Fig. P4.19. If the two right triangles are symmetrical and of equal corresponding sides, show that the electric field is zero at the origin.",
"4.23": "Repeat Problem 4.22 for <b>D</b> = <b>[HAT:x]</b>xy³z³ (C/m²). <span class=\"ref\">[4.22: (a) ρ<sub>v</sub> by applying Eq. (4.26), (b) the total charge Q enclosed in a cube 2 m on a side, located in the first octant with three of its sides coincident with the x, y, and z axes and one of its corners at the origin, and (c) the total charge Q in the cube, obtained by applying Eq. (4.29).]</span>",
"4.25": "The electric flux density inside a dielectric sphere of radius a centered at the origin is given by <b>D</b> = <b>[HAT:R]</b>ρ<sub>0</sub>R (C/m²), where ρ<sub>0</sub> is a constant. Find the total charge inside the sphere.",
"4.27": "An infinitely long cylindrical shell extending between r = 1 m and r = 3 m contains a uniform charge density ρ<sub>v0</sub>. Apply Gauss's law to find <b>D</b> in all regions.",
"4.30": "A square in the x–y plane in free space has a point charge of +Q at corner (a/2, a/2), the same at corner (a/2, −a/2), and a point charge of −Q at each of the other two corners. (a) Find the electric potential at any point P along the x axis. (b) Evaluate V at x = a/2.",
"4.32": "A circular ring of charge of radius a lies in the x–y plane and is centered at the origin. Assume also that the ring is in air and carries a uniform density ρ<sub>ℓ</sub>. (a) Show that the electrical potential at (0,0,z) is given by V = ρ<sub>ℓ</sub>a/[2ε<sub>0</sub>(a²+z²)<sup>1/2</sup>]. (b) Find the corresponding electric field <b>E</b>.",
"4.34": "Find the electric potential V at a location a distance b from the origin in the x–y plane due to a line charge with charge density ρ<sub>ℓ</sub> and of length l. The line charge is coincident with the z axis and extends from z = −l/2 to z = l/2.",
"4.37": "As shown in Fig. P4.37, two infinite lines of charge, both parallel to the z axis, lie in the x–z plane: one with density ρ<sub>ℓ</sub> and located at x = a and the other with density −ρ<sub>ℓ</sub> and located at x = −a. Obtain an expression for the electric potential V(x,y) at a point P = (x,y) relative to the potential at the origin.",
"4.39": "An infinitely long line of charge with uniform density ρ<sub>ℓ</sub> = 9 (nC/m) lies in the x–y plane parallel to the y axis at x = 2 m. Find the potential V<sub>AB</sub> at point A(3 m, 0, 4 m) in Cartesian coordinates with respect to point B(0, 0, 0) by applying the result of Problem 4.33.",
"4.41": "A cylindrical bar of silicon has a radius of 4 mm and a length of 8 cm. If a voltage of 5 V is applied between the ends of the bar and μ<sub>e</sub> = 0.13 (m²/V·s), μ<sub>h</sub> = 0.05 (m²/V·s), N<sub>e</sub> = 1.5×10<sup>16</sup> electrons/m³, and N<sub>h</sub> = N<sub>e</sub>, find the following: (a) the conductivity of silicon, (b) the current I flowing in the bar, (c) the drift velocities u<sub>e</sub> and u<sub>h</sub>, (d) the resistance of the bar, and (e) the power dissipated in the bar.",
"4.45": "Apply the result of Problem 4.44 to find the resistance of a 20 cm long hollow cylinder (Fig. P4.45) made of carbon with σ = 3×10<sup>4</sup> (S/m). <span class=\"ref\">[4.44: a coaxial resistor of length l, inner cylinder radius a with conductivity σ<sub>1</sub>, outer shell a &lt; r &lt; b with σ<sub>2</sub>, capped with conducting plates: R = l/π(σ<sub>1</sub>a² + σ<sub>2</sub>(b² − a²)).]</span>",
}
for _p in P:
    _p["en"] = EN_TEXT.get(_p["no"], "")

# 英文關鍵字對照（考卷用語）
GLOSSARY = [
    ("charge density ρ<sub>v</sub> / ρ<sub>s</sub> / ρ<sub>ℓ</sub>", "體／面／線電荷密度"),
    ("volume / surface / line charge", "體／面／線電荷"),
    ("total charge contained in …", "…內的總電荷（就是做積分）"),
    ("first octant", "第一卦限（x, y, z 都 ≥ 0）"),
    ("round-top cone / conical region", "圓頂錐（球座標 θ 有上限）"),
    ("current through the surface", "通過該面的電流（∮J·ds）"),
    ("per unit length", "每單位長度（→ 線密度）"),
    ("electric field intensity <b>E</b>", "電場強度（V/m）"),
    ("electric flux density <b>D</b>", "電通密度（C/m²）"),
    ("at a point … above the center", "在中心上方某高度處"),
    ("has no y component", "沒有 y 分量 → 分量相加為零"),
    ("electric potential V", "電位（純量）"),
    ("with respect to the potential at the origin", "相對於原點的電位（原點定為 0）"),
    ("relative to / with respect to point B", "相對於 B 點（V<sub>AB</sub> = V<sub>A</sub> − V<sub>B</sub>）"),
    ("conductivity σ", "導電率（S/m）"),
    ("drift velocity", "漂移速度（電子逆向）"),
    ("power dissipated", "消耗功率（P = VI）"),
    ("hollow cylinder", "中空圓柱（A = π(b² − a²)）"),
    ("apply the result of Problem 4.44", "用 4.44 的結果（背下來就好）"),
    ("show that …", "證明題：寫對稱性與理由，不必硬算"),
]
