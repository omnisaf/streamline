"""Generates figures 2-7 for the capstone proposal as standalone SVGs."""
import math

FONT = 'font-family="Helvetica, Arial, sans-serif"'
C = dict(m1="#2563eb", m2="#d97706", m3="#059669", m4="#7c3aed", m5="#db2777",
         cy="#0891b2", ink="#0f172a", mute="#64748b", line="#334155", red="#dc2626", grey="#94a3b8")
L = dict(m1="#eff6ff", m2="#fffbeb", m3="#ecfdf5", m4="#f5f3ff", m5="#fdf2f8", cy="#ecfeff", red="#fef2f2")
DEFS = f'''<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{C['line']}"/></marker></defs>'''

def svg(w, h, title, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" {FONT}>{DEFS}'
            f'<rect width="{w}" height="{h}" fill="#fff"/>'
            f'<text x="{w/2}" y="38" text-anchor="middle" font-size="24" font-weight="700" fill="{C["ink"]}">{title}</text>{body}</svg>')

def box(x, y, w, h, stroke, fill, lines, dash=False, bold_first=True, fs=14, rx=8):
    d = ' stroke-dasharray="6 4"' if dash else ''
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="2"{d}/>'
    n = len(lines); top = y + h/2 - (n-1)*10 + 5
    for i, t in enumerate(lines):
        wt = ' font-weight="700"' if (i == 0 and bold_first) else ''
        col = C['ink'] if i == 0 else C['mute']
        sz = fs if i == 0 else fs-2
        s += f'<text x="{x+w/2}" y="{top+i*20}" text-anchor="middle" font-size="{sz}"{wt} fill="{col}">{esc(t)}</text>'
    return s

def arrow(x1, y1, x2, y2, col=None, dash=False):
    d = ' stroke-dasharray="5 4"' if dash else ''
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col or C["line"]}" stroke-width="2"{d} marker-end="url(#a)"/>'

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")

def text(x, y, t, size=14, col=None, anchor="start", weight="400", halo=False):
    t = esc(t)
    return f'<text paint-order="stroke" stroke="#fff" stroke-width="{4 if halo else 0}" x="{x}" y="{y}" font-size="{size}" fill="{col or C["ink"]}" text-anchor="{anchor}" font-weight="{weight}">{t}</text>'

# ---------- fig 2: baseline signal chain ----------
def fig2():
    stages = [
        ("m1", "Microphone", "sound → voltage", "~6 ms", "2 m of air"),
        ("m1", "Preamp + filter", "boost, remove noise", "≈0", ""),
        ("m1", "ADC", "48 kHz sampling", "≈0", ""),
        ("m1", "Audio buffer", "256 samples", "5.3 ms", "256 ÷ 48 kHz"),
        ("m1", "Window + FFT", "1024-pt, Δf = 47 Hz", "~21 ms", "window length"),
        ("m3", "Features", "bands · onsets · beat", "~5–10 ms", "peak picking"),
        ("m4", "Superposition", "base + layers → mix", "<2 ms", "compute"),
        ("m2", "DMX bridge", "512 ch frame", "≤22.7 ms", "full frame"),
        ("m2", "Fixture", "LED driver", "~5–15 ms", "measure it"),
    ]
    w, h = 1500, 470; bw, gap, x0, y = 146, 18, 30, 110
    b = ''
    for i, (m, a, s2, lat, why) in enumerate(stages):
        x = x0 + i*(bw+gap)
        b += box(x, y, bw, 76, C[m], L[m], [a, s2], fs=14)
        if i < len(stages)-1:
            b += arrow(x+bw, y+38, x+bw+gap-1, y+38)
        b += text(x+bw/2, y+118, lat, 17, C['red'] if lat not in ("≈0",) else C['mute'], "middle", "700")
        if why: b += text(x+bw/2, y+138, why, 12, C['mute'], "middle")
    b += text(x0, y+100, "Delay added at each step:", 12, C['mute'])
    # braces for who owns what
    groups = [(0, 4, "m1", "M1 Signal processing"), (5, 5, "m3", "M3 Rhythm"), (6, 6, "m4", "M4 Superposition"), (7, 8, "m2", "M2 Lighting output")]
    for s0, s1, m, lab in groups:
        xa = x0 + s0*(bw+gap); xb = x0 + s1*(bw+gap) + bw
        b += f'<path d="M{xa},92 V84 H{xb} V92" fill="none" stroke="{C[m]}" stroke-width="2"/>'
        b += text((xa+xb)/2, 76, lab, 13, C[m], "middle", "700")
    b += f'<rect x="30" y="300" width="1440" height="130" rx="10" fill="#f8fafc" stroke="#e2e8f0"/>'
    b += text(50, 330, "Total with a microphone ≈ 40–70 ms.  Most people notice sound leading light at about 45 ms (ITU-R BT.1359).", 16, C['ink'], weight="700")
    b += text(50, 358, "• Line-in removes the 6 ms of air and gives a cleaner signal, so shorter windows work.", 14)
    b += text(50, 382, "• Beat prediction sends the cue early by the known delay, so steady beats land on time.", 14)
    b += text(50, 406, "• Nyquist: 48 kHz sampling captures everything up to 24 kHz, above the limit of hearing (20 kHz).", 14)
    return svg(w, h, "Baseline signal chain: from sound to light, and the delay at each step", b)

# ---------- fig 3: superposition in action ----------
def fig3():
    w, h = 1400, 900
    N = 400; T = 8.0
    t = [i*T/N for i in range(N)]
    def base(x):  # beat pulses at 128 BPM, decaying
        p = 60/128; ph = (x % p)/p
        return 0.25 + 0.55*math.exp(-ph*6)
    def midi(x):  # reverb knob: builds 3–5.5 s, drops to 0 at 5.6 s
        if 3 <= x < 5.6: return 0.55*(x-3)/2.6
        return 0.0
    def mood(x):  # slow drift
        return 0.15 + 0.1*math.sin(x/2.2)
    rows = [("Base layer u₀ — beats (mic)", base, C['m1']),
            ("Layer 1 — reverb knob (MIDI)", midi, C['m4']),
            ("Layer 2 — mood (ML)", mood, C['m5'])]
    x0, pw, ph = 520, 820, 90
    b = ''
    def plot(y, f_vals, col, label, clip=False):
        s = f'<rect x="{x0}" y="{y}" width="{pw}" height="{ph}" fill="#f8fafc" stroke="#e2e8f0"/>'
        top = y + ph - 1.0*ph*0.8  # value 1.0 line
        s += f'<line x1="{x0}" y1="{top}" x2="{x0+pw}" y2="{top}" stroke="{C["red"]}" stroke-dasharray="4 4" stroke-width="1"/>'
        s += text(x0+pw+6, top+4, "1.0", 11, C['red'])
        pts = []
        for i, v in enumerate(f_vals):
            px = x0 + i*pw/(N-1); py = y + ph - v*ph*0.8
            pts.append(f"{px:.1f},{py:.1f}")
        s += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="2.2"/>'
        if clip:
            # shade over-range area
            for i, v in enumerate(f_vals):
                if v > 1.0:
                    px = x0 + i*pw/(N-1)
                    s += f'<line x1="{px:.1f}" y1="{top}" x2="{px:.1f}" y2="{y+ph-v*ph*0.8:.1f}" stroke="{C["red"]}" stroke-opacity="0.35" stroke-width="2.6"/>'
        return s + text(40, y+ph/2+5, label, 15, col, weight="700")
    y = 80
    vals_all = []
    for lab, f, col in rows:
        v = [f(x) for x in t]; vals_all.append(v)
        b += plot(y, v, col, lab); y += ph + 30
        if lab.startswith("Layer 2") is False:
            b += text(x0-30, y-8, "+", 22, C['m4'], "middle", "700")
    raw = [sum(v[i] for v in vals_all) for i in range(N)]
    b += f'<line x1="40" y1="{y-8}" x2="{x0+pw}" y2="{y-8}" stroke="{C["line"]}" stroke-width="1.5"/>'
    y += 10
    b += plot(y, raw, C['red'], "Plain sum — past the limit", clip=True)
    b += text(40, y+ph/2+25, "lights clip, flashes lose shape", 12, C['mute'])
    y += ph + 30
    # engine: confidence-weighted, soft limit
    def soft(v): return math.tanh(1.3*v)/math.tanh(1.3*1.25)
    lim = [min(soft(x), 0.999) for x in raw]
    b += plot(y, lim, C['m4'], "Engine output — blend + limiter", clip=False)
    b += text(40, y+ph/2+25, "stays in range, beats still visible", 12, C['mute'])
    y += ph + 20
    # axis
    for s in range(0, 9):
        px = x0 + s*pw/8
        b += text(px, y+4, f"{s} s", 12, C['mute'], "middle")
    b += f'<rect x="40" y="{y+30}" width="1320" height="92" rx="10" fill="{L["m4"]}" stroke="#ddd6fe"/>'
    b += text(60, y+58, "v(t) = u₀(t) + Σ wₖ·Δuₖ(t)      then      output = safety( limiter( blend(v) ) )", 17, C['m4'], weight="700")
    b += text(60, y+84, "Superposition holds exactly in the mixing stage. One non-linear stage at the end keeps every value inside the fixture's range", 14)
    b += text(60, y+106, "and below 3 flashes per second, no matter how many layers are on.", 14)
    return svg(w, h-60, "Superposition: layers add on top of the base show, then one stage keeps it in range", b)

# ---------- fig 4: hypermodularity grid ----------
def fig4():
    w, h = 1400, 760
    rows = [("Mic only", "baseline"), ("Mic + DJ controls (MIDI)", "baseline + 1 layer"),
            ("Line-in + MIDI + CDJ data", "better inputs"), ("All of the above + mood + camera + cues", "every add-on")]
    cols = [("LED strip", "1 fixture"), ("Mini DMX rig", "2–4 lights"), ("Club rig", "Resonnce, 10+ lights")]
    x0, y0, cw, rh, lw = 380, 150, 300, 110, 330
    b = ''
    for j, (c, s2) in enumerate(cols):
        b += box(x0+j*cw+10, y0-70, cw-20, 56, C['m2'], L['m2'], [c, s2])
    shades = ["#f5f3ff", "#ede9fe", "#ddd6fe", "#c4b5fd"]
    for i, (r, s2) in enumerate(rows):
        y = y0 + i*rh
        b += box(40, y+10, lw-20, rh-20, C['m4'], "#fff", [r, s2], fs=14)
        for j in range(3):
            b += f'<rect x="{x0+j*cw+10}" y="{y+10}" width="{cw-20}" height="{rh-20}" rx="8" fill="{shades[i]}" stroke="#ddd6fe"/>'
            b += text(x0+j*cw+cw/2, y+rh/2+6, "✓ works", 15, C['m4'], "middle", "700")
    ex = {(0, 0): "house party", (1, 1): "April expo booth", (2, 2): "Resonnce night", (1, 2): "Dec 10 test"}
    for (i, j), lab in ex.items():
        cx = x0+j*cw+cw/2; cy = y0+i*rh+rh/2+28
        b += text(cx, cy, lab, 13, C['ink'], "middle")
    # side arrows
    yb = y0 + 4*rh
    b += arrow(x0, yb+30, x0+3*cw, yb+30)
    b += text(x0+1.5*cw, yb+58, "Output: the same show is mapped onto whatever rig is connected", 15, C['m2'], "middle", "700")
    b += f'<line x1="{x0+3*cw+30}" y1="{y0}" x2="{x0+3*cw+30}" y2="{yb}" stroke="{C["m4"]}" stroke-width="2.5" marker-end="url(#a)"/>'
    b += f'<text transform="translate({x0+3*cw+56},{y0+2*rh}) rotate(90)" text-anchor="middle" font-size="15" font-weight="700" fill="{C["m4"]}">Input: more add-ons → richer show</text>'
    b += text(40, yb+100, "Hypermodularity: any set of inputs works with any rig. Darker = more information, richer show.", 15, C['ink'], weight="700")
    b += text(40, yb+124, "Nothing on this grid is a separate product. It is one system, configured per night in the show builder.", 14, C['mute'])
    return svg(w, h, "Hypermodularity: any inputs × any outputs", b)

# ---------- fig 5: latency budget bars ----------
def fig5():
    w, h = 1400, 560
    parts = [("Air (mic distance)", "#93c5fd"), ("Audio buffer", "#60a5fa"), ("Window + FFT + peak pick", "#2563eb"),
             ("Compute + mix", "#7c3aed"), ("DMX out", "#f59e0b"), ("Fixture", "#b45309")]
    cases = [("Microphone", [6, 5.3, 26, 2, 12, 10]), ("Line-in", [0, 5.3, 16, 2, 12, 10]),
             ("Line-in + fewer DMX channels", [0, 2.7, 13, 2, 3, 10])]
    x0, scale, bh = 360, 12, 46
    b = ''
    for i, (lab, vals) in enumerate(cases):
        y = 110 + i*90
        b += text(x0-16, y+bh/2+6, lab, 16, C['ink'], "end", "700")
        x = x0
        for (pn, col), v in zip(parts, vals):
            if v <= 0: continue
            b += f'<rect x="{x}" y="{y}" width="{v*scale}" height="{bh}" fill="{col}" stroke="#fff" stroke-width="1.5"/>'
            if v*scale > 34: b += text(x+v*scale/2, y+bh/2+5, f"{v:g}", 13, "#fff", "middle", "700")
            x += v*scale
        b += text(x+10, y+bh/2+6, f"≈ {sum(vals):.0f} ms", 16, C['ink'], weight="700")
    # predicted beats row
    y = 110 + 3*90
    b += text(x0-16, y+bh/2+6, "Steady beats, predicted", 16, C['ink'], "end", "700")
    b += f'<rect x="{x0}" y="{y}" width="{5*scale}" height="{bh}" fill="#10b981"/>'
    b += text(x0+5*scale+10, y+bh/2+6, "≈ 0–5 ms apparent: cue is sent early by the measured delay", 15, C['m3'], weight="700", halo=True)
    # threshold (drawn under the bars)
    tx = x0 + 45*scale
    lines = f'<line x1="{tx}" y1="90" x2="{tx}" y2="{y+bh+14}" stroke="{C["red"]}" stroke-width="2" stroke-dasharray="6 4"/>'
    b = lines + b
    b += text(tx, 82, "45 ms: most people notice", 14, C['red'], "middle", "700")
    b = f'<line x1="{x0+20*scale}" y1="90" x2="{x0+20*scale}" y2="{y+bh+14}" stroke="{C["m3"]}" stroke-width="1.5" stroke-dasharray="3 4"/>' + b
    b += text(x0+20*scale, 82, "20 ms: target", 13, C['m3'], "middle")
    # axis
    ya = y + bh + 30
    for ms in range(0, 71, 10):
        b += text(x0+ms*scale, ya, f"{ms}", 12, C['mute'], "middle")
    b += text(x0+35*scale, ya+20, "milliseconds (estimates — module 4 measures the real numbers)", 13, C['mute'], "middle")
    # legend
    lx = 40
    for pn, col in parts:
        b += f'<rect x="{lx}" y="{ya+44}" width="14" height="14" fill="{col}"/>' + text(lx+20, ya+56, pn, 13)
        lx += 26 + len(pn)*7.2
    return svg(w, h, "Latency budget: where the delay comes from, and how to cut it", b)

# ---------- fig 6: timescales ----------
def fig6():
    w, h = 1400, 600
    lanes = [("FAST", "< 20 ms", C['m3'], L['m3'], ["onsets → flashes", "kick / snare hits", "MIDI button hits"]),
             ("MEDIUM", "50–200 ms", C['m1'], L['m1'], ["band energy → colour, brightness", "MIDI knob sweeps", "tempo updates"]),
             ("SLOW", "0.5–2 s", C['m5'], L['m5'], ["mood (ML) → palette", "crowd energy (camera)", "set-long energy"]),
             ("AHEAD OF TIME", "before the track plays", C['cy'], L['cy'], ["mood of a loaded track (CDJ)", "highlight cues", "AI show draft, then edited"])]
    b = ''
    y = 80
    for name, rng, col, fill, items in lanes:
        b += f'<rect x="40" y="{y}" width="1320" height="100" rx="10" fill="{fill}" stroke="{col}" stroke-width="2"/>'
        b += text(64, y+44, name, 20, col, weight="700") + text(64, y+72, rng, 15, C['mute'])
        for k, it in enumerate(items):
            bx = 380 + k*325
            b += f'<rect x="{bx}" y="{y+24}" width="305" height="52" rx="8" fill="#fff" stroke="{col}"/>'
            b += text(bx+152, y+56, it, 14, C['ink'], "middle")
        y += 115
    b += text(40, y+20, "Rule: the fast lane is never allowed to wait for a slower one. Slow work runs on its own thread and joins as a smoothed layer.", 15, C['ink'], weight="700")
    b += text(40, y+44, "So a slow ML model can make the colours late, but it can never make the beat flashes late.", 14, C['mute'])
    return svg(w, h, "Every feature lives on the time scale it needs", b)

# ---------- fig 7: show builder UI mockup ----------
def fig7():
    w, h = 1400, 860
    b = f'<rect x="40" y="70" width="1320" height="760" rx="14" fill="#0f172a"/>'
    b += f'<rect x="40" y="70" width="1320" height="54" rx="14" fill="#1e293b"/><rect x="40" y="110" width="1320" height="14" fill="#1e293b"/>'
    for i, c in enumerate(["#ef4444", "#f59e0b", "#22c55e"]):
        b += f'<circle cx="{70+i*22}" cy="97" r="7" fill="{c}"/>'
    b += text(700, 104, "Show builder — “Resonnce · Sat Oct 24”", 17, "#e2e8f0", "middle", "700")
    # left: inputs
    b += text(64, 160, "INPUTS DETECTED", 13, "#94a3b8", weight="700")
    ins = [("Microphone", True), ("Line-in (mixer)", True), ("DJ controller (MIDI)", True), ("CDJ link", False), ("Camera", False)]
    for i, (n, on) in enumerate(ins):
        y = 176 + i*52
        b += f'<rect x="64" y="{y}" width="260" height="40" rx="8" fill="#1e293b" stroke="{"#22c55e" if on else "#475569"}"/>'
        b += f'<circle cx="86" cy="{y+20}" r="6" fill="{"#22c55e" if on else "#475569"}"/>'
        b += text(102, y+26, n, 14, "#e2e8f0" if on else "#64748b")
        if not on: b += text(310, y+26, "not connected", 11, "#64748b", "end")
    b += text(64, 470, "OUTPUT RIG", 13, "#94a3b8", weight="700")
    b += f'<rect x="64" y="484" width="260" height="70" rx="8" fill="#1e293b" stroke="#f59e0b"/>'
    b += text(80, 512, "Resonnce rig · 12 fixtures", 14, "#fde68a") + text(80, 536, "DMX via bridge · 96 channels", 12, "#94a3b8")
    b += text(64, 598, "AUTONOMY", 13, "#94a3b8", weight="700")
    b += f'<rect x="64" y="614" width="260" height="8" rx="4" fill="#334155"/><rect x="64" y="614" width="170" height="8" rx="4" fill="#a78bfa"/><circle cx="234" cy="618" r="11" fill="#fff"/>'
    b += text(64, 648, "auto", 12, "#94a3b8") + text(324, 648, "manual", 12, "#94a3b8", "end")
    # center: module stack
    b += text(360, 160, "MODULES IN THIS SHOW", 13, "#94a3b8", weight="700")
    mods = [("BASE", "Audio-reactive show", "source: line-in · FFT 1024 · buffer 256 · sensitivity 0.7", "#3b82f6", "18 ms"),
            ("LAYER", "DJ FX → lights (MIDI)", "reverb knob → wash + blur · weight 0.6", "#a78bfa", "+1 ms"),
            ("LAYER", "Mood (ML)", "updates every 1 s · confidence 0.82 · low priority", "#f472b6", "+0 ms · CPU 22%"),
            ("CUE", "Highlight: “Green Eyes Anthem” 2:14", "white strobe burst on the drop (≤ 3/s)", "#22d3ee", "planned")]
    for i, (tag, n, s2, col, cost) in enumerate(mods):
        y = 176 + i*96
        b += f'<rect x="360" y="{y}" width="700" height="80" rx="10" fill="#1e293b" stroke="{col}" stroke-width="2"/>'
        b += f'<rect x="376" y="{y+14}" width="64" height="22" rx="5" fill="{col}"/>' + text(408, y+30, tag, 11, "#0f172a", "middle", "700")
        b += text(454, y+32, n, 16, "#f1f5f9", weight="700") + text(376, y+62, s2, 13, "#94a3b8")
        b += text(1044, y+32, cost, 13, col, "end", "700")
        b += text(1044, y+62, "⚙ settings", 12, "#64748b", "end")
    b += f'<rect x="360" y="560" width="700" height="46" rx="10" fill="none" stroke="#475569" stroke-dasharray="6 5"/>'
    b += text(710, 589, "+ add module", 15, "#94a3b8", "middle")
    # right: preview
    b += text(1090, 160, "LIVE PREVIEW", 13, "#94a3b8", weight="700")
    b += f'<rect x="1090" y="176" width="246" height="300" rx="10" fill="#020617" stroke="#334155"/>'
    cols = ["#f472b6", "#a78bfa", "#60a5fa", "#a78bfa", "#f472b6", "#fde68a"]
    for k in range(12):
        cx = 1120 + (k % 4)*62; cy = 220 + (k//4)*90
        b += f'<circle cx="{cx}" cy="{cy}" r="18" fill="{cols[k % 6]}" opacity="{0.45+0.5*((k*7) % 5)/4:.2f}"/>'
    # latency bar
    y = 660
    b += text(360, y, "LATENCY BUDGET", 13, "#94a3b8", weight="700")
    b += f'<rect x="360" y="{y+14}" width="976" height="34" rx="8" fill="#1e293b"/>'
    sc = 976/80
    b += f'<rect x="360" y="{y+14}" width="{20*sc}" height="34" fill="#14532d" opacity="0.6"/>'
    b += f'<rect x="{360+20*sc}" y="{y+14}" width="{25*sc}" height="34" fill="#713f12" opacity="0.6"/>'
    b += f'<rect x="{360+45*sc}" y="{y+14}" width="{35*sc}" height="34" fill="#7f1d1d" opacity="0.6"/>'
    segs = [(18, "#3b82f6", "base"), (1, "#a78bfa", ""), (12, "#f59e0b", "DMX"), (7, "#b45309", "fixture")]
    x = 360
    for v, col, lab in segs:
        b += f'<rect x="{x}" y="{y+20}" width="{v*sc}" height="22" rx="3" fill="{col}"/>'
        if lab: b += text(x+v*sc/2, y+36, lab, 11, "#0f172a", "middle", "700")
        x += v*sc
    b += f'<line x1="{x}" y1="{y+8}" x2="{x}" y2="{y+54}" stroke="#fff" stroke-width="2"/>'
    b += text(x, y+72, "38 ms", 14, "#fde68a", "middle", "700")
    b += text(360+10*sc, y+72, "under 20 ms: invisible", 12, "#86efac", "middle")
    b += text(360+60*sc, y+72, "over 45 ms: people notice", 12, "#fca5a5", "middle")
    b += text(360, y+104, "CPU 41%  ·  beats predicted ✓  ·  calibrate latency ▸", 13, "#94a3b8")
    b += text(700, 850, "Mock-up. Every module shows its own delay and CPU cost, so the user can trade features for speed and see the result at once.", 14, C['mute'], "middle")
    return svg(w, h+20, "Show builder (concept): add modules, tune each one, watch the latency", b)

for name, f in [("fig2-baseline-chain", fig2), ("fig3-superposition", fig3), ("fig4-hypermodularity", fig4),
                ("fig5-latency-budget", fig5), ("fig6-timescales", fig6), ("fig7-show-builder-ui", fig7)]:
    open(name + ".svg", "w").write(f())
    print(name)
