import json, math, sys
OUT = sys.argv[1]  # python3 iconos.py out && node raster.js out/APP.svg out/APP-1024.png 1024

def rr(x, y, w, h, r):
    return (f"M{x+r},{y}h{w-2*r}a{r},{r} 0 0 1 {r},{r}v{h-2*r}a{r},{r} 0 0 1 -{r},{r}"
            f"h-{w-2*r}a{r},{r} 0 0 1 -{r},-{r}v-{h-2*r}a{r},{r} 0 0 1 {r},-{r}z")

def circ(cx, cy, r):
    return f"M{cx-r},{cy}a{r},{r} 0 1 0 {2*r},0a{r},{r} 0 1 0 -{2*r},0z"

def arc(cx, cy, r, a0, a1):
    p = lambda a: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    x0, y0 = p(a0); x1, y1 = p(a1)
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f"M{x0:.2f},{y0:.2f}A{r},{r} 0 {large} 1 {x1:.2f},{y1:.2f}"

def arrowhead(cx, cy, r, a, size):
    t = math.radians(a)
    x, y = cx + r * math.cos(t), cy + r * math.sin(t)
    tx, ty = -math.sin(t), math.cos(t)
    nx, ny = math.cos(t), math.sin(t)
    tip = (x + tx * size, y + ty * size)
    b1 = (x + nx * size * 0.8, y + ny * size * 0.8)
    b2 = (x - nx * size * 0.8, y - ny * size * 0.8)
    return f"M{tip[0]:.2f},{tip[1]:.2f}L{b1[0]:.2f},{b1[1]:.2f}L{b2[0]:.2f},{b2[1]:.2f}z"

def F(d, c): return {"d": d, "fill": c}
def K(d, c, w): return {"d": d, "stroke": c, "width": w}

ICONS = {}

# Cumple: gift on berry
B, Y, W, SH = "#E0457B", "#FFC83D", "#FFFFFF", "#F6C7D8"
ICONS["cumple"] = (B, [
    F(rr(35, 53, 38, 29, 4), W),
    F(rr(31, 44, 46, 12, 4), W),
    F("M50.5,44h7v38h-7z", Y),
    K("M54,44C49,33 38,33 40,40C41.5,44.5 49,44 54,44C59,44 66.5,44.5 68,40C70,33 59,33 54,44z", Y, 4.5),
])

# Turnos: day/night rotation on amber
A, N = "#FFB627", "#14213D"
ICONS["turnos"] = (A, [
    K(arc(54, 54, 24, 205, 335), N, 6),
    F(arrowhead(54, 54, 24, 335, 7), N),
    K(arc(54, 54, 24, 25, 155), N, 6),
    F(arrowhead(54, 54, 24, 155, 7), N),
    F("M54,39A15,15 0 0 0 54,69z", W),
    F("M54,39A15,15 0 0 1 54,69z", N),
    F(circ(47, 54, 3.4), "#F59E0B"),
    K("M52.20,54.00L54.40,54.00M50.68,57.68L52.23,59.23M47.00,59.20L47.00,61.40M43.32,57.68L41.77,59.23M41.80,54.00L39.60,54.00M43.32,50.32L41.77,48.77M47.00,48.80L47.00,46.60M50.68,50.32L52.23,48.77", "#F59E0B", 1.7),
    F(circ(60.5, 54, 5.5), Y),
    F(circ(63, 51.8, 4.6), N),
])

# Caduca: hourglass on orange
O, G, GS = "#F08A4B", "#1B3A2D", "#2E7D5B"
ICONS["caduca"] = (O, [
    F("M38,34h32c0,12 -9,16 -9,20c0,4 9,8 9,20h-32c0,-12 9,-16 9,-20c0,-4 -9,-8 -9,-20z", W),
    F("M44,42h20c-1.5,5 -7,7.5 -10,10c-3,-2.5 -8.5,-5 -10,-10z", GS),
    F("M54,62c4,1.5 9.5,4 11,10h-22c1.5,-6 7,-8.5 11,-10z", GS),
    F(rr(32, 27, 44, 7, 3.5), G),
    F(rr(32, 74, 44, 7, 3.5), G),
])

# Mascotas: paw on violet
V, OR = "#6A5AE0", "#FFA552"
def ell(cx, cy, rx, ry, rot):
    pts = []
    for i in range(0, 361, 15):
        t = math.radians(i)
        x, y = rx * math.cos(t), ry * math.sin(t)
        r = math.radians(rot)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return "M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in pts) + "z"
ICONS["mascotas"] = (V, [
    F(ell(35, 48, 6.8, 8.8, -20), W),
    F(ell(47, 35.5, 7.2, 9.4, -5), W),
    F(ell(61, 35.5, 7.2, 9.4, 5), W),
    F(ell(73, 48, 6.8, 8.8, 20), W),
    F("M54,52c-8,0 -18,12 -18,20c0,6 5,9 10,8c3,-0.6 5,-2 8,-2c3,0 5,1.4 8,2c5,1 10,-2 10,-8c0,-8 -10,-20 -18,-20z", OR),
])

# Wifi: house with Wi-Fi inside, on mint
M, WN = "#3DDC97", "#12324A"
ICONS["wifi"] = (M, [
    F("M54,26L83,50c2,1.7 0.8,5 -1.8,5h-4.2v23a4,4 0 0 1 -4,4h-38a4,4 0 0 1 -4,-4v-23h-4.2c-2.6,0 -3.8,-3.3 -1.8,-5z", WN),
    K(arc(54, 72, 20, 225, 315), M, 5.5),
    K(arc(54, 72, 11, 225, 315), M, 5.5),
    F(circ(54, 72, 3.6), W),
])

# Inventario: flat box with a list tag, on blue
BL, BY, BD, BI = "#3B7DD8", "#F6C445", "#D9A62E", "#243B53"
ICONS["inventario"] = (BL, [
    F("M30,44l8,-12h32l8,12z", BD),
    F(rr(30, 44, 48, 36, 3), BY),
    F("M50,44h8v11l-4,-2.5l-4,2.5z", BD),
    F(rr(40, 60, 28, 15, 2.5), W),
    F(rr(44, 64, 13, 2.6, 1.3), BI),
    F(rr(44, 69, 20, 2.6, 1.3), BI),
])

def svg(bg, els, size=108, round_=0, scale=1.0):
    body = []
    for e in els:
        if "fill" in e:
            body.append(f'<path d="{e["d"]}" fill="{e["fill"]}"/>')
        else:
            body.append(f'<path d="{e["d"]}" fill="none" stroke="{e["stroke"]}" stroke-width="{e["width"]}" stroke-linecap="round" stroke-linejoin="round"/>')
    rect = f'<rect width="108" height="108" rx="{round_}" fill="{bg}"/>' if bg else ""
    g = f'<g transform="translate(54 54) scale({scale}) translate(-54 -54)">{"".join(body)}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 108 108" width="{size}" height="{size}">{rect}{g}</svg>'

def argb(c): return "#FF" + c[1:].upper()

def vector(els):
    lines = ['<vector xmlns:android="http://schemas.android.com/apk/res/android"',
             '    android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108">']
    for e in els:
        if "fill" in e:
            lines.append(f'    <path android:fillColor="{argb(e["fill"])}" android:pathData="{e["d"]}"/>')
        else:
            lines.append(f'    <path android:strokeColor="{argb(e["stroke"])}" android:strokeWidth="{e["width"]}" android:strokeLineCap="round" android:strokeLineJoin="round" android:pathData="{e["d"]}"/>')
    lines.append('</vector>')
    return "\n".join(lines) + "\n"

def background(bg):
    return ('<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="rectangle">\n'
            f'    <solid android:color="{argb(bg)}" />\n</shape>\n')

import os
os.makedirs(OUT, exist_ok=True)
meta = {}
for name, (bg, els) in ICONS.items():
    open(f"{OUT}/{name}.svg", "w").write(svg(bg, els, 1024, scale=1.32))
    open(f"{OUT}/{name}_adaptive.svg", "w").write(svg(bg, els, 1024))
    open(f"{OUT}/{name}_fg.xml", "w").write(vector(els))
    open(f"{OUT}/{name}_bg.xml", "w").write(background(bg))
    meta[name] = bg
json.dump(meta, open(f"{OUT}/meta.json", "w"))
print("ok", list(meta))
