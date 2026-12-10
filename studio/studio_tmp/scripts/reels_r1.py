"""texmedia Reels style R1 renderer (1080x1920)."""
import math, subprocess, sys
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tm_paths as TP
from PIL import Image, ImageDraw, ImageFont, ImageFilter

import importlib.util
_spec = importlib.util.spec_from_file_location("cfg", sys.argv[1]); C = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(C)
SRC = C.SRC
OUT = C.OUT
W, H, FPS = 1080, 1920, 30
Y = TP.ACCENT; BG = TP.BG; WHITE = (255, 255, 255); DARK = TP.DARKTXT
HB, HX, MONT, LOGO = TP.HB, TP.HX, TP.MONT, TP.LOGO

CX0, CY0, CW = 60, 540, 960            # video card
SW, SH = C.SW, C.SH
CH = min(round(CW * SH / SW), 1080)      # card bottom <= 1620
CROPY = getattr(C, "CROPY", 0.5)
CY1 = CY0 + CH
R = 130; CC = getattr(C, 'CC', ((795 if TP.REEL_SIDE == 'R' else 245), CY0 + 40 + R + 8))   # circle fully inside the card
DUR = C.DUR

TITLE = C.TITLE
CAPS = C.CAPS


def mont(size, weight):
    f = ImageFont.truetype(MONT, size); f.set_variation_by_axes([weight]); return f


def ease_out(t):
    t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3


def back_out(t):
    t = max(0.0, min(1.0, t)); c = 1.7
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def emoji(code, size):
    return Image.open(TP.emoji(code)).convert("RGBA").resize((size, size), Image.LANCZOS)


# ---------- static background
bg = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(bg)
for gx in range(30, W, 36):
    for gy in range(30, H, 36):
        d.point((gx, gy), fill=TP.DOT)
# header (y=248)
d.ellipse((60, 258, 76, 274), fill=Y)
d.text((90, 251), TP.LABEL, font=mont(26, 800), fill=WHITE)
logo = Image.open(LOGO).convert("RGBA")
lh = 54; logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
bg.paste(logo, (940 - logo.width, 238), logo)
# card shadow
sh = Image.new("L", (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle((CX0, CY0 + 14, CX0 + CW, CY1 + 14), 36, fill=170)
bg = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), bg, sh.filter(ImageFilter.GaussianBlur(24)))
CARD_MASK = Image.new("L", (CW, CH), 0)
ImageDraw.Draw(CARD_MASK).rounded_rectangle((0, 0, CW - 1, CH - 1), 34, fill=255)

# ---------- title layout (word positions)
TF = ImageFont.truetype(HB, 70)
tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
words = []
for t, c in TITLE:
    words.append((t, c))
lines, cur, maxw = [], [], 880
for w_ in words:
    test = " ".join(x[0] for x in cur + [w_])
    if cur and tmp.textlength(test, font=TF) + (70 if w_[1] == "h" else 0) > maxw:
        lines.append(cur); cur = [w_]
    else:
        cur.append(w_)
lines.append(cur)
LH = 84
title_y0 = 318
WORDPOS = []
for li, ln in enumerate(lines):
    x = 60
    for (t, c) in ln:
        if c == 'h': x += 14
        WORDPOS.append((t, c, x, title_y0 + li * LH))
        x += tmp.textlength(t + " ", font=TF) + (18 if c == "h" else 0)
TITLE_BOTTOM = title_y0 + len(lines) * LH


def draw_title(img, tsec, static=False):
    static = True  # approved 9 Dec 2026: main title is on screen, fully drawn, from 0.0 s to the end (no animation)
    dd = ImageDraw.Draw(img)
    for i, (t, c, x, y) in enumerate(WORDPOS):
        st = 0.05 + i * 0.07
        p = 1.0 if static else ease_out((tsec - st) / 0.25)
        if p <= 0: continue
        dy = int((1 - p) * 26)
        if c == "h":
            tw = dd.textlength(t, font=TF)
            hp = 1.0 if static else ease_out((tsec - st - 0.1) / 0.3)
            dd.rounded_rectangle((x - 12, y + 6 + dy, x - 12 + (tw + 24) * hp, y + 88 + dy), 13, fill=Y)
            dd.text((x, y + dy), t, font=TF, fill=DARK if hp > 0.5 else WHITE)
            e = emoji(C.TITLE_EMOJI, 64)
            if p > 0.9: img.paste(e, (int(x + tw + 26), y + 12), e)
        else:
            col = tuple(int(v * p + 13 * (1 - p)) for v in WHITE)
            dd.text((x, y + dy), t, font=TF, fill=col)


# ---------- circle content (suitcase close-up)
circ = Image.open(C.CIRC_IMG).convert("RGB").crop(C.CIRC_BOX).resize((2 * R, 2 * R), Image.LANCZOS)
CMASK = Image.new("L", (2 * R, 2 * R), 0); ImageDraw.Draw(CMASK).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
EM_CIRCLE = emoji(C.CIRC_EMOJI, 84)


def arrow_pts(ang, reach, bend=0.17):
    cx, cy = CC; gap = 26
    a = math.radians(ang)
    ex, ey = cx + math.cos(a) * (R + gap), cy + math.sin(a) * (R + gap)
    sx, sy = cx + math.cos(a) * (R + gap + reach), cy + math.sin(a) * (R + gap + reach)
    mx, my = (sx + ex) / 2, (sy + ey) / 2
    nx, ny = -(ey - sy), (ex - sx); L = math.hypot(nx, ny)
    b = bend * math.hypot(ex - sx, ey - sy)
    qx, qy = mx + nx / L * b, my + ny / L * b
    return [((1 - t) ** 2 * sx + 2 * (1 - t) * t * qx + t * t * ex, (1 - t) ** 2 * sy + 2 * (1 - t) * t * qy + t * t * ey) for t in [i / 40 for i in range(41)]], (qx, qy)


ARROW = arrow_pts(*C.ARROW)


def draw_circle_arrow(img, tsec, static=False):
    p = 1.0 if static else back_out((tsec - 0.7) / 0.45) * (1 - ease_out((tsec - C.CIRC_END) / 0.3))
    if p <= 0: return img
    cx, cy = CC; r = max(1, int(R * p))
    shl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(shl).ellipse((cx - r, cy - r + 10, cx + r, cy + r + 10), fill=170)
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, shl.filter(ImageFilter.GaussianBlur(18)))
    c = circ.resize((2 * r, 2 * r)); m = CMASK.resize((2 * r, 2 * r))
    img.paste(c, (cx - r, cy - r), m)
    dd = ImageDraw.Draw(img)
    dd.ellipse((cx - r, cy - r, cx + r, cy + r), outline=WHITE, width=9)
    if p > 0.95:
        a = math.radians(getattr(C, 'EANG', -145 if TP.REEL_SIDE == 'R' else -35)); es = 84
        ex_, ey_ = int(cx + math.cos(a) * R - es / 2), int(cy + math.sin(a) * R - es / 2)
        dd.ellipse((ex_ - 4, ey_ - 4, ex_ + es + 4, ey_ + es + 4), fill=DARK)
        img.paste(EM_CIRCLE, (ex_, ey_), EM_CIRCLE)
    # arrow draws in
    ap = 1.0 if static else ease_out((tsec - 1.05) / 0.35)
    if not static and tsec > C.CIRC_END: ap = 0
    if ap > 0:
        pts, (qx, qy) = ARROW
        n = max(2, int(len(pts) * ap)); seg = pts[:n]
        ex, ey = seg[-1]; px, py = seg[-2]
        ux, uy = ex - px, ey - py; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L
        head = 38; bx, by = ex - ux * head, ey - uy * head
        shaft = [q for q in seg if (q[0] - ex) * ux + (q[1] - ey) * uy < -head * 0.6] or seg[:2]
        tri = [(ex, ey), (bx - uy * head * .62, by + ux * head * .62), (bx + uy * head * .62, by - ux * head * .62)]
        tri_o = [(ex + ux * 4, ey + uy * 4), (bx - uy * head * .74 - ux * 3, by + ux * head * .74 - uy * 3), (bx + uy * head * .74 - ux * 3, by - ux * head * .74 - uy * 3)]
        dd.line(shaft, fill=DARK, width=26, joint="curve"); dd.polygon(tri_o, fill=DARK)
        dd.line(shaft, fill=TP.ARROW, width=14, joint="curve")
        dd.ellipse((shaft[0][0] - 7, shaft[0][1] - 7, shaft[0][0] + 7, shaft[0][1] + 7), fill=TP.ARROW)
        dd.polygon(tri, fill=TP.ARROW)
    return img


CF = ImageFont.truetype(HB, 46)


def draw_caption(img, tsec):
    for cap in CAPS:
        s, e, txt = cap[0], cap[1], cap[2]
        if not (s <= tsec < e): continue
        p = back_out((tsec - s) / 0.22)
        dd = ImageDraw.Draw(img)
        tw = dd.textlength(txt, font=CF)
        ew = 62 if (len(cap) > 3 and cap[3]) else 0
        bw, bh = tw + 56 + ew, 84
        x1_, y1 = 930, 1474                     # bottom of caption above Reels UI zone
        sc = 0.85 + 0.15 * p
        box = Image.new("RGBA", (int(bw), bh), (0, 0, 0, 0))
        bd = ImageDraw.Draw(box)
        bd.rounded_rectangle((0, 0, bw - 1, bh - 1), 20, fill=TP.BG + (235,), outline=Y, width=4)
        bd.text((28, 14), txt, font=CF, fill=WHITE)
        if ew:
            em = emoji(cap[3], 52); box.paste(em, (int(28 + tw + 12), 16), em)
        box = box.resize((max(1, int(bw * sc)), max(1, int(bh * sc))), Image.LANCZOS)
        xx = 92 if (len(cap) > 4 and cap[4] == 'L') else x1_ - box.width
        img.paste(box, (xx, y1 - box.height), box)
    return img


def fitcard(im):
    sc = CW / im.width; im = im.resize((CW, round(im.height * sc)), Image.LANCZOS)
    y = int((im.height - CH) * CROPY); return im.crop((0, y, CW, y + CH))


def frame(vid, tsec, static=False, caption=True):
    img = bg.copy()
    img.paste(vid, (CX0, CY0), CARD_MASK)
    dd = ImageDraw.Draw(img)
    dd.rounded_rectangle((CX0, CY0, CX0 + CW, CY1), 34, outline=(255, 255, 255), width=2)
    draw_title(img, tsec, static)
    img = draw_circle_arrow(img, tsec, static)
    if caption: img = draw_caption(img, tsec)
    # progress bar under the card
    dd = ImageDraw.Draw(img)
    dd.rounded_rectangle((CX0, CY1 + 22, CX0 + CW, CY1 + 30), 4, fill=TP.DIM)
    pw = 0 if static else CW * min(1, tsec / DUR)
    if pw > 8: dd.rounded_rectangle((CX0, CY1 + 22, CX0 + pw, CY1 + 30), 4, fill=Y)
    return img


if __name__ == "__main__":
    mode = sys.argv[2] if len(sys.argv) > 2 else "video"
    if mode == "cover":
        vid = fitcard(Image.open(C.COVER_IMG).convert("RGB"))
        frame(vid, 99, static=True, caption=False).save(C.COVER_OUT)
    elif mode == "still":
        t = float(sys.argv[3])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", SRC, "-frames:v", "1", "/tmp/st.png"])
        vid = fitcard(Image.open("/tmp/st.png").convert("RGB"))
        frame(vid, t).save(C.OUT.replace(".mp4", f"_still_{t}.png"))
    else:
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", SRC, "-vf", f"scale={CW}:-2:flags=lanczos,crop={CW}:{CH}:0:(ih-{CH})*{CROPY},fps={FPS}",
                                "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                                "-i", "-", "-i", SRC, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
                                "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                                "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
        n = 0; fs = CW * CH * 3
        while True:
            buf = dec.stdout.read(fs)
            if len(buf) < fs: break
            vid = Image.frombytes("RGB", (CW, CH), buf)
            enc.stdin.write(frame(vid, n / FPS).tobytes()); n += 1
        enc.stdin.close(); enc.wait(); print("frames", n)
