"""EXAMPLE — Tech Fokus "Günün əsas texnoloji yenilikləri" carousel, style F-N2 "Fokus kadrı" (approved 10 Dec 2026).
TM_BRAND=fokus python3 fokus_news.py <work_dir>   (photos in <work_dir>/src). Renderer: scripts/news_fokus.py.
Full carousel = 1 cover + 8 news slides (tag "Xəbər n/8", nav "Sağa sürüşdür → n+1/10") + 1 CTA."""
import os, sys
SK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(SK, "scripts"))
import news_fokus as nf, tm_paths as TP
assert TP.BRAND == "fokus", "run with TM_BRAND=fokus"
WORK = sys.argv[1] if len(sys.argv) > 1 else "."
P = os.path.join(WORK, "src") + "/"
DATE = "6 DEKABR"
nf.build(dict(kind="cover", date=DATE, main=P+"18571815.jpg", circle=P+"33384205.jpg",
  head=[("Günün əsas","w"),("texnoloji","y"),("yenilikləri","w")],
  teasers=["Süni intellekt şifrələmədə boşluq tapdı", "Bitkoin 50 min dollardan aşağı düşdü", "Telegram-a xəbər lenti gəldi"],
  out=os.path.join(WORK, "f1.png")))
nf.build(dict(kind="news", date=DATE, tag="Xəbər 1/8", main=P+"36740854.jpg", circle=P+"37730212.jpg", chip="KİBERTƏHLÜKƏSİZLİK",
  head=[("Süni intellekt şifrələmə sistemlərində","w"),("boşluqlar","y"),("aşkarladı","w")],
  sub="OpenAI və Anthropic-ə görə hələ təhlükə yoxdur, amma kvant-sonrası şifrələməyə keçid sürətlənir.",
  nav="Sağa sürüşdür  →  2/10", out=os.path.join(WORK, "f2.png")))
nf.build(dict(kind="cta", date=DATE, circle=P+"3850701.jpg",
  head=[("Hansı xəbər səni","w"),("daha çox təəccübləndirdi?","y")],
  sub="Xəbərin nömrəsini şərhə yaz, postu yadda saxla. Hər axşam 20:45-də yeni xəbərlər.",
  nav=TP.HANDLE, out=os.path.join(WORK, "f10.png")))
