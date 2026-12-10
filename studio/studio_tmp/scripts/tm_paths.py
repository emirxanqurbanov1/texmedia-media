"""Shared paths for the texmedia-studio renderers (fonts, logo, emoji) — all bundled in the skill."""
import os, subprocess, glob, tarfile, shutil

SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = os.path.join(SKILL, "assets", "fonts")
HB = os.path.join(FONTS, "InterDisplay-Bold.otf")
HX = os.path.join(FONTS, "InterDisplay-ExtraBold.otf")
HS = os.path.join(FONTS, "InterDisplay-SemiBold.otf")
HM = os.path.join(FONTS, "InterDisplay-Medium.otf")
MONT = os.path.join(FONTS, "Montserrat-wght.ttf")
LOGO = os.path.join(SKILL, "assets", "logo", "tex_watermark.png")
EMOJI_DIR = os.path.join(SKILL, "assets", "emoji")
CACHE = os.path.expanduser("~/.cache/texmedia_emoji")


def emoji(code):
    """Path to an Apple emoji PNG (64 px) by unicode code, e.g. '1f633' or '2702-fe0f'.
    Bundled ones are used first; others are fetched once from npm (emoji-datasource-apple@15.1.2)."""
    for d in (EMOJI_DIR, CACHE):
        p = os.path.join(d, code + ".png")
        if os.path.exists(p):
            return p
    os.makedirs(CACHE, exist_ok=True)
    tgz = glob.glob(os.path.join(CACHE, "emoji-datasource-apple-*.tgz"))
    if not tgz:
        subprocess.run(["npm", "pack", "emoji-datasource-apple@15.1.2"], cwd=CACHE, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        tgz = glob.glob(os.path.join(CACHE, "emoji-datasource-apple-*.tgz"))
    with tarfile.open(tgz[0]) as t:
        m = t.getmember(f"package/img/apple/64/{code}.png")
        with t.extractfile(m) as src, open(os.path.join(CACHE, code + ".png"), "wb") as dst:
            shutil.copyfileobj(src, dst)
    return os.path.join(CACHE, code + ".png")


# ---- brand theme (TM_BRAND=texmedia | fokus) ----
BRAND = os.environ.get("TM_BRAND", "texmedia")
if BRAND == "fokus":
    ACCENT = (163, 230, 53)       # lime keyword / tag colour (not used by texmedia, reads well on navy)
    ARROW = (239, 45, 58)         # red arrow
    BG = (7, 13, 30)              # deep navy
    DOT = (16, 28, 52)
    DIM = (40, 52, 78)
    DARKTXT = (6, 14, 32)         # text on the accent colour
    PILLTXT = DARKTXT
    PANELS = dict(single=(18, 52, 132),   # royal blue
                  hot=(0, 96, 98),        # deep teal
                  car100=(78, 24, 122))   # deep purple
    PANEL = PANELS["single"]
    LABEL = "TECH.FOKUS"
    HANDLE = "@tech.fokus"
    LOGO = os.path.join(SKILL, "assets", "logo", "fokus_watermark.png")
    LINE2 = (255, 210, 0)         # signature line fades cyan -> yellow, like the logo ring
    LINE1 = (0, 194, 255)
    CIRCLE_SIDE = "R"; CD = 347   # single + 100-topic: circle on the right, 2/3 of texmedia's 520
    PILL_ALIGN = "R"              # teaser tag right-aligned on the same line
    REEL_SIDE = "L"               # Reels: circle inside the card's top-left
else:
    ACCENT = (255, 210, 0); ARROW = (255, 210, 0); BG = (13, 15, 20); DOT = (24, 27, 34); DIM = (58, 62, 72)
    DARKTXT = (13, 15, 20); PILLTXT = (11, 15, 26); PANELS = {}; PANEL = None; LABEL = "TEXMEDIA.AZ"; HANDLE = "@texmedia.az"
    LINE1 = None; LINE2 = None; CIRCLE_SIDE = "L"; CD = 520; PILL_ALIGN = "L"; REEL_SIDE = "R"


def brand_line(d, box):
    """Bottom signature line: solid accent (texmedia) or cyan->yellow gradient (fokus)."""
    x0, y0, x1, y1 = [int(v) for v in box]
    if not LINE2:
        d.rectangle((x0, y0, x1, y1), fill=ACCENT); return
    for x in range(x0, x1 + 1):
        t = (x - x0) / max(1, x1 - x0)
        c = tuple(int(LINE1[i] * (1 - t) + LINE2[i] * t) for i in range(3))
        d.line((x, y0, x, y1), fill=c)
