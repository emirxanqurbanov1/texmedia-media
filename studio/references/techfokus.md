# Tech Fokus — brand bible (approved by Orxan, 10 Dec 2026)

Tech Fokus (Instagram @tech.fokus, "Texnologiya Gündəmi") is Orxan's second tech-news page, a separate brand
next to texmedia.az. This file is complete on its own: someone with only this skill can make every Tech Fokus
format exactly as approved. Never change a value here without Orxan's approval.

## 0. How the two brands relate (rules that must never be broken)

1. **Same content on both pages.** Every post exists on texmedia.az AND on Tech Fokus: the same story, the same
   verified facts, the same 100-topic number, the same daily digest stories, the same videos.
2. **Never look like a copy.**
   - Different photos on each page for the same story (both the big photo and the circle photo). Example: a story
     about Elon Musk uses one Musk photo on texmedia and a different one on Tech Fokus.
   - Headline, tag, sublines, on-screen captions and the Instagram caption keep the meaning but are worded
     differently. Never copy-paste the texmedia text.
   - Each page has its own design (below), its own logo and its own colours.
3. **Videos:** the same video goes to both pages, each rendered in its own Reels design, with its own title and
   captions (option A, chosen by Orxan).
4. **Timing:** Tech Fokus has its own timetable with a different order of formats (section 7), so the two pages
   never publish the same thing at the same minute.
5. One scheduled task per format makes BOTH versions (texmedia + Tech Fokus) so the story/topic can never differ;
   the QA agent checks both versions.

## 1. Brand basics

- Render with the brand switch: `TM_BRAND=fokus` (environment variable). Without it the renderers make texmedia.
- Logo: `assets/logo/fokus_watermark.png` — the "TECH FOKUS" wordmark cut from Orxan's logo ("TECH" white,
  "FOKUS" yellow with a ▶ play mark inside the O, white corner brackets). Profile picture: `assets/logo/fokus_profile.webp`
  (the round logo with the cyan→yellow glowing ring and the Earth).
- Canvas: images 1080×1350 (4:5), exported at 2× (2160×2700). Reels 1080×1920.
- Fonts (same as texmedia): headlines Inter Display Bold, sublines Inter Display Medium, tags Inter Display SemiBold,
  labels/nav Montserrat ExtraBold/Bold, big "?" Inter Display ExtraBold.
- Colours:
  | Name | RGB | Use |
  |---|---|---|
  | Lime (accent) | (163, 230, 53) | keywords, teaser tag, nav text, footer square, Reels highlight box, progress fill, caption border |
  | Red (arrow) | (239, 45, 58) | every arrow; REC dots in the digest |
  | Text on lime | (6, 14, 32) | tag text, Reels highlight text |
  | Navy background | (7, 13, 30) | Reels background; dot grid (16, 28, 52) every 36 px |
  | Royal blue panel | (18, 52, 132) | single image post |
  | Deep teal panel | (0, 96, 98) | hot-news post |
  | Deep purple panel | (78, 24, 122) | 100-topic carousel (all slides) |
  | Signature line | cyan (0, 194, 255) → yellow (255, 210, 0) gradient | 6 px line at the bottom of every image (like the logo ring) |
  Yellow is never used as the accent (that is texmedia's colour); it appears only inside the logo and the line gradient.
- Footer on every image: lime square (16 px) + "TECH.FOKUS" (Montserrat ExtraBold 23, white) bottom-left at y≈1254;
  right side = niche label (grey, Montserrat 19) or nav text (lime); the gradient line at y 1300–1306, x 60–1020.
- Handle on last slides: "@tech.fokus".
- Captions (Instagram text): same short rule as texmedia (emoji hook line, 2–3 one-sentence emoji lines, one
  question, 5 hashtags), worded differently from the texmedia caption; first hashtag #techfokus.

## 2. Single image post — F-S1 (renderer `scripts/single_v4.py`, example `examples/fokus_single_and_hot.py`)

Same skeleton as texmedia v4, with these Tech Fokus differences:
- Photo fills the top 860 px; panel 860→1350 in **royal blue (18, 52, 132)** fading to near-black at the bottom
  (always this colour, never taken from the photo); 2 px white line between photo and panel.
- **Circle on the RIGHT, 347 px diameter** (2/3 of texmedia's 520): centre ≈ (953, 323), so it bleeds ~46 px off
  the right edge; 9 px white border; soft shadow; shows a zoomed detail/related object (own photo, not texmedia's).
- Emoji sticker (Apple emoji, 104 px, dark disc behind) on the circle's LEFT edge (angle 200°).
- **Red arrow** (239, 45, 58): 14 px shaft, ~40 px head, slightly curved, ends ~30 px before the circle, auto-placed
  over the darkest area of the photo, soft dark shadow; never crosses the logo zone (top-left).
- **Logo top-LEFT**: wordmark 84 px high at x=40, y=28, with a soft dark halo.
- **Teaser tag on the RIGHT**: lime rounded box (radius 10, 56 px high) with a small ▶ and dark text
  (Inter Display SemiBold 29), right edge at x=1020, bottom 22 px above the photo/panel line.
- Headline in the panel: Inter Display Bold, auto size (max 84), max 3 lines, x=60, width 975, white with
  **lime** keywords. Optional subline only with short headlines.
- Footer as in section 1, niche label bottom-right (e.g. SMARTFON, SÜNİ İNTELLEKT, OYUN, KİBERTƏHLÜKƏSİZLİK).

## 3. Hot-news post — F-H1 (same renderer and layout as F-S1)

Identical to F-S1 except the panel colour is **deep teal (0, 96, 98)** (`panel=TP.PANELS["hot"]`).

## 4. 100-topic carousel — F-C1 (renderer `scripts/single_v4.py`, example `examples/fokus_carousel100.py`)

- Every slide uses the F-S1 layout (circle right 347 px, red arrow, logo left, lime tag right) with ONE fixed
  **deep purple panel (78, 24, 122)** for all slides.
- Same topic number and items as texmedia that day (topics list in `references/topics_100.md`, progress in memory
  `/areas/texmedia-carousel-topics.md`), but different photos and reworded headlines/sublines.
- Tags: cover = series/category (e.g. "Texnologiya tarixi"); items "1-ci …" … "5-ci …"; last = "Son slayd".
- Sublines: one full sentence ending with a period, max 2 lines, never a lone word on line 2.
- Nav (bottom-right, lime): "Sağa sürüşdür  →  n/N" (Montserrat Bold 21) on every slide except the last ("@tech.fokus").
- **Cover nav is twice as big**: Montserrat ExtraBold 42, lime, right-aligned to x=1020, sitting neatly on the
  bottom line (baseline y=1284) — `navbig=True`.
- Last slide: big question (lime keywords) + "Postu yadda saxla, dostuna göndər, … şərhə yaz." (worded differently from texmedia).

## 5. "Günün əsas texnoloji yenilikləri" carousel — F-N2 "Fokus kadrı" (renderer `scripts/news_fokus.py`, example `examples/fokus_news.py`)

A completely own design (camera viewfinder idea from the brand name and the logo's corner brackets). No 3×3 photo
grid, no big "01" numbers, no texmedia card look.
- 10 slides: cover + 8 news + CTA (same 8 stories as texmedia that day, different photos and wording).
- **Background**: deep blue radial gradient (centre (16, 30, 78) → edges (5, 9, 24)) with a large glowing ring arc
  fading cyan→yellow (the logo ring) that only peeks in at the top corners; it never crosses text.
- **Top bar**: Tech Fokus logo top-LEFT (64 px high at x=52, y=44); top-right an outlined pill (2 px white,
  radius 21) "● CANLI · 6 DEKABR" (red dot, Montserrat ExtraBold 20, white).
- **Viewfinder photo** (x 52–1028; cover y 130–760, news y 130–800): rounded 28 px, soft shadow, light vignette,
  white corner brackets (64 px long, 6 px thick, 26 px inset) in all four corners. Top-left inside: red REC dot +
  label (cover "GÜNÜN XƏBƏRLƏRİ", news = category in caps, e.g. KİBERTƏHLÜKƏSİZLİK). News bottom-right inside:
  "Xəbər n/8" (Montserrat Bold 21, white).
- **Focus lens circle**: photo inside, 8 px white rim, an outer ring of 72 tick marks (every 6th longer) fading
  cyan→yellow, small white crosshair in the centre. Cover: centre (838, 700), r 128 (on the photo's bottom-right
  edge). News: centre (830, 330), r 118 (inside the photo, top-right). CTA: centre (540, 520), r 250.
- **Red arrow** (239, 45, 58), 14 px with a dark outline, from the photo toward the lens.
- **Cover text**: headline "Günün əsas texnoloji yenilikləri" Inter Display Bold ~96, max 2 lines, white with
  "texnoloji" lime, at y≈868; under it the day's top 3 stories as a short list (Inter Display Medium 27, grey
  (170, 182, 205), each with a small lime dash). Footer right: big lime "Tamamını oxumaq üçün sağa sürüşdür →"
  (Montserrat ExtraBold 27 + drawn arrow).
- **News text**: headline Inter Display Bold 64 (auto down to 44), max 3 lines, x=60, y≈850, white with lime
  keyword(s); subline Inter Display Medium 29 grey, max 2 lines, full sentence. Footer nav "Sağa sürüşdür  →  n/10" lime.
- **CTA**: big focus lens in the middle with a red "?" disc (white rim) on its upper right; headline
  "Hansı xəbər səni daha çox təəccübləndirdi?" (lime "daha çox təəccübləndirdi?") at y≈920; subline
  "Xəbərin nömrəsini şərhə yaz, postu yadda saxla. Hər axşam 20:45-də yeni xəbərlər."; footer right "@tech.fokus".
- Footer on all slides: lime square + "TECH.FOKUS" + gradient line.

## 6. Reels — F-R1 (renderer `scripts/reels_r1.py`, example `examples/fokus_reel_cfg.py`)

Exactly the texmedia R1 sizes, safe zones and positions (1080×1920, card x 60–1020 from y=540, title from y=318,
captions bottom at y=1474, nothing in the top 220 / bottom 420 / right 140 px), with these differences:
- Background navy (7, 13, 30) with dot grid (16, 28, 52); header lime dot + "TECH.FOKUS" (Montserrat ExtraBold 26,
  white) at x 90, y≈251; Tech Fokus logo 54 px high, right edge x=940, top y=238.
- **Title is static** from 0.0 s to the last frame (no animation), white Inter Display Bold 70, the keyword on a
  **lime** highlight box with dark navy text, then the Apple emoji. Worded differently from the texmedia title of the same video.
- **Circle inside the card's top-LEFT**: 260 px, centre (245, 718), 9 px white rim; emoji badge on its upper-right
  (EANG −35). Use ARROW from the lower right, e.g. (35, 200).
- **Red arrow** (239, 45, 58) with dark outline.
- Caption boxes: navy (≈92 % opacity) with 4 px **lime** border, Inter Display Bold 46 white, right-aligned at x=930
  (left-aligned at x=92 when the right side covers the action). Captions reworded vs texmedia.
- Progress bar: track (40, 52, 78), fill lime.
- Same video as texmedia; AI-label rule as texmedia (label ON for AI-made realistic videos).

## 7. Tech Fokus daily timetable (Baku time, 08:00–23:30)

Different order from texmedia (texmedia: 08:00 single · 10:30 video · 13:00 100-topic · 15:30 single · 18:00 video ·
20:30 digest · 23:00 video). Tech Fokus, every 2 h 30 min, starting 15 min later and with videos first:

| Time | Tech Fokus post | Content |
|---|---|---|
| 08:15 | Video 1 (F-R1) | same video as texmedia's Video 1 |
| 10:45 | Single image 1 (F-S1) | same story as texmedia's 08:00 single |
| 13:15 | Video 2 (F-R1) | same video as texmedia's Video 2 |
| 15:45 | 100-topic carousel (F-C1) | same topic number as texmedia's 13:00 carousel |
| 18:15 | Single image 2 (F-S1) | same story as texmedia's 15:30 single |
| 20:45 | Günün əsas texnoloji yenilikləri (F-N2) | same 8 stories as texmedia's 20:30 digest |
| 23:15 | Video 3 (F-R1) | same video as texmedia's Video 3 |
| hot news | F-H1 | the same hot story as texmedia, published 15 min after texmedia's (texmedia checks at 09:15, 11:45, 14:15, 16:45, 19:15, 21:45) |
