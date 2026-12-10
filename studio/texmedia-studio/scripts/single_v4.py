import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tm_paths as TP
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter, ImageStat
import math, colorsys

S = 2
W, H = 1080 * S, 1350 * S
Y = TP.ACCENT
WHITE = (255, 255, 255)
HB, HM, MONT, LOGO = TP.HB, TP.HM, TP.MONT, TP.LOGO
PHOTO_H = 860  # photo area height (design px)


def mont(size, weight):
    f = ImageFont.truetype(MONT, int(size * S)); f.set_variation_by_axes([weight]); return f


def cover(img, w, h, fx=0.5, fy=0.5, zoom=1.0):
    r = max(w / img.width, h / img.height) * zoom
    img = img.resize((math.ceil(img.width * r), math.ceil(img.height * r)), Image.LANCZOS)
    x = int((img.width - w) * fx); y = int((img.height - h) * fy)
    return img.crop((x, y, x + w, y + h))


def panel_color(img):
    sm = img.resize((60, 60)).convert("RGB")
    best, score = (40, 40, 60), -1
    px = list(sm.get_flattened_data()) if hasattr(sm,'get_flattened_data') else list(sm.getdata())
    # pick average of the more saturated pixels
    sat = [(colorsys.rgb_to_hsv(*(c / 255 for c in p)), p) for p in px]
    sat.sort(key=lambda t: t[0][1] * (0.3 + t[0][2]), reverse=True)
    top = [p for _, p in sat[: len(sat) // 5]]
    r = sum(p[0] for p in top) / len(top); g = sum(p[1] for p in top) / len(top); b = sum(p[2] for p in top) / len(top)
    h_, s_, v_ = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
    s_ = min(1, max(0.45, s_)); v_ = 0.42
    rr, gg, bb = colorsys.hsv_to_rgb(h_, s_, v_)
    return int(rr * 255), int(gg * 255), int(bb * 255)


def build(cfg):
    canvas = Image.new("RGB", (W, H), (6, 8, 14))
    src = Image.open(cfg["main"]).convert("RGB")
    ph = cover(src, W, PHOTO_H * S, *cfg.get("focus", (0.5, 0.5)), zoom=cfg.get("zoom", 1.0))
    ph = ImageEnhance.Brightness(ph).enhance(cfg.get("bright", 1.05))
    ph = ImageEnhance.Contrast(ph).enhance(1.15)
    ph = ph.filter(ImageFilter.UnsharpMask(radius=2 * S, percent=60, threshold=3))
    for (x0, y0, x1, y1, sx, sy) in cfg.get("patch", []):
        col = ph.getpixel((sx * S, sy * S))
        pm = Image.new("L", ph.size, 0)
        ImageDraw.Draw(pm).rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), radius=10 * S, fill=255)
        pm = pm.filter(ImageFilter.GaussianBlur(6 * S))
        ph = Image.composite(Image.new("RGB", ph.size, col), ph, pm)
    if cfg.get("blur"):
        bl = ph.filter(ImageFilter.GaussianBlur(7 * S)); m = Image.new("L", ph.size, 0); md = ImageDraw.Draw(m)
        for (x0, y0, x1, y1) in cfg["blur"]:
            md.ellipse((x0 * S, y0 * S, x1 * S, y1 * S), fill=255)
        ph = Image.composite(bl, ph, m.filter(ImageFilter.GaussianBlur(14 * S)))
    # soft fade at the bottom of the photo into the panel
    canvas.paste(ph, (0, 0))
    pc = cfg.get("panel") or TP.PANEL or panel_color(ph)
    # panel: colour at top -> near black at bottom
    panel = Image.new("RGB", (W, H - PHOTO_H * S))
    pd = ImageDraw.Draw(panel)
    for yy in range(panel.height):
        t = yy / panel.height
        k = (1 - t) ** 1.3
        c = tuple(int(6 + (pc[i] - 6) * k) for i in range(3))
        pd.line((0, yy, W, yy), fill=c)
    canvas.paste(panel, (0, PHOTO_H * S))
    d = ImageDraw.Draw(canvas)
    d.line((0, PHOTO_H * S, W, PHOTO_H * S), fill=(255, 255, 255), width=2 * S)

    # big "zoom" circle, bleeding off the left edge, top-left
    CD = cfg.get("cd", TP.CD)
    r = CD // 2 * S
    cx, cy = (CD // 2 - 70) * S, (CD // 2 + 60) * S
    if TP.CIRCLE_SIDE == "R":
        cx, cy = W - (CD // 2 - int(CD * 0.135)) * S, (150 + CD // 2) * S
    c = Image.open(cfg["circle"]).convert("RGB")
    if cfg.get("cbox"):
        c = c.crop(cfg["cbox"])
    c = cover(c, 2 * r, 2 * r)
    c = ImageEnhance.Contrast(c).enhance(1.1)
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).ellipse((cx - r, cy - r + 10 * S, cx + r, cy + r + 10 * S), fill=170)
    canvas = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, sh.filter(ImageFilter.GaussianBlur(18 * S)))
    mask = Image.new("L", (2 * r, 2 * r), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, 2 * r - 1, 2 * r - 1), fill=255)
    canvas.paste(c, (cx - r, cy - r), mask)
    d = ImageDraw.Draw(canvas)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=9 * S)

    # emoji sticker on the circle edge
    if cfg.get("emoji"):
        e = Image.open(cfg["emoji"] if os.path.exists(cfg["emoji"]) else TP.emoji(cfg["emoji"])).convert("RGBA")
        es = 104 * S
        e = e.resize((es, es), Image.LANCZOS)
        a = math.radians(cfg.get("eang", -20 if TP.CIRCLE_SIDE == "L" else 200))
        ex_, ey_ = int(cx + math.cos(a) * r - es / 2), int(cy + math.sin(a) * r - es / 2)
        # small dark disc behind like Tedroid
        d.ellipse((ex_ - 4 * S, ey_ - 4 * S, ex_ + es + 4 * S, ey_ + es + 4 * S), fill=(10, 10, 14))
        canvas.paste(e, (ex_, ey_), e)
        d = ImageDraw.Draw(canvas)

    # curved yellow arrow (14px): auto-placed where it contrasts most with the background
    def arrow_pts(ang_deg, reach):
        ang = math.radians(ang_deg)
        gap = r + 4 * S + 30 * S
        ex, ey = cx + math.cos(ang) * gap, cy + math.sin(ang) * gap
        sx, sy = cx + math.cos(ang) * (r + reach * S), cy + math.sin(ang) * (r + reach * S)
        bend = 0.17  # gentle curve
        qx, qy = cx + math.cos(ang - bend) * (r + reach * 0.62 * S), cy + math.sin(ang - bend) * (r + reach * 0.62 * S)
        pts = [((1 - t) ** 2 * sx + 2 * (1 - t) * t * qx + t ** 2 * ex, (1 - t) ** 2 * sy + 2 * (1 - t) * t * qy + t ** 2 * ey) for t in [i / 60 for i in range(61)]]
        return pts, (ex, ey), (qx, qy)
    def score(pts):
        tot, n = 0, 0
        for (x, y) in pts[::3]:
            if not (20 * S < x < W - 20 * S and 20 * S < y < (PHOTO_H - 110) * S):
                return -1
            # stay away from the logo zone
            if (x > W - 330 * S if TP.CIRCLE_SIDE == "L" else x < 330 * S) and y < 150 * S:
                return -1
            p = canvas.getpixel((int(x), int(y)))
            lum = 0.299 * p[0] + 0.587 * p[1] + 0.114 * p[2]
            dist = math.sqrt(sum((p[i] - TP.ARROW[i]) ** 2 for i in range(3)))
            tot += 0.75 * (255 - lum) + 0.25 * dist; n += 1
        return tot / n
    best = None
    angs = [a_ for a_ in range(-15, 100, 5) if not (-40 <= a_ <= 0)]
    if TP.CIRCLE_SIDE == "R": angs = [180 - a_ for a_ in angs]
    for ang_deg in angs:
        for reach in (190, 230):
            pts, e, q = arrow_pts(ang_deg, reach)
            sc = score(pts)
            if sc > 0 and (best is None or sc > best[0]):
                best = (sc, pts, e, q)
    if cfg.get("arrow"):
        pts, e, q = arrow_pts(*cfg["arrow"]); best = (0, pts, e, q)
    _, pts, (ex, ey), (qx, qy) = best
    tx, ty = ex - qx, ey - qy; L = math.hypot(tx, ty); ux, uy = tx / L, ty / L
    head = 40 * S
    bx, by = ex - ux * head, ey - uy * head
    shaft = [p for p in pts if (p[0] - ex) * ux + (p[1] - ey) * uy < -head * 0.6]
    # soft dark shadow under the arrow so it reads on any background
    shm = Image.new("L", (W, H), 0); sd = ImageDraw.Draw(shm)
    for i in range(len(shaft) - 1):
        sd.line((shaft[i], shaft[i + 1]), fill=150, width=22 * S)
    px0, py0 = -uy, ux
    sd.polygon([(ex, ey), (bx + px0 * head * 0.75, by + py0 * head * 0.75), (bx - px0 * head * 0.75, by - py0 * head * 0.75)], fill=150)
    canvas.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), shm.filter(ImageFilter.GaussianBlur(8 * S)))
    d = ImageDraw.Draw(canvas)
    for i in range(len(shaft) - 1):
        d.line((shaft[i], shaft[i + 1]), fill=TP.ARROW, width=14 * S)
    for p in shaft:
        d.ellipse((p[0] - 7 * S, p[1] - 7 * S, p[0] + 7 * S, p[1] + 7 * S), fill=TP.ARROW)
    px_, py_ = -uy, ux
    d.polygon([(ex, ey), (bx + px_ * head * 0.62, by + py_ * head * 0.62), (bx - px_ * head * 0.62, by - py_ * head * 0.62)], fill=TP.ARROW)

    # logo top-right
    logo = Image.open(LOGO).convert("RGBA")
    lh = 84 * S
    logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
    lx, ly_ = W - 40 * S - logo.width + 14 * S, 40 * S - 12 * S
    if TP.CIRCLE_SIDE == "R":
        lx = 40 * S  # Tech Fokus: logo top-left, away from the circle
    # soft dark halo so the white logo reads on bright photos
    a = logo.split()[3].point(lambda v: 200 if v > 10 else 0)
    halo = Image.new("L", (W, H), 0); halo.paste(a, (lx, ly_))
    halo = halo.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(14 * S))
    canvas = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), canvas, halo)
    canvas.paste(logo, (lx, ly_), logo)
    d = ImageDraw.Draw(canvas)

    # teaser pill on the photo bottom
    left = 60 * S
    if cfg.get("pill"):
        # texmedia tag: solid yellow, dark bold text, small arrow mark, straddles the photo/panel line
        fp = ImageFont.truetype(TP.HS, 29 * S)
        tw = d.textlength(cfg["pill"], font=fp)
        th = 56 * S
        y0 = (PHOTO_H - 22) * S - th
        mark = 30 * S
        x0 = left if TP.PILL_ALIGN == "L" else W - 60 * S - (mark + 30 * S + tw + 26 * S)
        d.rounded_rectangle((x0, y0, x0 + mark + 30 * S + tw + 26 * S, y0 + th), radius=10 * S, fill=Y)
        # arrow mark
        mx, my = x0 + 20 * S, y0 + th / 2
        d.polygon([(mx, my - 11 * S), (mx + 16 * S, my), (mx, my + 11 * S)], fill=TP.PILLTXT)
        d.text((x0 + mark + 22 * S, y0 + th / 2), cfg["pill"], font=fp, fill=TP.PILLTXT, anchor="lm")

    # headline in the panel
    size = cfg.get("hsize", 84)
    fs = ImageFont.truetype(HM, 30 * S)
    words = [(w_, col) for seg, col in cfg["head"] for w_ in seg.split()]
    while True:
        f = ImageFont.truetype(HB, size * S)
        spw = d.textlength(" ", font=f)
        lines, cur, cw = [], [], 0
        for w_, col in words:
            ww = d.textlength(w_, font=f)
            if cur and cw + spw + ww > 975 * S:
                lines.append(cur); cur, cw = [], 0
            cw = cw + (spw if cur else 0) + ww
            cur.append((w_, col))
        if cur: lines.append(cur)
        lhp = int(size * 1.12 * S)
        sub_lines = []
        if cfg.get("sub"):
            cur = ""
            for w_ in cfg["sub"].split():
                t = (cur + " " + w_).strip()
                if d.textlength(t, font=fs) > 900 * S and cur:
                    sub_lines.append(cur); cur = w_
                else:
                    cur = t
            if cur: sub_lines.append(cur)
        total = len(lines) * lhp + ((14 * S + len(sub_lines) * 40 * S) if sub_lines else 0)
        top_ok = (1228 * S - total) >= (PHOTO_H + 30) * S
        if (len(lines) <= 3 and top_ok) or size <= 54: break
        size -= 1
    cfg = dict(cfg, lines=lines)
    top_lim = (PHOTO_H + 30) * S
    y = top_lim + max(0, ((1228 * S - top_lim) - total) // 2)
    sp = spw
    for line in cfg["lines"]:
        x = left
        for seg, col in line:
            d.text((x, y), seg, font=f, fill=Y if col == "y" else WHITE)
            x += d.textlength(seg, font=f) + sp
        y += lhp
    if cfg.get("sub"):
        y += 14 * S
        if len(sub_lines) == 1 and cfg.get("dash", True):
            d.rounded_rectangle((left, y + 18 * S, left + 40 * S, y + 24 * S), radius=3 * S, fill=Y)
            d.text((left + 58 * S, y), sub_lines[0], font=fs, fill=(225, 229, 236))
        else:
            for sl in sub_lines:
                d.text((left, y), sl, font=fs, fill=(225, 229, 236)); y += 40 * S

    # footer
    fl = mont(23, 800); fc = mont(19, 600)
    ly = 1254 * S
    d.rectangle((left, ly + 6 * S, left + 16 * S, ly + 22 * S), fill=Y)
    d.text((left + 28 * S, ly), TP.LABEL, font=fl, fill=WHITE)
    if cfg.get("nav") and cfg.get("navbig"):
        # cover slide: swipe text twice as big, neatly sitting on the bottom line, right-aligned
        fn = mont(42, 800)
        d.text((W - 60 * S, 1284 * S), cfg["nav"], font=fn, fill=Y, anchor="rs")
    elif cfg.get("nav"):
        fn = mont(21, 700)
        cw = d.textlength(cfg["nav"], font=fn)
        d.text((W - 60 * S - cw, ly + 1 * S), cfg["nav"], font=fn, fill=Y)
    else:
        cw = d.textlength(cfg["cat"], font=fc)
        d.text((W - 60 * S - cw, ly + 3 * S), cfg["cat"], font=fc, fill=(170, 176, 188))
    TP.brand_line(d, (left, 1300 * S, W - 60 * S, 1306 * S))
    canvas.save(cfg["out"])
    print('saved', cfg['out'], 'size', size)


