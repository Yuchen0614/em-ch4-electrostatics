# -*- coding: utf-8 -*-
"""手繪風 SVG 圖：座標元素、場源、高斯面、導體"""

INK = "var(--ink2)"; ACC = "var(--acc)"; MUT = "var(--muted)"
AMB = "var(--amber)"; LN = "var(--line2)"; STAR = "var(--star)"
FILL = "var(--acc-l)"


def _t(x, y, s, size=9, fill=None, anchor="middle", weight="400", style=""):
    size = round(size * 1.18, 2)
    fill = fill or INK
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-family="var(--sans)" {style}>{s}</text>')


def dv():
    """三種座標的體積元素"""
    s = ['<svg viewBox="0 0 700 205" width="700">']
    # ================= (a) 直角 =================
    s.append('<g transform="translate(6,4)">')
    s.append(_t(110, 14, "(a) 直角", 10, ACC, "middle", "700"))
    # 大方塊
    s.append(f'<path d="M40 150 L112 150 L112 92 L40 92 Z" fill="none" stroke="{LN}"/>')
    s.append(f'<path d="M40 92 L70 74 L142 74 L112 92" fill="none" stroke="{LN}"/>')
    s.append(f'<path d="M112 150 L142 132 L142 74" fill="none" stroke="{LN}"/>')
    s.append(f'<path d="M40 150 L70 132 L142 132 M70 132 L70 74" fill="none" stroke="{LN}" stroke-dasharray="3 3"/>')
    # 體積元素（左下角小方塊）
    s.append(f'<path d="M40 150 L64 150 L64 126 L40 126 Z" fill="{ACC}" opacity=".28" stroke="{ACC}" stroke-width="1.1"/>')
    s.append(f'<path d="M40 126 L56 116 L80 116 L64 126" fill="{ACC}" opacity=".42" stroke="{ACC}" stroke-width="1.1"/>')
    s.append(f'<path d="M64 150 L80 140 L80 116" fill="{ACC}" opacity=".42" stroke="{ACC}" stroke-width="1.1"/>')
    # 軸
    s.append(f'<path d="M34 156 L180 156" stroke="{MUT}" stroke-width="1"/><path d="M186 156 l-8-3.5 v7z" fill="{MUT}"/>')
    s.append(f'<path d="M34 156 L34 52" stroke="{MUT}" stroke-width="1"/><path d="M34 46 l-3.5 8 h7z" fill="{MUT}"/>')
    s.append(f'<path d="M34 156 L84 122" stroke="{MUT}" stroke-width="1" stroke-dasharray="0"/><path d="M89 119 l-8.5 1 4 6z" fill="{MUT}"/>')
    s.append(_t(190, 159, "x", 9.5, MUT, "start", "700", 'font-style="italic"'))
    s.append(_t(34, 42, "z", 9.5, MUT, "middle", "700", 'font-style="italic"'))
    s.append(_t(92, 116, "y", 9.5, MUT, "start", "700", 'font-style="italic"'))
    # dx dy dz 標註
    s.append(f'<path d="M40 145 L64 145" stroke="{ACC}" stroke-width="2"/>')
    s.append(_t(52, 166, "dx", 9.5, ACC, "middle", "700"))
    s.append(f'<path d="M66 148 L82 138" stroke="{ACC}" stroke-width="2"/>')
    s.append(_t(87, 152, "dy", 9.5, ACC, "start", "700"))
    s.append(f'<path d="M86 138 L86 116" stroke="{ACC}" stroke-width="2"/>')
    s.append(_t(76, 126, "dz", 9.5, ACC, "end", "700"))
    s.append(_t(110, 194, "dυ = dx dy dz", 11, INK, "middle", "700"))
    s.append("</g>")
    # ================= (b) 圓柱 =================
    s.append('<g transform="translate(228,4)">')
    s.append(_t(107, 14, "(b) 圓柱", 10, ACC, "middle", "700"))
    cx, ry, r = 100, 15, 52
    s.append(f'<ellipse cx="{cx}" cy="58" rx="{r}" ry="{ry}" fill="none" stroke="{LN}"/>')
    s.append(f'<path d="M{cx-r} 58 L{cx-r} 152 M{cx+r} 58 L{cx+r} 152" stroke="{LN}" fill="none"/>')
    s.append(f'<path d="M{cx-r} 152 A{r} {ry} 0 0 0 {cx+r} 152" fill="none" stroke="{LN}"/>')
    s.append(f'<path d="M{cx-r} 58 A{r} {ry} 0 0 0 {cx+r} 58" fill="none" stroke="{LN}" stroke-dasharray="3 3"/>')
    # 楔形（0° → -55°）
    s.append(f'<path d="M{cx} 58 L{cx+r} 58 A{r} {ry} 0 0 0 {cx+r*0.574:.1f} {58-ry*0.819:.1f} Z" fill="{ACC}" opacity=".35" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M{cx+r} 58 L{cx+r} 152 A{r} {ry} 0 0 1 {cx+r*0.574:.1f} {152-ry*0.819:.1f} L{cx+r*0.574:.1f} {58-ry*0.819:.1f} Z" fill="{ACC}" opacity=".35" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M{cx} 152 L{cx+r} 152 A{r} {ry} 0 0 0 {cx+r*0.574:.1f} {152-ry*0.819:.1f} Z" fill="{ACC}" opacity=".35" stroke="{ACC}" stroke-width="1"/>')
    # r / dφ / dz
    s.append(f'<path d="M{cx} 58 L{cx+r} 58" stroke="{AMB}" stroke-width="1.6"/><path d="M{cx+r+4} 58 l-7-3 v6z" fill="{AMB}"/>')
    s.append(_t(cx+28, 52, "r", 10, AMB, "middle", "700", 'font-style="italic"'))
    s.append(f'<path d="M{cx+26} 62 A26 {ry*26/r:.1f} 0 0 0 {cx+26*0.574:.1f} {58-ry*26/r*0.819:.1f}" fill="none" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(_t(cx+16, 34, "dφ", 9.5, ACC, "middle", "700", 'font-style="italic"'))
    s.append(f'<path d="M{cx-r-14} 66 L{cx-r-14} 144" stroke="{MUT}" stroke-width="1"/><path d="M{cx-r-14} 60 l-3 8 h6z" fill="{MUT}"/><path d="M{cx-r-14} 150 l-3-8 h6z" fill="{MUT}"/>')
    s.append(_t(cx-r-20, 108, "dz", 9.5, MUT, "end", "700"))
    s.append(_t(107, 194, "dυ = r dr dφ dz", 11, INK, "middle", "700"))
    s.append("</g>")
    # ================= (c) 球 =================
    s.append('<g transform="translate(452,4)">')
    s.append(_t(107, 14, "(c) 球", 10, ACC, "middle", "700"))
    ox, oy, R = 100, 104, 54
    s.append(f'<circle cx="{ox}" cy="{oy}" r="{R}" fill="none" stroke="{LN}"/>')
    s.append(f'<ellipse cx="{ox}" cy="{oy}" rx="{R}" ry="16" fill="none" stroke="{LN}" stroke-dasharray="3 3"/>')
    s.append(f'<ellipse cx="{ox}" cy="{oy-17}" rx="{R*0.79:.1f}" ry="13" fill="none" stroke="{LN}" stroke-dasharray="3 3"/>')
    # 楔形 40° ~ 90°
    p1 = (ox, oy - R)
    p2 = (ox + R*0.643, oy - R*0.766)
    s.append(f'<path d="M{ox} {oy} L{p1[0]} {p1[1]} A{R} {R} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z" fill="{ACC}" opacity=".33" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M{ox} {oy} L{p1[0]} {p1[1]}" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(f'<path d="M{ox} {oy} L{p2[0]:.1f} {p2[1]:.1f}" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(_t(ox-6, oy-R+16, "R", 10.5, ACC, "end", "700", 'font-style="italic"'))
    s.append(f'<path d="M{ox} {oy-30} A30 30 0 0 1 {ox+30*0.643:.1f} {oy-30*0.766:.1f}" fill="none" stroke="{AMB}" stroke-width="1.2"/>')
    s.append(_t(ox+22, oy-22, "dθ", 9.5, AMB, "start", "700", 'font-style="italic"'))
    s.append(_t(ox, 194, "dυ = R² sinθ dR dθ dφ", 11, INK, "middle", "700"))
    s.append("</g>")
    s.append("</svg>")
    return "".join(s)


def superposition():
    """點電荷疊加的向量圖 R - R'"""
    s = ['<svg viewBox="0 0 430 185" width="430">']
    s.append(f'<path d="M40 155 L40 30" stroke="{MUT}" stroke-width="1"/><path d="M40 25 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(f'<path d="M35 155 L150 155" stroke="{MUT}" stroke-width="1"/><path d="M155 155 l-7-3.5 v7z" fill="{MUT}"/>')
    s.append(_t(30, 30, "z", 9, MUT, "end", "700", 'font-style="italic"'))
    s.append(_t(158, 159, "y", 9, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<circle cx="40" cy="155" r="2.5" fill="{INK}"/>')
    # R' to charge, R to P
    s.append(f'<circle cx="120" cy="70" r="5" fill="{AMB}"/>')
    s.append(_t(120, 58, "qᵢ", 10, AMB, "middle", "700"))
    s.append(f'<path d="M40 155 L120 70" stroke="{MUT}" stroke-width="1.2" stroke-dasharray="4 3"/>')
    s.append(_t(66, 122, "R′ᵢ", 9, MUT, "middle", "700", 'font-style="italic"'))
    s.append(f'<circle cx="320" cy="45" r="4" fill="{ACC}"/>')
    s.append(_t(336, 44, "P（場點）", 9.5, ACC, "start", "700"))
    s.append(f'<path d="M40 155 L320 45" stroke="{ACC}" stroke-width="1.4"/>')
    s.append(f'<path d="M320 45 l-11 2 5 8z" fill="{ACC}"/>')
    s.append(_t(196, 96, "R", 11, ACC, "middle", "700", 'font-style="italic"'))
    s.append(f'<path d="M120 70 L320 45" stroke="{STAR}" stroke-width="1.8"/>')
    s.append(f'<path d="M320 45 l-11 2 5 8z" fill="{STAR}"/>')
    s.append(_t(226, 48, "R − R′ᵢ", 10, STAR, "middle", "700", 'font-style="italic"'))
    s.append(_t(215, 176, "E = Σ k qᵢ (R−R′ᵢ)/|R−R′ᵢ|³　→ 向量相加，先算分量", 9.6, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def gauss3():
    """三種對稱 → 三種高斯面"""
    s = ['<svg viewBox="0 0 500 175" width="500">']
    # 球
    s.append('<g transform="translate(10,18)">')
    s.append(f'<circle cx="70" cy="62" r="34" fill="none" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    s.append(f'<circle cx="70" cy="62" r="16" fill="{FILL}" stroke="{INK}" stroke-width="1"/>')
    for a in (200, 260, 320, 20, 80, 140):
        import math
        x1 = 70 + 16 * math.cos(math.radians(a)); y1 = 62 + 16 * math.sin(math.radians(a))
        x2 = 70 + 34 * math.cos(math.radians(a)); y2 = 62 + 34 * math.sin(math.radians(a))
        s.append(f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{MUT}" stroke-width=".8" stroke-dasharray="2 2"/>')
    s.append(_t(70, 122, "∮D·ds = Q = D·4πR²", 9.2, INK, "middle", "700"))
    s.append(_t(70, 142, "球：D = Q/4πR²", 9.2, ACC, "middle", "700"))
    s.append(_t(70, 6, "① 球對稱", 9.5, ACC, "middle", "700"))
    s.append("</g>")
    # 柱
    s.append('<g transform="translate(175,18)">')
    s.append(f'<path d="M60 16 L60 108" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M104 16 L104 108" stroke="{ACC}" stroke-width="1.4" stroke-dasharray="5 3"/>')
    s.append(f'<ellipse cx="82" cy="16" rx="22" ry="7" fill="none" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<ellipse cx="82" cy="108" rx="22" ry="7" fill="none" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M82 16 L82 108" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(_t(92, 66, "ρℓ", 9.5, AMB, "start", "700"))
    s.append(_t(82, 122, "∮D·ds = D·2πrL = ρℓL", 9.2, INK, "middle", "700"))
    s.append(_t(82, 142, "柱：D = ρℓ/2πr", 9.2, ACC, "middle", "700"))
    s.append(_t(82, 6, "② 圓柱對稱", 9.5, ACC, "middle", "700"))
    s.append("</g>")
    # 面/平板
    s.append('<g transform="translate(340,18)">')
    s.append(f'<path d="M8 52 L156 52" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(_t(150, 44, "ρs", 9.5, AMB, "end", "700"))
    s.append(f'<path d="M14 22 L150 22" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M14 82 L150 82" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M14 22 L14 82" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M150 22 L150 82" stroke="{ACC}" stroke-width="1.3" stroke-dasharray="5 3"/>')
    s.append(f'<path d="M82 52 L82 20" stroke="{MUT}" stroke-width="1"/><path d="M82 16 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(88, 32, "n̂", 8.5, MUT, "start", "700"))
    s.append(_t(82, 122, "∮D·ds = 2DA = ρs·A", 9.2, INK, "middle", "700"))
    s.append(_t(82, 142, "面：D = ρs/2（兩側）", 9.2, ACC, "middle", "700"))
    s.append(_t(82, 6, "③ 平面對稱", 9.5, ACC, "middle", "700"))
    s.append("</g>")
    s.append("</svg>")
    return "".join(s)


def fields_summary():
    """常見場源結果小圖"""
    s = ['<svg viewBox="0 0 500 160" width="500">']
    # 無限長線
    s.append('<g transform="translate(6,16)">')
    s.append(f'<path d="M60 8 L60 112" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(f'<circle cx="60" cy="60" r="26" fill="none" stroke="{LN}" stroke-dasharray="3 3"/>')
    s.append(f'<path d="M60 60 L86 60" stroke="{ACC}" stroke-width="1.4"/><path d="M90 60 l-7-3 v6z" fill="{ACC}"/>')
    s.append(_t(96, 58, "r̂", 9, ACC, "start", "700"))
    s.append(_t(60, 128, "無限長線", 9, MUT, "middle", "700"))
    s.append(_t(60, 142, "E = ρℓ/2πε₀r", 9, INK, "middle", "700"))
    s.append("</g>")
    # 圓盤
    s.append('<g transform="translate(130,16)">')
    s.append(f'<ellipse cx="55" cy="86" rx="42" ry="10" fill="{FILL}" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(f'<path d="M13 86 L13 92 A42 10 0 0 0 97 92 L97 86" fill="none" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M55 86 L55 18" stroke="{MUT}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    s.append(f'<path d="M55 18 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(62, 30, "z = h", 8.5, MUT, "start", "700"))
    s.append(_t(4, 86, "a", 8.5, MUT, "start", "700"))
    s.append(_t(55, 128, "圓盤（軸上）", 9, MUT, "middle", "700"))
    s.append(_t(55, 142, "E=ρs/2ε₀[1−h/√(a²+h²)]", 8.6, INK, "middle", "700"))
    s.append("</g>")
    # 圓環
    s.append('<g transform="translate(258,16)">')
    s.append(f'<ellipse cx="55" cy="80" rx="40" ry="12" fill="none" stroke="{AMB}" stroke-width="2.4"/>')
    s.append(f'<path d="M55 80 L55 18" stroke="{MUT}" stroke-width="1.1" stroke-dasharray="3 3"/>')
    s.append(_t(62, 26, "z", 8.5, MUT, "start", "700"))
    s.append(_t(55, 128, "圓環（軸上）", 9, MUT, "middle", "700"))
    s.append(_t(55, 142, "E=ρℓaz/2ε₀(a²+z²)^{3/2}", 8.6, INK, "middle", "700"))
    s.append("</g>")
    # 無限面
    s.append('<g transform="translate(378,16)">')
    s.append(f'<path d="M6 62 L110 62" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(f'<path d="M40 62 L40 22" stroke="{ACC}" stroke-width="1.3"/><path d="M40 18 l-3.5 7 h7z" fill="{ACC}"/>')
    s.append(f'<path d="M40 62 L40 102" stroke="{ACC}" stroke-width="1.3"/><path d="M40 106 l-3.5-7 h7z" fill="{ACC}"/>')
    s.append(f'<path d="M78 62 L78 22" stroke="{ACC}" stroke-width="1.3"/><path d="M78 18 l-3.5 7 h7z" fill="{ACC}"/>')
    s.append(f'<path d="M78 62 L78 102" stroke="{ACC}" stroke-width="1.3"/><path d="M78 106 l-3.5-7 h7z" fill="{ACC}"/>')
    s.append(_t(58, 128, "無限面", 9, MUT, "middle", "700"))
    s.append(_t(58, 142, "E = ρs/2ε₀（定值）", 9, INK, "middle", "700"))
    s.append("</g>")
    s.append("</svg>")
    return "".join(s)


def conductor():
    """導體棒：E, J, 電子漂移"""
    s = ['<svg viewBox="0 0 460 150" width="460">']
    s.append(f'<rect x="70" y="46" width="290" height="46" rx="3" fill="{FILL}" stroke="{ACC}" stroke-width="1.3"/>')
    s.append(f'<path d="M70 46 L70 92" stroke="{INK}" stroke-width="3"/>')
    s.append(f'<path d="M360 46 L360 92" stroke="{INK}" stroke-width="3"/>')
    s.append(_t(66, 40, "+", 13, ACC, "middle", "700"))
    s.append(_t(364, 40, "−", 15, ACC, "middle", "700"))
    s.append(f'<path d="M92 69 L336 69" stroke="{ACC}" stroke-width="1.5"/>')
    s.append(f'<path d="M342 69 l-9-3.5 v7z" fill="{ACC}"/>')
    s.append(_t(214, 63, "E, J", 10, ACC, "middle", "700"))
    for x in (120, 170, 220, 270, 315):
        s.append(f'<circle cx="{x}" cy="79" r="3.4" fill="none" stroke="{AMB}" stroke-width="1.4"/>')
    s.append(f'<path d="M300 108 L150 108" stroke="{AMB}" stroke-width="1.4"/><path d="M144 108 l9-3.5 v7z" fill="{AMB}"/>')
    s.append(_t(226, 122, "電子 u_e = −μ_e E（逆向）", 9.5, AMB, "middle", "700"))
    s.append(_t(214, 24, "導體內部 E ≠ 0（有電流時）", 9.5, MUT, "middle", "700"))
    s.append(_t(214, 140, "J = σE　→　R = l/(σA)", 10, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def cube():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M40 118 L130 118 L130 42 L40 42 Z" fill="{FILL}" stroke="{ACC}" stroke-width="1.2" opacity=".85"/>')
    s.append(f'<path d="M40 42 L66 26 L156 26 L130 42" fill="none" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M130 42 L156 26 L156 102 L130 118" fill="none" stroke="{ACC}" stroke-width="1"/>')
    s.append(f'<path d="M40 42 L40 26 M40 26 L66 26" stroke="{LN}" stroke-dasharray="3 3" fill="none"/>')
    s.append(_t(85, 134, "2 m", 9, MUT, "middle", "700"))
    s.append(_t(26, 84, "2 m", 9, MUT, "middle", "700"))
    s.append(_t(150, 74, "2 m", 9, MUT, "middle", "700"))
    s.append(f'<circle cx="40" cy="118" r="2.6" fill="{STAR}"/>')
    s.append(_t(30, 132, "O", 9, STAR, "middle", "700"))
    s.append(_t(98, 20, "第一卦限", 9, ACC, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def square4():
    s = ['<svg viewBox="0 0 200 170" width="200">']
    s.append(f'<path d="M45 125 L155 125 L155 45 L45 45 Z" fill="none" stroke="{ACC}" stroke-width="1.2"/>')
    for (x, y) in ((45, 45), (155, 45), (45, 125), (155, 125)):
        s.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{AMB}"/>')
    s.append(_t(38, 43, "40µC", 8, AMB, "end", "700"))
    s.append(_t(162, 43, "40µC", 8, AMB, "start", "700"))
    s.append(_t(38, 128, "40µC", 8, AMB, "end", "700"))
    s.append(_t(162, 128, "40µC", 8, AMB, "start", "700"))
    s.append(f'<path d="M100 125 L100 100" stroke="{LN}" stroke-width="1" stroke-dasharray="3 3"/>')
    s.append(f'<path d="M45 45 L155 125 M155 45 L45 125" stroke="{LN}" stroke-width=".7" stroke-dasharray="2 3"/>')
    s.append(f'<circle cx="100" cy="25" r="3.5" fill="{ACC}"/>')
    s.append(_t(100, 16, "P（+5 m）", 8.5, ACC, "middle", "700"))
    s.append(f'<path d="M100 100 L100 32" stroke="{ACC}" stroke-width="1.3"/><path d="M100 27 l-3.5 7 h7z" fill="{ACC}"/>')
    s.append(_t(108, 74, "5 m", 8.5, MUT, "start", "700"))
    s.append(_t(100, 152, "R = √((√2)²+5²) = √27", 8.6, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def arc():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M30 130 L175 130" stroke="{MUT}" stroke-width="1"/><path d="M180 130 l-7-3 v6z" fill="{MUT}"/>')
    s.append(f'<path d="M30 130 L30 22" stroke="{MUT}" stroke-width="1"/><path d="M30 17 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(22, 26, "y", 8.5, MUT, "end", "700", 'font-style="italic"'))
    s.append(_t(184, 134, "x", 8.5, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<path d="M106 130 A76 76 0 0 0 137 76" fill="none" stroke="{ACC}" stroke-width="2.4"/>')
    s.append(f'<path d="M30 130 L106 130" stroke="{LN}" stroke-dasharray="3 3"/>')
    s.append(_t(70, 124, "r = 2 cm", 8.4, MUT, "middle", "700"))
    s.append(f'<path d="M60 130 A30 30 0 0 0 51 108" fill="none" stroke="{AMB}" stroke-width="1"/>')
    s.append(_t(66, 112, "φ", 8.5, AMB, "start", "700", 'font-style="italic"'))
    s.append(_t(120, 68, "ρℓ = 5 µC/m", 8.4, ACC, "start", "700"))
    s.append(f'<circle cx="30" cy="130" r="3" fill="{STAR}"/>')
    s.append(_t(30, 148, "O（求 E）", 8.6, STAR, "middle", "700"))
    s.append(_t(128, 152, "0 ≤ φ ≤ 45°", 8.6, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def disk():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<ellipse cx="100" cy="122" rx="76" ry="18" fill="{FILL}" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(f'<ellipse cx="100" cy="122" rx="40" ry="9.5" fill="none" stroke="{ACC}" stroke-width=".8" stroke-dasharray="3 3"/>')
    s.append(f'<path d="M100 122 L100 30" stroke="{MUT}" stroke-width="1.1" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M100 30 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(107, 40, "h", 8.5, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<circle cx="100" cy="30" r="3" fill="{STAR}"/>')
    s.append(_t(100, 22, "P(0,0,h)", 8.4, STAR, "middle", "700"))
    s.append(_t(22, 126, "a", 8.5, MUT, "start", "700"))
    s.append(f'<path d="M24 122 L100 122" stroke="{LN}" stroke-dasharray="2 3"/>')
    s.append(_t(100, 156, "ρs = ρs0 r²  (不是常數！)", 8.4, AMB, "middle", "700"))
    s.append(f'<path d="M138 118 L106 42" stroke="{ACC}" stroke-width="1" stroke-dasharray="2 2"/>')
    s.append(_t(130, 84, "√(r²+h²)", 7.6, ACC, "start", "700"))
    s.append("</svg>")
    return "".join(s)


def kite():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M30 88 L180 88" stroke="{MUT}" stroke-width=".9" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M105 12 L105 155" stroke="{MUT}" stroke-width=".9" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M105 45 L150 88 L105 131 L60 88 Z" fill="none" stroke="{LN}" stroke-width="1"/>')
    s.append(f'<path d="M105 45 L150 88 L105 131 L60 88 Z" fill="{FILL}" opacity=".5" stroke="none"/>')
    s.append(f'<circle cx="105" cy="45" r="4.5" fill="{AMB}"/><circle cx="105" cy="131" r="4.5" fill="{AMB}"/>')
    s.append(f'<circle cx="150" cy="88" r="4.5" fill="{ACC}"/>')
    s.append(_t(105, 38, "ρℓ", 8.5, AMB, "middle", "700"))
    s.append(_t(105, 148, "ρℓ", 8.5, AMB, "middle", "700"))
    s.append(_t(160, 86, "−2ρℓ", 8.5, ACC, "start", "700"))
    s.append(f'<circle cx="105" cy="88" r="3" fill="{STAR}"/>')
    s.append(_t(98, 86, "O", 8.5, STAR, "end", "700"))
    s.append(_t(105, 162, "兩腰對稱 → y 分量抵消", 8.4, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def shell():
    s = ['<svg viewBox="0 0 210 175" width="210">']
    # 外殼 r=3（填色），內洞 r=1（填回卡片底色）→ 視覺上只有「殼」是帶電的
    s.append(f'<ellipse cx="105" cy="92" rx="80" ry="58" fill="{FILL}" stroke="{ACC}" stroke-width="1.1"/>')
    s.append(f'<ellipse cx="105" cy="92" rx="30" ry="22" fill="var(--card)" stroke="{ACC}" stroke-width="1.1"/>')
    s.append(f'<path d="M105 18 L105 168" stroke="{MUT}" stroke-width=".8" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M105 92 L190 92" stroke="{AMB}" stroke-width="1.2"/><path d="M194 92 l-7-3 v6z" fill="{AMB}"/>')
    s.append(_t(148, 86, "r", 9, AMB, "middle", "700", 'font-style="italic"'))
    s.append(_t(105, 20, "r = 1 m", 8, MUT, "middle", "700"))
    s.append(_t(105, 168, "r = 3 m", 8, MUT, "middle", "700"))
    s.append(_t(152, 116, "ρv0", 9, ACC, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def ring():
    s = ['<svg viewBox="0 0 200 165" width="200">']
    s.append(f'<ellipse cx="100" cy="110" rx="66" ry="20" fill="none" stroke="{AMB}" stroke-width="2.4"/>')
    s.append(f'<path d="M100 110 L100 30" stroke="{MUT}" stroke-width="1.1" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M100 30 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(107, 46, "z", 8.5, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<circle cx="100" cy="30" r="3" fill="{STAR}"/>')
    s.append(_t(100, 22, "P", 8.5, STAR, "middle", "700"))
    s.append(f'<path d="M100 110 L166 110" stroke="{LN}" stroke-dasharray="2 3"/>')
    s.append(_t(133, 104, "a", 8.5, MUT, "middle", "700"))
    s.append(f'<path d="M100 110 L150 98" stroke="{ACC}" stroke-width="1" stroke-dasharray="2 2"/>')
    s.append(_t(132, 94, "√(a²+z²)", 7.6, ACC, "start", "700"))
    s.append(_t(34, 128, "ρℓ", 8.5, AMB, "middle", "700"))
    s.append(_t(100, 152, "環上每一點到 P 距離都相同", 8.4, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def twolines():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M26 88 L184 88" stroke="{MUT}" stroke-width=".9" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M105 16 L105 158" stroke="{MUT}" stroke-width=".9" stroke-dasharray="4 3"/>')
    s.append(f'<path d="M60 24 L60 152" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(f'<path d="M150 24 L150 152" stroke="{ACC}" stroke-width="2.6"/>')
    s.append(_t(60, 18, "+ρℓ", 8.5, AMB, "middle", "700"))
    s.append(_t(150, 18, "−ρℓ", 8.5, ACC, "middle", "700"))
    s.append(_t(50, 92, "−a", 8, MUT, "end", "700"))
    s.append(_t(160, 92, "+a", 8, MUT, "start", "700"))
    s.append(f'<circle cx="120" cy="52" r="3.2" fill="{STAR}"/>')
    s.append(_t(128, 50, "P(x,y)", 8.4, STAR, "start", "700"))
    s.append(f'<path d="M120 52 L60 52" stroke="{LN}" stroke-width=".8" stroke-dasharray="2 2"/>')
    s.append(f'<path d="M120 52 L150 52" stroke="{LN}" stroke-width=".8" stroke-dasharray="2 2"/>')
    s.append(_t(105, 160, "V(原點) = 0 定常數", 8.4, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def sq4q():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M50 125 L160 125 L160 45 L50 45 Z" fill="none" stroke="{LN}" stroke-width="1"/>')
    s.append(f'<path d="M50 45 L160 125 M160 45 L50 125" stroke="{LN}" stroke-width=".6" stroke-dasharray="2 3"/>')
    s.append(f'<circle cx="50" cy="45" r="5" fill="{ACC}"/><circle cx="160" cy="125" r="5" fill="{ACC}"/>')
    s.append(f'<circle cx="160" cy="45" r="5" fill="{AMB}"/><circle cx="50" cy="125" r="5" fill="{AMB}"/>')
    s.append(_t(44, 42, "+Q", 8.5, ACC, "end", "700"))
    s.append(_t(166, 128, "+Q", 8.5, ACC, "start", "700"))
    s.append(_t(166, 42, "−Q", 8.5, AMB, "start", "700"))
    s.append(_t(44, 128, "−Q", 8.5, AMB, "end", "700"))
    s.append(f'<path d="M30 85 L190 85" stroke="{MUT}" stroke-width=".9"/>')
    s.append(f'<path d="M195 85 l-7-3 v6z" fill="{MUT}"/>')
    s.append(_t(188, 80, "x", 8, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<circle cx="105" cy="85" r="2.6" fill="{STAR}"/>')
    s.append(_t(105, 156, "對稱：V 只沿 x 軸變化", 8.4, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def lineAB():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<path d="M22 120 L188 120" stroke="{MUT}" stroke-width=".9"/><path d="M193 120 l-7-3 v6z" fill="{MUT}"/>')
    s.append(_t(190, 134, "x", 8, MUT, "start", "700", 'font-style="italic"'))
    s.append(f'<path d="M22 120 L22 22" stroke="{MUT}" stroke-width=".9"/><path d="M22 17 l-3.5 7 h7z" fill="{MUT}"/>')
    s.append(_t(14, 24, "z", 8, MUT, "end", "700", 'font-style="italic"'))
    s.append(f'<path d="M120 30 L120 152" stroke="{AMB}" stroke-width="2.6"/>')
    s.append(_t(120, 160, "x = 2 m（∥ y）", 8.2, AMB, "middle", "700"))
    s.append(f'<circle cx="22" cy="120" r="3" fill="{STAR}"/>')
    s.append(_t(22, 140, "B(0,0,0)", 8.2, STAR, "start", "700"))
    s.append(f'<circle cx="160" cy="80" r="3" fill="{ACC}"/>')
    s.append(_t(166, 78, "A(3,0,4)", 8.2, ACC, "start", "700"))
    s.append(f'<path d="M160 80 L120 80" stroke="{LN}" stroke-width=".9" stroke-dasharray="2 2"/>')
    s.append(f'<path d="M22 120 L120 120" stroke="{LN}" stroke-width=".9" stroke-dasharray="2 2"/>')
    s.append(_t(70, 114, "2 m", 8, MUT, "middle", "700"))
    s.append(_t(140, 100, "√17", 8, ACC, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def hollow():
    s = ['<svg viewBox="0 0 210 165" width="210">']
    s.append(f'<ellipse cx="105" cy="40" rx="66" ry="22" fill="{FILL}" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(f'<ellipse cx="105" cy="40" rx="26" ry="9" fill="var(--card)" stroke="{ACC}" stroke-width="1.2"/>')
    s.append(f'<path d="M39 40 L39 122 A66 22 0 0 0 171 122 L171 40" fill="none" stroke="{ACC}" stroke-width="1.1"/>')
    s.append(f'<path d="M79 40 L79 122" stroke="{ACC}" stroke-width=".9" stroke-dasharray="3 3"/>')
    s.append(f'<path d="M131 40 L131 122" stroke="{ACC}" stroke-width=".9" stroke-dasharray="3 3"/>')
    s.append(_t(105, 34, "a = 2 cm", 7.8, MUT, "middle", "700"))
    s.append(_t(105, 20, "b = 3 cm", 7.8, ACC, "middle", "700"))
    s.append(_t(105, 148, "L = 20 cm", 8.4, MUT, "middle", "700"))
    s.append(_t(105, 160, "碳 σ = 3×10⁴ S/m", 8.2, AMB, "middle", "700"))
    s.append("</svg>")
    return "".join(s)


def pot():
    """電位 = 搬單位電荷"""
    s = ['<svg viewBox="0 0 440 150" width="440">']
    s.append(f'<circle cx="330" cy="75" r="7" fill="{AMB}"/>')
    s.append(_t(330, 55, "+Q", 10, AMB, "middle", "700"))
    s.append(f'<circle cx="80" cy="75" r="5" fill="{ACC}"/>')
    s.append(_t(80, 60, "P", 9.5, ACC, "middle", "700"))
    s.append(f'<path d="M80 75 L322 75" stroke="{LN}" stroke-width="1" stroke-dasharray="4 3"/>')
    s.append(_t(196, 68, "R", 9.5, MUT, "middle", "700", 'font-style="italic"'))
    s.append(f'<path d="M60 12 L60 130" stroke="{MUT}" stroke-width=".8" stroke-dasharray="2 3"/>')
    s.append(_t(60, 10, "∞", 11, MUT, "middle", "700"))
    s.append(f'<path d="M60 96 L180 96" stroke="{ACC}" stroke-width="1.4"/><path d="M186 96 l-9-3.5 v7z" fill="{ACC}"/>')
    s.append(_t(126, 90, "搬 +1 C 進來 = V", 9.4, ACC, "middle", "700"))
    s.append(_t(330, 100, "V = kQ/R", 9.6, INK, "middle", "700"))
    s.append(_t(210, 138, "V 是純量 → 直接加，不用管方向（比 E 好算）", 9.6, INK, "middle", "700"))
    s.append("</svg>")
    return "".join(s)
