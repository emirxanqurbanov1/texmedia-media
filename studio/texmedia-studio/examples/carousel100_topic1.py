"""EXAMPLE — 100-topic carousel #1 (approved 6 Dec 2026). Copy, change texts/images, run:
   python3 carousel100_topic1.py <work_dir>   (images in <work_dir>/src, output slides in <work_dir>)
Uses single_v4.build() with ONE fixed panel colour for the whole carousel + nav text."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import single_v4 as v4
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
PANEL = (40, 44, 112)          # one panel colour for the whole carousel (deep indigo for #1)
N = 7
slides = [
 dict(main=P+"16388464.jpg", circle=P+"9227579.jpg", emoji="1f4b8", pill="Texnologiya tarixi",
      head=[("Dünyanın","w"),("ən bahalı","y"),("texnologiya səhvləri","w")], sub="Bu qərarlar şirkətlərə milyardlarla dollara başa gəldi.", dash=False),
 dict(main=P+"19335258.jpg", circle=P+"android.png", emoji="1f4f1", pill="1-ci səhv", focus=(0.5,0.45), eang=-55, arrow=(5,230),
      head=[("Nokia","w"),("Android-i","y"),("rədd etdi","w")], sub="Smartfon keçidini gec gördü və bazar liderliyini itirdi.", dash=False),
 dict(main=P+"yahoo.jpg", circle=P+"google.jpg", emoji="1f50d", pill="2-ci səhv", focus=(0.35,0.5),
      head=[("Yahoo","w"),("Google-u","y"),("almadı","w")], sub="1998-ci ildə Google texnologiyasını 1 milyon dollara ala bilərdi.", dash=False),
 dict(main=P+"15662259.jpg", circle=P+"37791460.jpg", emoji="1f4f7", pill="3-cü səhv",
      head=[("Kodak","w"),("rəqəmsal kameranı","y"),("gec qəbul etdi","w")], sub="İlk rəqəmsal kameranı 1975-ci ildə Kodak mühəndisi icad etmişdi.", dash=False),
 dict(main=P+"bb_int.jpg", circle=P+"bb_store.jpg", emoji="1f4fc", pill="4-cü səhv", focus=(0.65,0.5), cbox=(160,0,1005,845), eang=40,
      head=[("Blockbuster","w"),("Netflix-i","y"),("rədd etdi","w")], sub="2000-ci ildə Netflix-i 50 milyon dollara ala bilərdi.", dash=False),
 dict(main=P+"87736.jpg", circle=P+"226474.jpg", emoji="1f4a5", pill="5-ci səhv",
      head=[("BlackBerry","w"),("sensor ekranı","y"),("gec qəbul etdi","w")], sub="Klaviaturadan əl çəkmədi, istifadəçilər iPhone və Android-ə keçdi.", dash=False),
 dict(main=P+"12093423.jpg", circle=P+"34513350.jpg", emoji="1f914", pill="Son slayd",
      head=[("Səncə,","w"),("ən böyük səhv","y"),("hansıdır?","w")], sub="Postu saxla, dostuna göndər və şərhdə şirkətin adını yaz.", dash=False),
]
for i, c in enumerate(slides, 1):
    c.update(panel=PANEL, cat="TEXNOLOGİYA", out=os.path.join(WORK, f"slayd_{i}.png"),
             nav=("@texmedia.az" if i == N else f"Sağa sürüşdür  →  {i}/{N}"))
    v4.build(c)
