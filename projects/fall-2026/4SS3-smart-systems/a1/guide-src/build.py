"""Build the 4SS3 A1 study guide: simulate, draw SVG figures, fill guide.html template, print PDF with Chrome."""
import os, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- simulate (same Euler scheme as the .m file) ----
T = 1e-3; N = 20000; F = 2.0
def f(s, F):
    x1, v1, x2, v2, x3, v3 = s
    return [v1, -4*x1 - v1 + x2 + F, v2, x1 - 2*x2 - v2 + x3, v3, x2 - 2*x3 - v3]
s = [0.0]*6; xs = [0.0]
for k in range(N):
    d = f(s, F); s = [a + T*b for a, b in zip(s, d)]; xs.append(s[0])
xpk = max(xs); ipk = xs.index(xpk); xfin = xs[-1]
OS = (xpk - xfin)/xfin*100
print("peak", xpk, "t", ipk*T, "final", xfin, "OS", OS)

# ---- response figure (SVG) ----
W, H, L, R, Tp, B = 640, 300, 56, 16, 14, 40
def X(t): return L + (W-L-R)*t/20.0
def Y(v): return H-B - (H-B-Tp)*v/0.8
pts = " ".join(f"{X(i*T):.1f},{Y(xs[i]):.1f}" for i in range(0, N+1, 20))
grid = ""
for v in (0, 0.2, 0.4, 0.6, 0.8):
    grid += f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#dde1e5"/><text x="{L-6}" y="{Y(v)+4:.1f}" font-size="11" text-anchor="end" fill="#5b636b">{v}</text>'
for t in (0, 5, 10, 15, 20):
    grid += f'<text x="{X(t):.1f}" y="{H-B+16}" font-size="11" text-anchor="middle" fill="#5b636b">{t}</text>'
fig_resp = f'''<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif">
{grid}
<line x1="{L}" x2="{W-R}" y1="{Y(0.6):.1f}" y2="{Y(0.6):.1f}" stroke="#2b8a3e" stroke-width="1.5" stroke-dasharray="5 4"/>
<text x="{W-R-4}" y="{Y(0.6)+14:.1f}" font-size="11" text-anchor="end" fill="#2b8a3e">final value 0.600 m</text>
<polyline points="{pts}" fill="none" stroke="#1c7ed6" stroke-width="2"/>
<circle cx="{X(ipk*T):.1f}" cy="{Y(xpk):.1f}" r="4" fill="#d9480f"/>
<text x="{X(ipk*T)+9:.1f}" y="{Y(xpk)-4:.1f}" font-size="11" fill="#d9480f">peak {xpk:.3f} m at {ipk*T:.2f} s</text>
<text x="{(L+W-R)/2}" y="{H-6}" font-size="12" text-anchor="middle" fill="#1f2328">Time (s)</text>
<text transform="translate(14,{(Tp+H-B)/2}) rotate(-90)" font-size="12" text-anchor="middle" fill="#1f2328">x1 (m)</text>
</svg>'''

# ---- system figure (SVG) ----
def spring(x, y1, y2, label, lx):
    n = 6; step = (y2-y1-16)/n; p = f"{x},{y1} {x},{y1+8} "
    for i in range(n):
        yy = y1+8+step*(i+0.5); dx = 8 if i % 2 == 0 else -8
        p += f"{x+dx},{yy:.1f} "
    p += f"{x},{y2-8} {x},{y2}"
    return f'<polyline points="{p}" fill="none" stroke="#1f2328" stroke-width="1.5"/><text x="{lx}" y="{(y1+y2)/2+4}" font-size="13" fill="#1f2328">{label}</text>'
def damper(x, y1, y2, label, lx):
    m = (y1+y2)/2
    return (f'<line x1="{x}" x2="{x}" y1="{y1}" y2="{m-8}" stroke="#1f2328" stroke-width="1.5"/>'
            f'<rect x="{x-9}" y="{m-8}" width="18" height="18" fill="none" stroke="#1f2328" stroke-width="1.5"/>'
            f'<line x1="{x-6}" x2="{x+6}" y1="{m}" y2="{m}" stroke="#1f2328" stroke-width="1.5"/>'
            f'<line x1="{x}" x2="{x}" y1="{m+10}" y2="{y2}" stroke="#1f2328" stroke-width="1.5"/>'
            f'<text x="{lx}" y="{m+4}" font-size="13" fill="#1f2328">{label}</text>')
def mass(x, y, w, label, col="#f4f6f8"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="36" fill="{col}" stroke="#1f2328" stroke-width="1.5"/><text x="{x+w/2}" y="{y+23}" font-size="14" text-anchor="middle" fill="#1f2328" font-weight="700">{label}</text>'
fig_sys = f'''<svg viewBox="0 0 520 470" xmlns="http://www.w3.org/2000/svg" font-family="Helvetica,Arial,sans-serif">
<line x1="120" x2="420" y1="20" y2="20" stroke="#1f2328" stroke-width="2"/><text x="440" y="24" font-size="12" fill="#5b636b">ceiling</text>
<line x1="120" x2="420" y1="450" y2="450" stroke="#1f2328" stroke-width="2"/><text x="440" y="454" font-size="12" fill="#5b636b">ground</text>
{spring(190,20,90,"k1",160)}{damper(280,20,90,"c1",296)}
{mass(150,90,170,"M1")}
<line x1="170" x2="170" y1="94" y2="126" stroke="#d9480f" stroke-width="2.5"/><polygon points="164,124 176,124 170,134" fill="#d9480f"/><text x="178" y="116" font-size="12" fill="#d9480f">F</text>
{spring(235,126,206,"k2",205)}
{mass(150,206,260,"M2")}
{spring(235,242,322,"k3",205)}
{mass(150,322,170,"M3")}
{spring(190,358,450,"k4",160)}{damper(280,358,450,"c3",296)}
<line x1="380" x2="380" y1="242" y2="450" stroke="none"/>
{damper(380,242,450,"c2",396)}
<g stroke="#1f2328" stroke-width="1.2"><line x1="120" x2="120" y1="108" y2="108"/></g>
<g font-size="12" fill="#1c7ed6"><text x="40" y="112">x1 ↓</text><text x="40" y="232">x2 ↓</text><text x="40" y="348">x3 ↓</text></g>
</svg>'''

html = open(os.path.join(HERE, "guide.template.html")).read()
html = html.replace("{{FIG_RESP}}", fig_resp).replace("{{FIG_SYS}}", fig_sys)
html = html.replace("{{PEAK}}", f"{xpk:.4f}").replace("{{TPEAK}}", f"{ipk*T:.3f}").replace("{{FINAL}}", f"{xfin:.4f}").replace("{{OS}}", f"{OS:.2f}")
html = html.replace("{{CODE}}", open(os.path.join(HERE, "..", "a1_q2.m")).read().replace("&", "&amp;").replace("<", "&lt;"))
out = os.path.join(HERE, "guide.html")
open(out, "w").write(html)
pdf = os.path.join(HERE, "..", "a1-study-guide.pdf")
chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=20000",
                f"--print-to-pdf={pdf}", "file://" + out], check=True, capture_output=True)
print("pdf", pdf)
