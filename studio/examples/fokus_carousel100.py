"""EXAMPLE — Tech Fokus 100-topic carousel (F-C1), approved 10 Dec 2026 (slides 1, 2 and last of topic #1).
TM_BRAND=fokus python3 fokus_carousel100.py <work_dir>   (photos in <work_dir>/src)
One fixed deep-purple panel for every slide; cover gets navbig=True (swipe text twice as big on the line)."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import single_v4 as v4, tm_paths as TP
assert TP.BRAND == "fokus", "run with TM_BRAND=fokus"
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
N = 7
slides = {
 1: dict(main=P+"16104735.jpg", circle=P+"8164856.jpg", emoji="1f4b8", pill="Texnologiya tarixi", navbig=True,
      head=[("Texnologiya tarixinin","w"),("ən baha başa gələn","y"),("səhvləri","w")], sub="Bu qərarlar şirkətlərin milyardlarla dollarına mal oldu.", dash=False),
 2: dict(main=P+"5741605.jpg", circle=P+"6901037.jpg", emoji="1f4f1", pill="1-ci səhv",
      head=[("Nokia","w"),("Android-dən","y"),("imtina etdi","w")], sub="Smartfonlara keçidi gec gördü və bazardakı liderliyini itirdi.", dash=False),
 7: dict(main=P+"24181865.jpg", circle=P+"11989314.jpg", emoji="1f914", pill="Son slayd",
      head=[("Sizcə,","w"),("ən baha səhv","y"),("hansıdır?","w")], sub="Postu yadda saxla, dostuna göndər, şirkətin adını şərhə yaz.", dash=False),
}
for i, c in slides.items():
    c.update(panel=TP.PANELS["car100"], cat="TEXNOLOGİYA", out=os.path.join(WORK, f"fokus_slayd_{i}.png"),
             nav=(TP.HANDLE if i == N else f"Sağa sürüşdür  →  {i}/{N}"))
    v4.build(c)
