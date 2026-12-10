"""Tech Fokus "Günün əsas texnoloji yenilikləri" carousel renderer — style F-N2 "Fokus kadrı" (camera viewfinder).
Own idea, nothing like texmedia's N1: glowing cyan->yellow ring (from the logo) on a deep-blue background,
every photo framed like a camera viewfinder (corner brackets, red REC dot, timecode), the circle is a
focus lens with tick marks, no 3x3 grid, no big numbers.
build(dict(kind="cover"|"news"|"cta", ...)) -> PNG 2160x2700 (design 1080x1350, S=2)."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tm_paths as TP
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

S = 2
W, H = 1080 * S, 1350 * S
BG0, BG1 = (16, 30, 78), (5, 9, 24)          # radial: centre -> edge
CYAN, YEL = (0, 194, 255), (255, 210, 0)
LIME = (163, 230, 53)                          # keyword colour (Tech Fokus accent)
RED = (239, 45, 58)                            # REC dot + arrow
WHITE, GREY = (255, 255, 255), (170, 182, 205)
HB, HX, HM, MONT, LOGO = TP.HB, TP.HX, TP.HM, TP.MONT, TP.LOGO


def mont(size, wght=800):
    f = ImageFont.truetype(MONT, size * S)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f


def cover(img, w, h, fx=0.5, fy=0.5):
    sc = max(w / img.width, h / img.height)
    img = img.resize((max(w, int(img.width * sc + 0.5)), max(h, int(img.height * sc + 0.5))), Image.LANCZOS)
    x = int((img.width - w) * fx); y = int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))


def background(ring_c=(540, 620), ring_r=640, a0=200, a1=345):
    """Deep-blue radial background + a big glowing ring arc fading cyan -> yellow (the logo ring)."""
    small = Image.new("RGB", (W // 4, H // 4))
    px = small.load(); cx, cy = small.width * 0.5, small.height * 0.42; R = math.hypot(small.width, small.height) * 0.62
    for y in range(small.height):
        for x in range(small.width):
            t = min(1, math.hypot(x - cx, y - cy) / R) ** 1.2
            px[x, y] = tuple(int(BG0[i] * (1 - t) + BG1[i] * t) for i in range(3))
    bg = small.resize((W, H), Image.BICUBIC)
    glow = Image.new("RGB", (W, H), (0, 0, 0)); gd = ImageDraw.Draw(glow)
    line = Image.new("RGB", (W, H), (0, 0, 0)); ld = ImageDraw.Draw(line)
    cx, cy, r = ring_c[0] * S, ring_c[1] * S, ring_r * S
    steps = 160
    for k in range(steps):
        t = k / (steps - 1); a = math.radians(a0 + (a1 - a0) * t); b = math.radians(a0 + (a1 - a0) * (k + 1) / (steps - 1))
        col = tuple(int(CYAN[i] * (1 - t) + YEL[i] * t) for i in range(3))
        p0 = (cx + math.cos(a) * r, cy + math.sin(a) * r); p1 = (cx + math.cos(b) * r, cy + math.sin(b) * r)
        gd.line((p0, p1), fill=col, width=26 * S); ld.line((p0, p1), fill=col, width=4 * S)
    glow = glow.resize((W // 4, H // 4)).filter(ImageFilter.GaussianBlur(10)).resize((W, H), Image.BICUBIC)
    from PIL import ImageChops
    bg = ImageChops.add(bg, ImageChops.multiply(glow, Image.new("RGB", (W, H), (120, 120, 120))))
    bg = ImageChops.lighter(bg, line)
    return bg


def wrap(d, words, font, maxw):
    sp = d.textlength(" ", font=font); lines, cur, cw = [], [], 0
    for w_, col in words:
        ww = d.textlength(w_, font=font)
        if cur and cw + sp + ww > maxw:
            lines.append(cur); cur, cw = [], 0
        cw += (sp if cur else 0) + ww; cur.append((w_, col))
    if cur: lines.append(cur)
    return lines


def headline(d, head, x, y, maxw, size, maxlines=3, minsize=44):
    words = [(w_, c) for seg, c in head for w_ in seg.split()]
    while True:
        f = ImageFont.truetype(HB, size * S)
        lines = wrap(d, words, f, maxw * S)
        if len(lines) <= maxlines or size <= minsize: break
        size -= 2
    lh = int(size * 1.12 * S); sp = d.textlength(" ", font=f)
    for ln in lines:
        xx = x * S
        for w_, c in ln:
            d.text((xx, y), w_, font=f, fill=LIME if c == "y" else WHITE)
            xx += d.textlength(w_, font=f) + sp
        y += lh
    return y


def subline(d, text, x, y, maxw, n=2):
    f = ImageFont.truetype(HM, 29 * S)
    for ln in wrap(d, [(w_, "w") for w_ in text.split()], f, maxw * S)[:n]:
        d.text((x * S, y), " ".join(w_ for w_, _ in ln), font=f, fill=GREY); y += 40 * S
    return y


def viewfinder(canvas, img_path, box, focus=(0.5, 0.5), rec_label=None, timecode=None):
    """Photo with rounded corners + white corner brackets + REC dot + timecode (camera viewfinder)."""
    x0, y0, x1, y1 = [v * S for v in box]
    w, h = x1 - x0, y1 - y0
    ph = cover(Image.open(img_path).convert("RGB"), w, h, *focus)
    # subtle vignette so the overlay text reads
    vg = Image.new("L", (w, h), 0); vd = ImageDraw.Draw(vg)
    for k in range(60):
        vd.rectangle((k * w // 400, k * h // 400, w - k * w // 400, h - k * h // 400), outline=int(140 * (1 - k / 60)))
    ph = Image.composite(Image.new("RGB", (w, h), (0, 0, 0)), ph, vg.filter(ImageFilter.GaussianBlur(30 * S)))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 28 * S, fill=255)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 16 * S, x1, y1 + 16 * S), 30 * S, fill=170)
    canvas = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(22 * S)))
    canvas.paste(ph, (x0, y0), m)
    d = ImageDraw.Draw(canvas)
    L, t, p = 64 * S, 6 * S, 26 * S
    for (cx, cy, sx, sy) in [(x0 + p, y0 + p, 1, 1), (x1 - p, y0 + p, -1, 1), (x0 + p, y1 - p, 1, -1), (x1 - p, y1 - p, -1, -1)]:
        d.line((cx, cy, cx + sx * L, cy), fill=WHITE, width=t); d.line((cx, cy, cx, cy + sy * L), fill=WHITE, width=t)
    if rec_label:
        f = mont(21, 800); rx, ry = x0 + p + 22 * S, y0 + p + 22 * S
        d.ellipse((rx, ry + 4 * S, rx + 18 * S, ry + 22 * S), fill=RED)
        d.text((rx + 30 * S, ry), rec_label, font=f, fill=WHITE)
    if timecode:
        f = mont(21, 700); tw = d.textlength(timecode, font=f)
        d.text((x1 - p - 22 * S - tw, y1 - p - 22 * S - 24 * S), timecode, font=f, fill=WHITE)
    return canvas


def lens(canvas, img_path, cx, cy, r, cbox=None):
    """Focus-lens circle: photo inside, white rim, outer tick ring (camera focus)."""
    cx, cy, r = cx * S, cy * S, r * S
    c = Image.open(img_path).convert("RGB")
    if cbox: c = c.crop(cbox)
    c = ImageEnhance.Contrast(cover(c, 2 * r, 2 * r)).enhance(1.08)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((cx - r, cy - r + 14 * S, cx + r, cy + r + 14 * S), fill=180)
    canvas = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(22 * S)))
    m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    canvas.paste(c, (cx - r, cy - r), m)
    d = ImageDraw.Draw(canvas)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=8 * S)
    ro = r + 22 * S
    for k in range(72):
        a = math.radians(k * 5); ln = 14 * S if k % 6 == 0 else 7 * S
        col = tuple(int(CYAN[i] * (1 - k / 71) + YEL[i] * (k / 71)) for i in range(3))
        d.line((cx + math.cos(a) * ro, cy + math.sin(a) * ro, cx + math.cos(a) * (ro + ln), cy + math.sin(a) * (ro + ln)), fill=col, width=3 * S)
    # tiny crosshair at the lens centre
    d.line((cx - 16 * S, cy, cx + 16 * S, cy), fill=WHITE, width=2 * S); d.line((cx, cy - 16 * S, cx, cy + 16 * S), fill=WHITE, width=2 * S)
    return canvas


def arrow(canvas, sx, sy, ex, ey, bend=0.2):
    sx, sy, ex, ey = sx * S, sy * S, ex * S, ey * S
    d = ImageDraw.Draw(canvas)
    mx, my = (sx + ex) / 2, (sy + ey) / 2; ln = math.hypot(ex - sx, ey - sy)
    nx, ny = -(ey - sy) / ln, (ex - sx) / ln
    qx, qy = mx + nx * bend * ln, my + ny * bend * ln
    pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * qx + t * t * ex, (1 - t) ** 2 * sy + 2 * (1 - t) * t * qy + t * t * ey) for t in [i / 60 for i in range(61)]]
    tx, ty = ex - qx, ey - qy; L = math.hypot(tx, ty); ux, uy = tx / L, ty / L
    head = 40 * S; bx, by = ex - ux * head, ey - uy * head
    shaft = [p for p in pts if (p[0] - ex) * ux + (p[1] - ey) * uy < -head * 0.6]
    def tri(k):
        return [(ex + ux * k, ey + uy * k), (bx - uy * (head * 0.62 + k) - ux * k, by + ux * (head * 0.62 + k) - uy * k),
                (bx + uy * (head * 0.62 + k) - ux * k, by - ux * (head * 0.62 + k) - uy * k)]
    d.line(shaft, fill=(8, 12, 30), width=24 * S, joint="curve"); d.polygon(tri(5 * S), fill=(8, 12, 30))
    d.line(shaft, fill=RED, width=14 * S, joint="curve")
    d.ellipse((shaft[0][0] - 7 * S, shaft[0][1] - 7 * S, shaft[0][0] + 7 * S, shaft[0][1] + 7 * S), fill=RED)
    d.polygon(tri(0), fill=RED)


def logo_left(canvas, x=52, y=44, h=64):
    lg = Image.open(LOGO).convert("RGBA"); lh = h * S
    lg = lg.resize((int(lg.width * lh / lg.height), lh), Image.LANCZOS)
    canvas.paste(lg, (x * S, y * S), lg)
    return lg.width


def date_pill(d, date):
    f = mont(20, 800); txt = "CANLI  ·  " + date; tw = d.textlength(txt, font=f)
    x1 = W - 52 * S; x0 = x1 - tw - 64 * S; y0 = 56 * S
    d.rounded_rectangle((x0, y0, x1, y0 + 42 * S), 21 * S, outline=(255, 255, 255), width=2 * S)
    d.ellipse((x0 + 18 * S, y0 + 14 * S, x0 + 32 * S, y0 + 28 * S), fill=RED)
    d.text((x0 + 42 * S, y0 + 10 * S), txt, font=f, fill=WHITE)


def footer(d, nav, big=False):
    ly = 1254 * S
    d.rectangle((60 * S, ly + 6 * S, 72 * S, ly + 18 * S), fill=LIME)
    d.text((84 * S, ly), TP.LABEL, font=mont(21, 800), fill=WHITE)
    if big:
        f = mont(27, 800); aw = 40 * S
        tx = W - 60 * S - aw - 12 * S - d.textlength(nav, font=f)
        d.text((tx, ly - 5 * S), nav, font=f, fill=LIME)
        ax, ay = W - 60 * S - aw, ly + 12 * S
        d.line((ax, ay, ax + aw - 10 * S, ay), fill=LIME, width=5 * S)
        d.polygon([(ax + aw, ay), (ax + aw - 16 * S, ay - 11 * S), (ax + aw - 16 * S, ay + 11 * S)], fill=LIME)
    elif nav:
        f = mont(21, 700); d.text((W - 60 * S - d.textlength(nav, font=f), ly + 1 * S), nav, font=f, fill=LIME)
    TP.brand_line(d, (60 * S, 1300 * S, W - 60 * S, 1306 * S))


def build(cfg):
    kind = cfg["kind"]
    if kind == "cover":
        canvas = background(ring_c=(540, 445), ring_r=600, a0=160, a1=380)
        canvas = viewfinder(canvas, cfg["main"], (52, 130, 1028, 760), cfg.get("focus", (0.5, 0.5)),
                            rec_label="GÜNÜN XƏBƏRLƏRİ", timecode=None)
        canvas = lens(canvas, cfg["circle"], 838, 700, 128, cfg.get("cbox"))
        arrow(canvas, *cfg.get("arrow", (560, 560, 690, 660)))
        d = ImageDraw.Draw(canvas)
        logo_left(canvas); date_pill(d, cfg["date"])
        y = headline(d, cfg["head"], 60, 868 * S, 960, cfg.get("hsize", 96), maxlines=2)
        y += 16 * S
        # three teaser stories as small "focus" chips
        f = ImageFont.truetype(HM, 27 * S); x = 60 * S
        for t in cfg.get("teasers", [])[:3]:
            d.text((x + 26 * S, y), t, font=f, fill=GREY)
            d.line((x, y + 20 * S, x + 14 * S, y + 20 * S), fill=LIME, width=4 * S)
            y += 40 * S
        footer(d, cfg.get("nav", "Tamamını oxumaq üçün sağa sürüşdür"), big=True)
    elif kind == "news":
        canvas = background(ring_c=(540, 465), ring_r=600, a0=160, a1=380)
        canvas = viewfinder(canvas, cfg["main"], (52, 130, 1028, 800), cfg.get("focus", (0.5, 0.5)),
                            rec_label=cfg["chip"], timecode=cfg["tag"])
        canvas = lens(canvas, cfg["circle"], 830, 330, 118, cfg.get("cbox"))
        arrow(canvas, *cfg.get("arrow", (520, 560, 690, 410)))
        d = ImageDraw.Draw(canvas)
        logo_left(canvas); date_pill(d, cfg["date"])
        y = headline(d, cfg["head"], 60, 850 * S, 960, cfg.get("hsize", 64), maxlines=3)
        y += 12 * S
        subline(d, cfg["sub"], 60, y, 960)
        footer(d, cfg.get("nav"))
    else:  # cta
        canvas = background(ring_c=(540, 520), ring_r=360, a0=0, a1=359)
        canvas = lens(canvas, cfg["circle"], 540, 520, 250, cfg.get("cbox"))
        d = ImageDraw.Draw(canvas)
        qr = 72 * S; qx, qy = 540 * S + 200 * S, 330 * S
        d.ellipse((qx - qr, qy - qr, qx + qr, qy + qr), fill=RED, outline=WHITE, width=7 * S)
        d.text((qx, qy + 4 * S), "?", font=ImageFont.truetype(HX, 100 * S), fill=WHITE, anchor="mm")
        logo_left(canvas); date_pill(d, cfg["date"])
        y = headline(d, cfg["head"], 60, 920 * S, 960, cfg.get("hsize", 70), maxlines=3)
        y += 12 * S
        subline(d, cfg["sub"], 60, y, 960)
        footer(d, cfg.get("nav"))
    canvas.save(cfg["out"])
    print("saved", cfg["out"])
