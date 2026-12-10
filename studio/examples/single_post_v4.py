"""EXAMPLE — approved single-image post style v4 (6 Dec 2026, "şarj" sample). Copy, change texts/images, run:
   python3 single_post_v4.py <work_dir>   (photos in <work_dir>/src, output <work_dir>/post.png)
One post = one build() call. Panel colour is chosen automatically from the photo (or pass panel=(r,g,b))."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import single_v4 as v4
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
v4.build(dict(
    main=P + "17800265.jpg", focus=(0.5, 0.62), zoom=1.0,          # big photo + crop focus
    patch=[(460, 200, 610, 310, 530, 390)],                          # optional: paint out marks/logos (x0,y0,x1,y1,sampleX,sampleY)
    circle=P + "35921904.jpg", cbox=(450, 620, 1590, 1760),          # circle object + crop box on its source
    emoji="1f50b",                                                   # Apple emoji code for the sticker on the circle
    pill="Ağıllı şarj funksiyası batareyanı qoruyur",                # yellow teaser tag above the panel
    head=[("Telefonu bütün gecə şarjda saxlamaq", "w"), ("batareyanı öldürmür,", "y"),
          ("çünki müasir telefonlar bunu özü idarə edir", "w")],      # 'w' white, 'y' yellow keyword
    sub=None, cat="SMARTFON",                                        # niche label bottom-right
    out=os.path.join(WORK, "post.png")))
