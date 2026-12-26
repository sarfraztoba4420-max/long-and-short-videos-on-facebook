import cairo, math, json, subprocess, sys, random
W, H, FPS = 1080, 1920, 30
dur = json.load(open('dur.json')); lines = json.load(open('lines.json'))
GAP = 0.35
starts = []; t = 0.0
for d in dur:
    starts.append(t); t += d + GAP
TOTAL = t + 0.6
BG = (0.04, 0.07, 0.15); RED = (1.0, 0.23, 0.31); DRED = (0.55, 0.05, 0.1)
YEL = (0.96, 0.77, 0.26); WHITE = (1, 1, 1); PINK = (0.98, 0.62, 0.66); GREY = (0.45, 0.5, 0.6)
FONT = "Inter"
random.seed(4)

def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)
def back(x):
    x = max(0, min(1, x)); c = 1.7
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

def text(cr, s, x, y, size, col=WHITE, weight=cairo.FONT_WEIGHT_BOLD, align="c", alpha=1, scale=1):
    cr.save(); cr.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, weight); cr.set_font_size(size * scale)
    e = cr.text_extents(s)
    xx = x - e.width / 2 - e.x_bearing if align == "c" else x
    cr.move_to(xx, y)
    cr.text_path(s); cr.set_source_rgba(0, 0, 0, 0.55 * alpha); cr.set_line_width(size * scale * 0.14)
    cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke_preserve()
    cr.set_source_rgba(*col, alpha); cr.fill(); cr.restore()
    return e.width

def pill(cr, s, x, y, size, bg, fg=WHITE, alpha=1, scale=1):
    cr.save(); cr.select_font_face(FONT, 0, cairo.FONT_WEIGHT_BOLD); cr.set_font_size(size * scale)
    e = cr.text_extents(s); pw, ph = e.width + size * 0.9 * scale, size * 1.45 * scale
    rr(cr, x - pw / 2, y - ph / 2, pw, ph, ph / 2); cr.set_source_rgba(*bg, alpha); cr.fill()
    cr.move_to(x - e.width / 2 - e.x_bearing, y - e.height / 2 - e.y_bearing); cr.set_source_rgba(*fg, alpha); cr.show_text(s)
    cr.restore()

def rr(cr, x, y, w, h, r):
    cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); cr.close_path()

def bg(cr, t):
    g = cairo.RadialGradient(W / 2, H * 0.42, 50, W / 2, H * 0.42, 1300)
    g.add_color_stop_rgb(0, 0.09, 0.14, 0.28); g.add_color_stop_rgb(1, *BG)
    cr.set_source(g); cr.paint()
    # floating particles
    for i in range(40):
        px = (i * 197.3 + t * 12 * (1 + i % 3)) % W; py = (i * 311.7 - t * 20 * (1 + i % 2)) % H
        cr.arc(px, py, 2 + i % 3, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, 0.06); cr.fill()

# ---------- heart ----------
def heart_path(cr):
    cr.move_to(-40, -170)
    cr.curve_to(-200, -190, -270, -60, -240, 40)
    cr.curve_to(-210, 140, -120, 230, 10, 300)
    cr.curve_to(140, 220, 250, 110, 250, -10)
    cr.curve_to(250, -140, 160, -200, 60, -180)
    cr.curve_to(20, -175, -10, -175, -40, -170); cr.close_path()

def draw_heart(cr, cx, cy, s, beat, dead=0.0, arteries=0.0, flow_t=0.0, block=False):
    cr.save(); cr.translate(cx, cy); k = s * (1 + 0.045 * beat); cr.scale(k, k)
    # glow
    g = cairo.RadialGradient(0, 40, 30, 0, 40, 420); g.add_color_stop_rgba(0, 1, 0.2, 0.3, 0.35 + 0.2 * beat); g.add_color_stop_rgba(1, 1, 0.2, 0.3, 0)
    cr.set_source(g); cr.arc(0, 40, 420, 0, 2 * math.pi); cr.fill()
    # vessels on top
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.set_line_width(70); cr.set_source_rgb(0.85, 0.15, 0.22)
    cr.move_to(-20, -150); cr.curve_to(-20, -300, -170, -320, -190, -200); cr.stroke()  # aorta arch
    cr.set_line_width(60); cr.set_source_rgb(0.35, 0.45, 0.85)
    cr.move_to(60, -150); cr.curve_to(80, -260, 170, -270, 200, -230); cr.stroke()  # pulmonary
    # body
    heart_path(cr)
    g = cairo.LinearGradient(-250, -200, 250, 300); g.add_color_stop_rgb(0, 1, 0.38, 0.42); g.add_color_stop_rgb(1, 0.72, 0.06, 0.14)
    cr.set_source(g); cr.fill_preserve(); cr.set_source_rgba(0.4, 0, 0.05, 0.6); cr.set_line_width(6); cr.stroke()
    # dead region (lower left wedge)
    if dead > 0:
        cr.save(); heart_path(cr); cr.clip()
        cr.arc(-60, 210, 60 + 170 * dead, 0, 2 * math.pi); cr.set_source_rgba(0.32, 0.36, 0.48, 0.92); cr.fill(); cr.restore()
    # coronary arteries
    if arteries > 0:
        paths = [[(-20, -150), (-90, -60), (-120, 60), (-60, 230)], [(-20, -150), (60, -80), (150, 20), (170, 150)], [(-95, -30), (-180, 0), (-200, 80), (-190, 120)]]
        for pi_, p in enumerate(paths):
            cr.set_line_width(16); cr.set_source_rgba(1, 0.85, 0.8, arteries)
            cr.move_to(*p[0]); cr.curve_to(*p[1], *p[2], *p[3]); cr.stroke()
            # flowing dots
            for j in range(6):
                u = ((flow_t * 0.6 + j / 6) % 1)
                if block and pi_ == 0 and u > 0.45: continue
                x, y = bez(p, u); cr.arc(x, y, 9, 0, 2 * math.pi); cr.set_source_rgba(1, 1, 1, arteries); cr.fill()
        if block:
            x, y = bez(paths[0], 0.45); cr.arc(x, y, 22, 0, 2 * math.pi); cr.set_source_rgb(0.2, 0.02, 0.05); cr.fill()
            cr.arc(x, y, 30 + 6 * beat, 0, 2 * math.pi); cr.set_source_rgba(*YEL, 0.9); cr.set_line_width(6); cr.stroke()
    cr.restore()

def bez(p, u):
    a, b, c, d = p; m = 1 - u
    return (m**3 * a[0] + 3 * m * m * u * b[0] + 3 * m * u * u * c[0] + u**3 * d[0], m**3 * a[1] + 3 * m * m * u * b[1] + 3 * m * u * u * c[1] + u**3 * d[1])

def beat_at(t, bpm=72):
    ph = (t * bpm / 60) % 1
    return math.exp(-((ph - 0.05) ** 2) / 0.002) + 0.6 * math.exp(-((ph - 0.22) ** 2) / 0.002)

def ecg(cr, t, y, alpha=1, col=RED):
    cr.save(); cr.set_line_width(7); cr.set_source_rgba(*col, alpha); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, x in enumerate(range(0, W + 1, 6)):
        ph = ((x / W) * 2.2 - t * 1.2) % 1
        v = 0
        if 0.40 < ph < 0.44: v = -40 * math.sin((ph - 0.40) / 0.04 * math.pi)
        elif 0.47 < ph < 0.49: v = 30
        elif 0.49 < ph < 0.52: v = -170 * (1 - abs(ph - 0.505) / 0.015)
        elif 0.52 < ph < 0.54: v = 50
        elif 0.60 < ph < 0.68: v = -50 * math.sin((ph - 0.60) / 0.08 * math.pi)
        (cr.move_to if i == 0 else cr.line_to)(x, y + v)
    cr.stroke(); cr.restore()

# ---------- artery (longitudinal) ----------
CELLS = [(random.uniform(0, W + 200), random.uniform(-1, 1), random.uniform(0.7, 1.2)) for _ in range(46)]
def artery(cr, t, plaque=0.0, crack=0.0, clot=0.0, stopped=0.0):
    cy, R = 900, 250
    wall = 55
    # outer wall
    cr.rectangle(-10, cy - R - wall, W + 20, 2 * (R + wall)); cr.set_source_rgb(0.93, 0.55, 0.6); cr.fill()
    cr.rectangle(-10, cy - R, W + 20, 2 * R); cr.set_source_rgb(0.45, 0.03, 0.08); cr.fill()
    # plaque bumps (top & bottom), center x=W/2
    ph = 200 * ease(plaque)
    for sgn in (-1, 1):
        cr.save(); cr.translate(W / 2, cy + sgn * R); cr.scale(1, -sgn)
        cr.move_to(-330, 0); cr.curve_to(-160, 0, -150, ph, 0, ph); cr.curve_to(150, ph, 160, 0, 330, 0); cr.close_path()
        cr.set_source_rgb(*YEL); cr.fill_preserve(); cr.set_source_rgba(0.6, 0.4, 0, 0.6); cr.set_line_width(4); cr.stroke()
        # fat dots
        for i in range(9):
            x = -220 + i * 55; y = ph * (0.3 + 0.4 * ((i * 37) % 7) / 7) * (1 - abs(x) / 330)
            if ph > 20: cr.arc(x, y, 9, 0, 2 * math.pi); cr.set_source_rgba(1, 0.95, 0.7, 0.8); cr.fill()
        cr.restore()
    gapR = R - ph  # open lumen half-height at center
    # crack on top plaque
    if crack > 0:
        cr.save(); cr.set_source_rgba(1, 1, 1, min(1, crack * 2)); cr.set_line_width(12)
        pts = [(-120, 0), (-70, 45), (-30, 10), (10, 60), (60, 15), (110, 50)]
        cr.move_to(W / 2 + pts[0][0], cy - R + ph - 5 - pts[0][1] * 0)
        for x, y in pts[1:]: cr.line_to(W / 2 + x, cy - R + ph - 5 - y * crack)
        cr.stroke(); cr.restore()
    # blood cells
    speed = 260 * (1 - stopped)
    for i, (x0, yy, sc) in enumerate(CELLS):
        x = (x0 + t * speed) % (W + 200) - 100
        if stopped > 0 and x > W / 2 - 120:
            # piled up upstream; downstream cells drain away
            if x0 % 2 < 1: x = W / 2 - 140 - (i % 10) * 36
            else: continue
        lim = R - 40
        if abs(x - W / 2) < 330:
            narrow = ph * (1 - abs(x - W / 2) / 330)
            lim = max(10, R - narrow - 40)
        y = cy + yy * lim
        cr.save(); cr.translate(x, y); cr.scale(1.6 * sc, 1.0 * sc)
        cr.arc(0, 0, 26, 0, 2 * math.pi); cr.set_source_rgb(0.95, 0.15, 0.22); cr.fill()
        cr.arc(0, 0, 12, 0, 2 * math.pi); cr.set_source_rgb(0.8, 0.07, 0.14); cr.fill(); cr.restore()
    # clot
    if clot > 0:
        hh = (gapR + 70) * min(1, clot * 1.3); ww = 400 * clot
        cr.save(); cr.translate(W / 2, cy); cr.scale(ww, hh)
        cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore()
        g = cairo.RadialGradient(W / 2, cy, 10, W / 2, cy, 300); g.add_color_stop_rgb(0, 0.33, 0.02, 0.07); g.add_color_stop_rgb(1, 0.18, 0.0, 0.03)
        cr.set_source(g); cr.fill()
        random.seed(9)
        cr.set_source_rgba(0.98, 0.92, 0.85, 0.7 * clot); cr.set_line_width(4)
        for i in range(18):
            x1 = W / 2 + random.uniform(-0.9, 0.9) * ww; y1 = cy + random.uniform(-0.9, 0.9) * hh
            cr.move_to(x1, y1); cr.line_to(x1 + random.uniform(-80, 80) * clot, y1 + random.uniform(-60, 60) * clot); cr.stroke()
        for i in range(14):
            x1 = W / 2 + random.uniform(-0.8, 0.8) * ww; y1 = cy + random.uniform(-0.8, 0.8) * hh
            cr.arc(x1, y1, 14, 0, 2 * math.pi); cr.set_source_rgba(0.95, 0.15, 0.22, 0.9); cr.fill()
    return cy, R, ph

# ---------- captions ----------
def chunks(line, d):
    words = line.split(); out = []; i = 0
    while i < len(words):
        n = 3 if len(words) - i != 4 else 2
        out.append(" ".join(words[i:i + n])); i += n
    tot = sum(len(c) + 3 for c in out); t = 0; res = []
    for c in out:
        dd = d * (len(c) + 3) / tot; res.append((t, t + dd, c)); t += dd
    return res
CAP = []
for i, (s, d) in enumerate(zip(starts, dur)):
    for a, b, c in chunks(lines[i].replace("nine one one", "911").replace("twenty minutes", "20 minutes"), d): CAP.append((s + a, s + b, c))

def captions(cr, t):
    for a, b, c in CAP:
        if a <= t < b:
            p = back((t - a) / 0.12)
            text(cr, c.upper(), W / 2, 1420, 66, YEL if any(k in c.lower() for k in ("heart attack", "plaque", "clot", "911", "time is muscle", "oxygen", "die")) else WHITE, scale=0.85 + 0.15 * p)

def scene_idx(t):
    k = 0
    for i, s in enumerate(starts):
        if t >= s: k = i
    return k

def frame(cr, t):
    bg(cr, t)
    k = scene_idx(t); lt = t - starts[k]; D = dur[k] + GAP
    cr.save()
    z = 1 + 0.05 * (1 - ease(lt / 0.35))  # punch-in at scene start
    cr.translate(W / 2, H / 2); cr.scale(z, z); cr.translate(-W / 2, -H / 2)
    b = beat_at(t)
    if k == 0:
        draw_heart(cr, W / 2, 820, 1.25 * back(lt / 0.5), b)
        ecg(cr, t, 1180, 0.9)
        p = back((lt - 0.3) / 0.3)
        if lt > 0.3: text(cr, "EVERY 40 SECONDS", W / 2, 300, 92, YEL, scale=p)
        if lt > 0.8: text(cr, "someone in the U.S. has a heart attack", W / 2, 380, 42, WHITE, weight=cairo.FONT_WEIGHT_NORMAL, alpha=ease((lt - 0.8) / 0.3))
    elif k == 1:
        draw_heart(cr, W / 2, 860, 1.4, b, arteries=ease(lt / 0.8), flow_t=t)
        if lt > 1.2:
            a = ease((lt - 1.2) / 0.3)
            cr.set_source_rgba(*WHITE, a); cr.set_line_width(4); cr.move_to(W / 2 - 150, 760); cr.line_to(250, 520); cr.stroke()
            pill(cr, "CORONARY ARTERIES", 330, 490, 44, RED, alpha=a)
        text(cr, "THE HEART FEEDS ITSELF", W / 2, 300, 66, WHITE)
    elif k == 2:
        artery(cr, t, plaque=lt / (D * 0.9))
        yrs = int(1 + 29 * ease(lt / (D * 0.9)))
        text(cr, "PLAQUE BUILD-UP", W / 2, 300, 80, YEL)
        pill(cr, f"YEAR {yrs}", W / 2, 420, 48, (0.2, 0.25, 0.4))
        pill(cr, "PLAQUE", W / 2, 900, 46, (0.6, 0.42, 0.05), alpha=ease((lt - 1) / 0.4))
    elif k == 3:
        crack = ease((lt - 0.9) / 0.25); clot = ease((lt - 2.2) / 2.2) * 0.75
        flash = max(0, 1 - abs(lt - 1.0) / 0.12)
        artery(cr, t, plaque=1, crack=crack, clot=clot)
        if flash > 0: cr.set_source_rgba(1, 1, 1, 0.5 * flash); cr.paint()
        text(cr, "THE PLAQUE CRACKS", W / 2, 300, 80, WHITE)
        if lt > 2.4: pill(cr, "BLOOD CLOT", W / 2, 1230, 50, DRED, alpha=ease((lt - 2.4) / 0.3))
    elif k == 4:
        if lt < D * 0.5:
            artery(cr, t, plaque=1, crack=1, clot=0.75 + 0.25 * ease(lt / 0.6), stopped=ease(lt / 0.8))
            pill(cr, "BLOCKED", W / 2, 900, 60, (0.85, 0.1, 0.15), scale=back(lt / 0.3))
            text(cr, "BLOOD STOPS", W / 2, 300, 88, RED)
        else:
            l2 = lt - D * 0.5
            draw_heart(cr, W / 2, 860, 1.4, b * 0.6, dead=ease(l2 / 2.0) * 0.5, arteries=1, flow_t=t, block=True)
            text(cr, "NO OXYGEN", W / 2, 300, 92, (0.55, 0.7, 1.0), scale=back(l2 / 0.3))
    elif k == 5:
        draw_heart(cr, W / 2, 900, 1.3, b * 0.35, dead=0.5 + 0.5 * ease(lt / D), arteries=1, flow_t=t, block=True)
        mins = int(ease(lt / D) * 30)
        pill(cr, f"{mins:02d}:00 MIN", W / 2, 440, 54, (0.2, 0.25, 0.4))
        if lt > D * 0.55: text(cr, "TIME = MUSCLE", W / 2, 310, 100, YEL, scale=back((lt - D * 0.55) / 0.3))
        else: text(cr, "THE CLOCK IS TICKING", W / 2, 310, 70, WHITE)
    elif k == 6:
        text(cr, "WARNING SIGNS", W / 2, 300, 92, RED)
        items = [("CHEST PRESSURE", 0.0), ("PAIN IN ARM OR JAW", 1.0), ("SHORT OF BREATH", 2.3), ("COLD SWEAT", 3.4), ("NAUSEA / FATIGUE", 5.2)]
        for j, (s, at) in enumerate(items):
            if lt >= at:
                p = back((lt - at) / 0.3); y = 490 + j * 170
                cr.save(); rr(cr, 110, y - 75, 860, 150, 34); cr.set_source_rgba(1, 1, 1, 0.08 + 0.04 * p); cr.fill(); cr.restore()
                cr.arc(200, y, 44 * p, 0, 2 * math.pi); cr.set_source_rgb(*RED); cr.fill()
                text(cr, str(j + 1), 200, y + 22, 54, WHITE, scale=p)
                text(cr, s, 610, y + 20, 56, WHITE, scale=p)
    elif k == 7:
        f = 0.5 + 0.5 * math.sin(lt * 12)
        cr.set_source_rgba(0.9, 0.05, 0.1, 0.18 * f); cr.paint()
        text(cr, "CALL", W / 2, 700, 110, WHITE, scale=back(lt / 0.3))
        text(cr, "911", W / 2, 960, 300, RED, scale=back((lt - 0.1) / 0.35))
        if lt > 0.9: text(cr, "DON'T WAIT", W / 2, 1120, 80, YEL, scale=back((lt - 0.9) / 0.3))
    elif k == 8:
        draw_heart(cr, W / 2, 760, 0.9, b, arteries=1, flow_t=t)
        text(cr, "SHARE THIS", W / 2, 300, 88, YEL, scale=back(lt / 0.35))
        text(cr, "FOLLOW FOR MORE", W / 2, 1110, 58, WHITE)
    cr.restore()
    if k != 7 or True: captions(cr, t)
    if k >= 6: text(cr, "Educational only. Not medical advice.", W / 2, 1530, 30, (0.75, 0.8, 0.9), weight=cairo.FONT_WEIGHT_NORMAL)
    # progress bar
    cr.rectangle(0, 0, W * t / TOTAL, 10); cr.set_source_rgb(*RED); cr.fill()

surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); cr = cairo.Context(surf)
cr.set_antialias(cairo.ANTIALIAS_BEST)
n = int(TOTAL * FPS)
if len(sys.argv) > 1 and sys.argv[1] == "preview":
    for tt in map(float, sys.argv[2:]):
        frame(cr, tt); surf.write_to_png(f"prev_{tt}.png")
    sys.exit()
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "video.mp4"], stdin=subprocess.PIPE)
for i in range(n):
    frame(cr, i / FPS); surf.flush(); p.stdin.write(surf.get_data())
p.stdin.close(); p.wait()
json.dump({"starts": starts, "total": TOTAL}, open('timing.json', 'w'))
print("frames", n, "total", TOTAL)
