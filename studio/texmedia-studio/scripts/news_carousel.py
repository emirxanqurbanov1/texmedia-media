"""texmedia "Günün xəbərləri" digest carousel renderer (style N1)."""
import math
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tm_paths as TP
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

S = 2
W, H = 1080 * S, 1350 * S
Y = TP.ACCENT
BG = TP.BG
WHITE = (255, 255, 255)
GREY = (184, 189, 200)
DIM = TP.DIM
HB, HX, HM, MONT, LOGO = TP.HB, TP.HX, TP.HM, TP.MONT, TP.LOGO

CARD = (48, 150, 1032, 870)          # photo card (design px)
CR = 300                              # circle diameter
CC = (858, 330)                       # circle centre


def f(path, size):
    return ImageFont.truetype(path, int(size * S))


def mont(size, weight):
    ft = ImageFont.truetype(MONT, int(size * S)); ft.set_variation_by_axes([weight]); return ft


def cover(img, w, h, fx=0.5, fy=0.5, zoom=1.0):
    r = max(w / img.width, h / img.height) * zoom
    img = img.resize((math.ceil(img.width * r), math.ceil(img.height * r)), Image.LANCZOS)
    x = int((img.width - w) * fx); y = int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))


def rmask(w, h, rad):
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), rad, fill=255)
    return m


def shadow(canvas, box, rad, alpha=150, blur=22, off=10, ellipse=False):
    sh = Image.new("L", (W, H), 0)
    dd = ImageDraw.Draw(sh)
    b = (box[0], box[1] + off * S, box[2], box[3] + off * S)
    (dd.ellipse if ellipse else (lambda bb, fill: dd.rounded_rectangle(bb, rad, fill=fill)))(b, fill=alpha)
    return Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(blur * S)))


def wrap(segs, font, maxw, d):
    words = []
    for t, c in segs:
        for w_ in t.split():
            words.append((w_, c))
    lines, cur = [], []
    for w_ in words:
        test = " ".join(x[0] for x in cur + [w_])
        if cur and d.textlength(test, font=font) > maxw:
            lines.append(cur); cur = [w_]
        else:
            cur.append(w_)
    if cur: lines.append(cur)
    return lines


def wrap_plain(text, font, maxw, d):
    return [" ".join(x[0] for x in l) for l in wrap([(text, "w")], font, maxw, d)]


def build(cfg):
    canvas = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    # faint dot grid texture
    for gx in range(30, 1080, 36):
        for gy in range(30, 1350, 36):
            d.point((gx * S, gy * S), fill=TP.DOT)
    x0, y0, x1, y1 = [v * S for v in cfg.get('card', CARD)]
    cw, ch = x1 - x0, y1 - y0
    rad = 34 * S

    # ---- card content
    if cfg.get("grid"):
        card = Image.new("RGB", (cw, ch), (30, 32, 40))
        cols, rows = cfg.get("gridcr", (2, 2))
        gap = 8 * S
        tw = (cw - gap * (cols - 1)) // cols; th = (ch - gap * (rows - 1)) // rows
        cd = ImageDraw.Draw(card)
        fnum = f(HX, 34 if rows > 1 and cols > 2 else 40)
        for i, src in enumerate(cfg["grid"]):
            cx_, cy_ = (i % cols) * (tw + gap), (i // cols) * (th + gap)
            t = cover(Image.open(src).convert("RGB"), tw, th)
            t = ImageEnhance.Brightness(t).enhance(0.78)
            card.paste(t, (cx_, cy_))
            lab = f"{i + 1:02d}"
            bw = cd.textlength(lab, font=fnum) + 24 * S
            by_ = cy_ + th - 66 * S if cfg.get('badge_bottom') else cy_ + 14 * S
            cd.rounded_rectangle((cx_ + 14 * S, by_, cx_ + 14 * S + bw, by_ + 52 * S), 10 * S, fill=Y)
            cd.text((cx_ + 26 * S, by_ + 5 * S), lab, font=fnum, fill=BG)
    else:
        card = cover(Image.open(cfg["main"]).convert("RGB"), cw, ch, *cfg.get("focus", (0.5, 0.5)), zoom=cfg.get("zoom", 1.0))
        card = ImageEnhance.Brightness(card).enhance(cfg.get("bright", 1.0))
    # bottom fade inside card so the number sits on it
    fade = Image.new("L", (cw, ch), 0)
    fd = ImageDraw.Draw(fade)
    for i in range(int(ch * 0.35)):
        a = int(170 * (i / (ch * 0.35)) ** 1.6)
        fd.line((0, ch - 1 - (int(ch * 0.35) - i), cw, ch - 1 - (int(ch * 0.35) - i)), fill=a)
    card = Image.composite(Image.new("RGB", (cw, ch), (0, 0, 0)), card, fade)
    canvas = shadow(canvas, (x0, y0, x1, y1), rad)
    canvas.paste(card, (x0, y0), rmask(cw, ch, rad))
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((x0, y0, x1, y1), rad, outline=(255, 255, 255, 40), width=2 * S)

    # ---- header
    fh = mont(23, 800)
    hx, hy = 60 * S, 58 * S
    d.ellipse((hx, hy + 6 * S, hx + 16 * S, hy + 22 * S), fill=Y)
    d.text((hx + 28 * S, hy), "GÜNÜN XƏBƏRLƏRİ", font=fh, fill=WHITE)
    tw_ = d.textlength("GÜNÜN XƏBƏRLƏRİ", font=fh)
    d.text((hx + 28 * S + tw_ + 14 * S, hy), "·  " + cfg["date"], font=fh, fill=Y)
    # logo
    logo = Image.open(LOGO).convert("RGBA")
    lh = 62 * S
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    canvas.paste(logo, (W - 48 * S - logo.width + 10 * S, 40 * S), logo)
    # progress segments (8 news)
    n, cur = 8, cfg.get("idx", 0)      # idx 0 = cover, 1..8 news, 9 = cta
    segw = (984 * S - 7 * 8 * S) / n
    for i in range(n):
        sx = 48 * S + i * (segw + 8 * S)
        col = Y if (i + 1 <= cur) else DIM
        if cur == 0 or cur > n: col = Y if cur > n else DIM
        d.rounded_rectangle((sx, 116 * S, sx + segw, 122 * S), 3 * S, fill=col)

    # ---- circle (overlaps card bottom-right)
    r = CR // 2 * S
    cx, cy = cfg.get('cc', CC)[0] * S, cfg.get('cc', CC)[1] * S
    # RULE (this carousel only): the circle must sit fully INSIDE the photo card, >=22 px from every edge
    m_ = 22 * S
    cx = max(x0 + r + m_, min(cx, x1 - r - m_)); cy = max(y0 + r + m_, min(cy, y1 - r - m_))
    canvas = shadow(canvas, (cx - r, cy - r, cx + r, cy + r), 0, alpha=180, blur=20, off=10, ellipse=True)
    c = Image.open(cfg["circle"]).convert("RGB")
    if cfg.get("cbox"): c = c.crop(cfg["cbox"])
    c = ImageEnhance.Contrast(cover(c, 2 * r, 2 * r, *cfg.get("cfocus", (0.5, 0.5)))).enhance(1.08)
    m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    canvas.paste(c, (cx - r, cy - r), m)
    d = ImageDraw.Draw(canvas)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=9 * S)

    # ---- yellow arrow from the photo toward the circle (auto: darkest path)
    lum = canvas.convert("L")
    gap, head = 26 * S, 38 * S

    def pts_for(ang, reach):
        a = math.radians(ang)
        ex, ey = cx + math.cos(a) * (r + gap), cy + math.sin(a) * (r + gap)
        sx, sy = cx + math.cos(a) * (r + gap + reach * S), cy + math.sin(a) * (r + gap + reach * S)
        mx, my = (sx + ex) / 2, (sy + ey) / 2
        nx, ny = -(ey - sy), (ex - sx); L = math.hypot(nx, ny)
        bend = 0.17 * math.hypot(ex - sx, ey - sy)
        qx, qy = mx + nx / L * bend, my + ny / L * bend
        pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * qx + t * t * ex, (1 - t) ** 2 * sy + 2 * (1 - t) * t * qy + t * t * ey)
               for t in [i / 40 for i in range(41)]]
        return pts, (ex, ey), (qx, qy)

    best = None
    for ang in cfg.get("angs", range(115, 225, 5)):
        for reach in (170, 210):
            pts, e, q = pts_for(ang, reach)
            ok = all(x0 + 30 * S < p[0] < x1 - 30 * S and y0 + 30 * S < p[1] < y1 - 20 * S for p in pts)
            if not ok: continue
            vals = [lum.getpixel((int(p[0]), int(p[1]))) for p in pts]
            sc = 255 - sum(vals) / len(vals)
            if best is None or sc > best[0]: best = (sc, pts, e, q)
    if cfg.get("arrow"): pts, e, q = pts_for(*cfg["arrow"]); best = (0, pts, e, q)
    _, pts, (ex, ey), (qx, qy) = best
    tx, ty = ex - qx, ey - qy; L = math.hypot(tx, ty); ux, uy = tx / L, ty / L
    bx, by = ex - ux * head, ey - uy * head
    shaft = [p for p in pts if (p[0] - ex) * ux + (p[1] - ey) * uy < -head * 0.6]
    tri = [(ex, ey), (bx - uy * head * 0.62, by + ux * head * 0.62), (bx + uy * head * 0.62, by - ux * head * 0.62)]
    sh = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(sh)
    sd.line([(p[0] + 3 * S, p[1] + 5 * S) for p in shaft], fill=170, width=18 * S, joint="curve")
    sd.polygon([(p[0] + 3 * S, p[1] + 5 * S) for p in tri], fill=170)
    canvas = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(7 * S)))
    d = ImageDraw.Draw(canvas)
    d.line(shaft, fill=BG, width=20 * S, joint="curve")
    d.polygon([(ex + ux * 4 * S, ey + uy * 4 * S), (bx - uy * head * 0.72 - ux * 3 * S, by + ux * head * 0.72 - uy * 3 * S), (bx + uy * head * 0.72 - ux * 3 * S, by - ux * head * 0.72 - uy * 3 * S)], fill=BG)
    d.line(shaft, fill=Y, width=14 * S, joint="curve")
    d.ellipse((shaft[0][0] - 7 * S, shaft[0][1] - 7 * S, shaft[0][0] + 7 * S, shaft[0][1] + 7 * S), fill=Y)
    d.polygon(tri, fill=Y)

    # ---- big number straddling the card's bottom edge
    fbig = f(HX, cfg.get("numsize", 200))
    num = cfg.get("num")
    if num:
        bb = d.textbbox((0, 0), num, font=fbig)
        nx_, ny_ = 52 * S - bb[0], y1 - (bb[3] - bb[1]) * 0.55 - bb[1]
        d.text((nx_, ny_), num, font=fbig, fill=Y, stroke_width=7 * S, stroke_fill=BG)
        nb = d.textbbox((nx_, ny_), num, font=fbig)
    else:
        nb = (0, 0, 60 * S - 22 * S, y1)
    # chip beside the number, below the card
    fc = mont(20, 800)
    chip = cfg.get("chip")
    chy = y1 - 22 * S
    if chip:
        cwid = d.textlength(chip, font=fc) + 30 * S
        chx, chy = nb[2] + 22 * S, y1 + 20 * S
        d.rounded_rectangle((chx, chy, chx + cwid, chy + 42 * S), 21 * S, outline=Y, width=2 * S)
        d.text((chx + 15 * S, chy + 9 * S), chip, font=fc, fill=Y)

    # ---- headline + sub
    top = max(nb[3], chy + 42 * S) + 26 * S
    bottom = 1222 * S
    size = cfg.get("hsize", 70)
    while True:
        fhd = f(HB, size)
        lines = wrap(cfg["head"], fhd, 960 * S, d)
        fs = f(HM, 29)
        subl = wrap_plain(cfg["sub"], fs, 960 * S, d) if cfg.get("sub") else []
        lh_ = int(size * 1.12 * S); slh = int(29 * 1.38 * S)
        tot = len(lines) * lh_ + (18 * S + len(subl) * slh if subl else 0)
        if (len(lines) <= 3 and len(subl) <= 2 and tot <= bottom - top) or size <= 46: break
        size -= 2
    yy = top
    for ln in lines:
        xx = 60 * S
        for i, (w_, col) in enumerate(ln):
            t = w_ + (" " if i < len(ln) - 1 else "")
            d.text((xx, yy), t, font=fhd, fill=Y if col == "y" else WHITE)
            xx += d.textlength(t, font=fhd)
        yy += lh_
    if subl:
        yy += 18 * S
        for s_ in subl:
            d.text((60 * S, yy), s_, font=fs, fill=GREY); yy += slh

    # ---- footer
    ly = 1254 * S
    d.rectangle((60 * S, ly + 6 * S, 72 * S, ly + 18 * S), fill=Y)
    d.text((84 * S, ly), TP.LABEL, font=mont(21, 800), fill=WHITE)
    fn = mont(21, 700)
    nav = cfg.get("nav", "")
    if cfg.get("bignav"):
        # cover: bigger plain yellow swipe text above the yellow line (no background)
        fb = mont(28, 800)
        t = cfg["bignav"]
        aw = 40 * S
        tx2 = W - 60 * S - aw - 14 * S - d.textlength(t, font=fb)
        d.text((tx2, ly - 6 * S), t, font=fb, fill=Y)
        ax, ay = W - 60 * S - aw, ly + 12 * S
        d.line((ax, ay, ax + aw - 10 * S, ay), fill=Y, width=5 * S)
        d.polygon([(ax + aw, ay), (ax + aw - 16 * S, ay - 11 * S), (ax + aw - 16 * S, ay + 11 * S)], fill=Y)
    else:
        d.text((W - 60 * S - d.textlength(nav, font=fn), ly + 1 * S), nav, font=fn, fill=Y)
    TP.brand_line(d, (60 * S, 1300 * S, W - 60 * S, 1306 * S))
    canvas.save(cfg["out"])
    print("saved", cfg["out"], size, len(lines), len(subl))
