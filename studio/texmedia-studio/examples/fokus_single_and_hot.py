"""EXAMPLE — Tech Fokus single image (F-S1) and hot news (F-H1), approved 10 Dec 2026.
Run with the brand switch:  TM_BRAND=fokus python3 fokus_single_and_hot.py <work_dir>   (photos in <work_dir>/src)
Same renderer as texmedia v4 (scripts/single_v4.py); TM_BRAND=fokus moves the circle right (347 px), the logo left,
the tag right, makes the arrow red, keywords/tag lime, and uses the fixed Tech Fokus panel colour per format."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import single_v4 as v4, tm_paths as TP
assert TP.BRAND == "fokus", "run with TM_BRAND=fokus"
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
# single image post: royal-blue panel
v4.build(dict(main=P + "1028674.jpg", focus=(0.5, 0.55), circle=P + "39234197.jpg", emoji="1f50b",
              pill="Batareyanı qoruyan funksiya", panel=TP.PANELS["single"],
              head=[("Gecə boyu şarjda qalan telefonun", "w"), ("batareyası xarab olmur,", "y"), ("çünki şarjı özü tənzimləyir", "w")],
              sub=None, cat="SMARTFON", out=os.path.join(WORK, "fokus_single.png")))
# hot news post: deep-teal panel, tag "İsti xəbər"
v4.build(dict(main=P + "16841808.jpg", circle=P + "18571815.jpg", emoji="2708-fe0f", pill="İsti xəbər", panel=TP.PANELS["hot"],
              head=[("Telegram-da artıq", "w"), ("xəbər lenti", "y"), ("var", "w")],
              sub=None, cat="SOSİAL MEDİA", out=os.path.join(WORK, "fokus_hot.png")))
