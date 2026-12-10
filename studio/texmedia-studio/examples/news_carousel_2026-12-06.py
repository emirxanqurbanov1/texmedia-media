"""EXAMPLE — Günün əsas texnoloji yenilikləri karuseli (approved 7 Dec 2026). Copy, change DATE/items/images, run:
   python3 news_carousel_2026-12-06.py <work_dir>   (photos in <work_dir>/src, slides x1..x10.png in <work_dir>)"""
import sys, os
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import news_carousel as news
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
DATE = "6 DEKABR"
N = 10
items = [
 dict(main=P+"37730212.jpg", circle=P+"36740854.jpg", chip="KİBERTƏHLÜKƏSİZLİK",
      head=[("Süni intellekt internet şifrələməsində","w"),("zəifliklər","y"),("tapdı","w")],
      sub="OpenAI və Anthropic deyir ki, dərhal təhlükə yoxdur, amma kvant-sonrası şifrələməyə keçid sürətlənir."),
 dict(main=P+"39494584.jpg", circle=P+"29822158.jpg", chip="KRİPTO", cfocus=(0.35,0.4),
      head=[("Bitkoin 2024-cü ildən bəri ilk dəfə","w"),("50 min dollardan aşağı","y"),("düşdü","w")],
      sub="Satışlar süni intellektin və kvant kompüterlərinin şifrələməni qıra biləcəyi qorxusu ilə sürətləndi."),
 dict(main=P+"16461434.jpg", circle=P+"6995252.jpg", chip="SÜNİ İNTELLEKT", focus=(0.6,0.35),
      head=[("ChatGPT","w"),("agentləri","y"),("bütün dünyada Plus istifadəçilərinə açılır","w")],
      sub="Saxlanmış girişlərdən istifadə edə, ABŞ-da isə təsdiqdən sonra alış-verişi tamamlaya bilirlər."),
 dict(main=P+"16841808.jpg", circle=P+"29846183.jpg", chip="SOSİAL MEDİA", focus=(0.55,0.3), arrow=(150,200),
      head=[("Telegram-a","w"),("xəbər lenti","y"),("gəldi","w")],
      sub="Pavel Durov yeniliyi Dubayda açıqladı, ilk olaraq Premium istifadəçiləri yararlana bildi."),
 dict(main=P+"29110698.jpg", circle=P+"8851634.jpg", chip="SAĞLAMLIQ",
      head=[("Şirkət rəhbəri yeni ağrıkəsən dərmanı","w"),("ilk özü sınadı","y")],
      sub="Süni intellektlə dərman kəşf edən Insilico-nun yeni dərmanının ilk dozasını könüllü kimi baş direktorun özü qəbul etdi."),
 dict(main=P+"9502199.jpg", circle=P+"5926375.jpg", chip="KİBERTƏHLÜKƏSİZLİK", focus=(0.5,0.6),
      head=[("Hakerlər DoorDash-ı","w"),("süni intellekt alətləri","y"),("ilə sındırdı","w")],
      sub="Əsasən əlaqə məlumatları sızıb, şirkət parol və kart məlumatlarına toxunulmadığını deyir."),
 dict(main=P+"4173228.jpg", circle=P+"33797659.jpg", chip="SÜNİ İNTELLEKT", focus=(0.15,0.25), zoom=1.45,
      head=[("Gemini indi 70-dən çox dildə","w"),("canlı tərcümə","y"),("edir","w")],
      sub="Yeni Gemini 4 Live cavab verməyə 3 dəfədən çox, tərcüməyə isə təxminən 2 dəfə tez başlayır."),
 dict(main=P+"30497698.jpg", circle=P+"6532362.jpg", chip="AZƏRBAYCAN", focus=(0.5,0.5), arrow=(125,230),
      head=[("NETTY 2026-nın","w"),("48 nominantı","y"),("müəyyən edildi","w")],
      sub="Nominantlar 350-dən çox layihə arasından seçilib. Qaliblər isə dekabrın 16-da təntənəli mərasimdə elan olunacaq."),
]
slides = [dict(grid=[it["main"] for it in items], gridcr=(3, 3), cc=(869, 745), card=(48, 150, 1032, 800), hsize=105, circle=P+"7634833.jpg",
               head=[("Günün əsas","w"),("texnoloji","y"),("yenilikləri","w")],
               sub="Bu gün texnologiya dünyasında baş verənlər bir postda.", bignav="Tamamını oxumaq üçün sağa sürüşdür")]
for i, it in enumerate(items, 1):
    it["num"] = f"{i:02d}"; slides.append(it)
slides.append(dict(grid=[it["main"] for it in items], gridcr=(3, 3), cc=(869, 745), circle=P+"15226547.jpg", num="?", chip="SƏNİN FİKRİN",
                   head=[("Hansı xəbər səni","w"),("daha çox təəccübləndirdi?","y")],
                   sub="Rəqəmini şərhdə yaz, postu saxla. Hər axşam 22:00-da yeni xəbərlər."))
ONLY = os.environ.get("ONLY")
for i, s in enumerate(slides):
    if ONLY and str(i + 1) not in ONLY.split(","): continue
    s.update(date=DATE, idx=i, out=os.path.join(WORK, f"x{i+1}.png"),
             nav=("@texmedia.az" if i == N - 1 else f"Sağa sürüşdür  →  {i+1}/{N}"))
    news.build(s)
