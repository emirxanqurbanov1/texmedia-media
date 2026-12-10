# texmedia.az — approved design rules (all formats)

Approved by Orxan in Dec 2026. These are the bible. Never change a rule on your own: propose it in chat, change it only after he approves, then update this file, the plan doc and memory.

Plan doc (bible, Azerbaijani): https://claude.ai/artifact/Y4cuvqz2Q7HToQCL759acQ ("texmedia.az — Yekun səhifə planı").

## Brand basics (all formats)

- Colours:
  - yellow #FFD200 (RGB 255,210,0)
  - dark #0D0F14
  - white
  - grey text #B8BDC8
  - track grey #3A3E48
- Logo: TEX wordmark. The E's middle bar is a detached yellow arrow (`assets/logo/tex_watermark.png`). Top-right on every image and every video. Profile picture: `assets/logo/tex_profile.png`.
- Fonts:
  - Inter Display: Bold for headlines, ExtraBold for numbers, SemiBold for tags, Medium for sublines.
  - Montserrat ExtraBold/Bold for header, footer and chips.
  - All bundled in `assets/fonts`.
- Headline case: normal Azerbaijani capitalisation, never ALL CAPS. Lines left-aligned and filled greedily, so every line starts at the same left edge.
- Every image has a circle with a related object, plus a slightly curved yellow arrow pointing at it:
  - Arrow: 14 px shaft, ~38–40 px head, ends ~26–30 px before the circle.
  - Never curve the arrow strongly, and never draw it ruler-straight.
  - Put the arrow over the darkest or most contrasting area, never over white or yellow parts.
- Each format has its own approved circle placement (see below).
- Never add "AI içeriği" content. Use real photos (Pexels / Pixabay / Wikimedia / browser) or objects made in Google Flow (ask first).
- Language: modern Azerbaijani grammar and punctuation. A quote that ends a sentence takes the closing quote mark first, then the period: …”.
- Facts: verify every claim against a source before delivery, and do not overstate. Examples:
  - Yahoo declined Google's technology, not the company.
  - A Kodak engineer invented the first digital camera.
- QA: before delivery, a separate checking agent reviews spelling, facts, safe zones, the arrow/circle and text overlap. Fix what it finds, then deliver.

## Captions (all post types)

Keep captions short, Tedroid/Trilogy style:

1. An emoji hook line.
2. 2–3 one-sentence emoji fact lines.
3. One question that invites comments.
4. Exactly 5 hashtags. The first is #texmediaaz.

Aim for ~250–400 characters before the hashtags. Long captions only in special cases. He was angry at a long caption once.

## Instagram AI label (all formats, approved 7 Dec 2026)

Since 2 Dec 2026 Meta stops recommending realistic AI content posted without an AI label, and can limit the whole profile if it keeps happening.

1. Real photos (Pexels/Pixabay/Wikimedia) and real videos: keep "AI etiketi ekle" OFF. Our code-drawn graphics (text, circle, arrow, logo) are design, not AI.
2. If a post uses an AI-generated realistic image or video (e.g. Google Flow), or a video he sends looks AI-made, tell him and turn the label ON.
3. If Instagram shows an AI-signal warning while posting, turn the label ON and tell him.

## 1. Single image post — style v4 (`scripts/single_v4.py`, example `examples/single_post_v4.py`)

- Canvas 1080×1350 (4:5). Rendered at 2× = 2160×2700.
- Photo fills the top 860 px. A 2 px white line separates it from the panel below.
- Panel (860→1350) holds only the headline:
  - Its colour comes from the fixed texmedia panel rotation (approved by Orxan 10 Dec 2026, so the page looks colourful and never like Tech Fokus):
    bordo (122,20,38) → zeytun (66,88,20) → moruq (140,22,74) → meşə yaşılı (24,96,40) → kərpic-narıncı (156,58,18) → back to bordo.
    - Pass it as `panel=`. Read the last used colour name from the media repo file `state/texmedia_panel.txt`, take the NEXT one,
      and after publishing write the new name there (commit + push). Singles, hot news and the 100-topic carousel share this one rotation.
    - Never two texmedia posts in a row with the same colour. Never blue, teal or purple panels on texmedia: those belong to Tech Fokus
      (royal blue 18,52,132 / teal 0,96,98 / deep purple 78,24,122).
  - It fades to near-black at the bottom.
- Big "zoom/paparazzi" circle, top-left:
  - 520 px diameter, centre ≈(190, 320). It bleeds off the left edge.
  - 9 px white border and a soft shadow.
  - Shows a zoomed detail or related object. Pick the image yourself: one is big, one goes in the circle.
- Apple emoji sticker (104 px on a dark disc) on the circle edge:
  - Default angle -20°; move it with `eang`.
  - It must never cover a logo or the subject.
- Yellow arrow: auto-placed by luminance score. Override with `arrow=(angle, reach)` if needed. Soft dark shadow.
- TEX logo top-right, 84 px high, with a soft dark halo so it reads on bright photos.
- Yellow teaser tag (pill):
  - Solid #FFD200 box, radius 10, 56 px high, with a ▶ mark.
  - Dark text: Inter Display SemiBold 29.
  - At x=60, sitting ON THE PHOTO, its bottom 22 px above the panel line. Never inside the panel.
- Headline:
  - Inter Display Bold, auto size from 84 down to ~54, max 3 lines, width 975, x=60, white with yellow keyword(s).
  - Length varies: 5–8 words, or 12–13 words filling 3 lines.
- Optional subline: yellow dash + Inter Display Medium 30, only with short headlines.
- Footer:
  - "TEXMEDIA.AZ" bottom-left, with a yellow square, bold white.
  - Niche label in grey caps bottom-right: KİBERTƏHLÜKƏSİZLİK, SMARTFON, SÜNİ İNTELLEKT, TEXNOLOGİYA, BİZNES, OYUN, İNFORMASİYA…
  - 6 px yellow line at y=1300.
- `build()` options:
  - `main`, `focus`, `zoom`, `bright`
  - `patch` (paint out marks), `blur` (ellipses)
  - `circle`, `cbox`, `cd`
  - `emoji`, `eang`, `arrow`
  - `pill`, `head`, `sub`, `dash`, `hsize`
  - `cat`, `nav`, `panel`, `out`

## 2. 100-topic carousel ("100 mövzu karuseli") — v4 per slide (example `examples/carousel100_topic1.py`)

- One carousel per day, in order through his 100 topics. No repeats, never redo a finished one.
- The topic list and done/pending status live in memory: `/areas/texmedia-carousel-topics.md`. Mark a topic ✅ with the date once it is posted.
- Usually 7 slides:
  1. Cover: tag = series/category, e.g. "Texnologiya tarixi". Headline = topic title. One-line subline.
  2. 4–5 item slides: tag = "1-ci səhv", "2-ci səhv"… (the ordinal word fits the topic). Headline = item title. Subline = one full sentence ending with a period, max 2 lines, no dash.
  3. Last slide: tag "Son slayd". A big question. Subline "Postu saxla, dostuna göndər və şərhdə şirkətin adını yaz."
- ONE panel colour for the whole carousel: the next colour of the texmedia panel rotation (section 1). Older carousels (#1 indigo) predate this rule.
- Footer right:
  - Yellow "Sağa sürüşdür  →  n/N" on every slide except the last, which shows "@texmedia.az".
  - Pass it as `nav`. It replaces the niche label.
- Each slide has its own main photo and its own circle object, with no repeats.
- The circle must never hide the subject's key text or logo. If it would, swap main and circle, or re-crop with `cbox`, as with the Blockbuster sign.
- Never leave a single word alone on line 2 of the subline. Shorten the sentence instead.

## 3. "Günün əsas texnoloji yenilikləri karuseli" — daily news digest, 22:00 (`scripts/news_carousel.py`, example `examples/news_carousel_2026-12-06.py`)

- Its own design. Never mix it with the 100-topic carousel.
- 10 slides: cover + 8 news + CTA.
  - Usually 7 international + 1 Azerbaijan news item.
  - Strongest story first.
  - Real news from the last ~24–48 h, verified.
- Canvas 1080×1350 (rendered 2×).
- Background: dark graphite #0D0F14 with a faint dot grid (#181B22 every 36 px). No coloured panel.
- Header (y≈58):
  - Yellow dot + "GÜNÜN XƏBƏRLƏRİ" (Montserrat ExtraBold 23, white) + "·  7 DEKABR" (yellow).
  - TEX logo top-right, 62 px.
- Story progress bar (y 116–122): 8 rounded segments across x 48–1032 with 8 px gaps.
  - Cover: all grey.
  - News slide n: segments 1..n yellow.
  - CTA: all yellow.
- Photo card:
  - x 48–1032, radius 34, thin light outline, soft shadow, bottom 35% darkened.
  - News slides and CTA: y 150–870. Cover: y 150–800.
- Circle: 300 px, 9 px white border, no emoji sticker.
  - CIRCLE RULE, this carousel only: the circle sits fully INSIDE the card, ≥22 px from every card edge, and never crosses the card border. The code enforces this.
  - News slides: top-right of the card (≈858,330).
  - Cover and CTA: bottom-right corner, over the empty 9th grid cell.
- Arrow: yellow 14 px with a dark outline (#0D0F14) + soft shadow, inside the card, over the darkest path.
- Big number:
  - 01–08 on news slides, Inter Display ExtraBold 200, yellow, 7 px dark stroke, at x≈52, straddling the card's bottom edge.
  - CTA shows "?".
  - The COVER HAS NO NUMBER.
- Category chip next to the number:
  - Yellow outline pill, 42 px high, Montserrat ExtraBold 20 caps: KİBERTƏHLÜKƏSİZLİK, KRİPTO, SÜNİ İNTELLEKT, SOSİAL MEDİA, SAĞLAMLIQ, AZƏRBAYCAN…
  - CTA: "SƏNİN FİKRİN".
  - The COVER HAS NO CHIP.
- Headline: Inter Display Bold 70 (auto down to ~46), max 3 lines, x=60, width 960, white + yellow keyword.
- Subline: Inter Display Medium 29, grey, max 2 lines, a full sentence with a period, never a lone word on line 2.
- Cover:
  - Card = 3×3 grid of the 8 news photos (brightness 0.78), each with a yellow badge 01–08 at top-left. Globe or related object in the corner circle.
  - Title "Günün əsas texnoloji yenilikləri" in Inter Display Bold 105 px (1.5× normal, the dominant element), 2 lines, "texnoloji" yellow.
  - Subline "Bu gün texnologiya dünyasında baş verənlər bir postda."
  - Bottom-right, just above the yellow line: PLAIN yellow text (no background box) "Tamamını oxumaq üçün sağa sürüşdür", Montserrat ExtraBold 28, with a drawn yellow arrow →.
- News slides: footer right shows the small yellow "Sağa sürüşdür → n/10" (Montserrat Bold 21).
- CTA:
  - Same 3×3 recap 01–08, phone/comments object in the circle, big "?".
  - Headline "Hansı xəbər səni daha çox təəccübləndirdi?"
  - Subline "Rəqəmini şərhdə yaz, postu saxla. Hər axşam 22:00-da yeni xəbərlər."
  - Footer "@texmedia.az".
- Footer, all slides: yellow square + "TEXMEDIA.AZ" bottom-left (y≈1254); 6 px yellow line at y 1300.
- Caption:
  - Hook: "📰 Bu gün texnologiya dünyasında nələr oldu? 8 xəbər bir postda!"
  - 3 emoji lines with the top stories.
  - Question: "Hansı xəbər səni daha çox təəccübləndirdi? Rəqəmini şərhdə yaz 👇"
  - 5 hashtags.

## 4. Reels — style R1 (`scripts/reels_r1.py`, examples `examples/reel_*.py`)

- Output:
  - 1080×1920 (9:16), 30 fps, H.264 CRF 18 yuv420p, AAC 192k, +faststart. Keep the original audio. 1080p is enough, no 4K.
  - Also deliver a separate 1080×1920 PNG cover and a caption.
- Safe zones are fixed:
  - No text in the top 220 px, the bottom 420 px (y>1500) or the right 140 px (x>940).
  - The profile grid shows the centre 3:4 crop (y 240–1680). Header, title and card are always inside it, so the grid looks the same every time and nothing is cut.
- Background: #0D0F14 with a dot grid. The video sits in a card; it does not fill the screen.
- Header: yellow dot + "TEXMEDIA.AZ" (Montserrat ExtraBold 26, x 90, y≈251). TEX logo 54 px, right edge x=940, top y=238.
- Title (the most-view headline you pick):
  - y=318, x=60, max width 880, Inter Display Bold 70, line height 84, normally 2 lines (max 3), white.
  - Keyword on a solid yellow highlight box (radius 13) with dark text, ~14 px gap before it, then an Apple emoji (~64 px).
  - NO animation (approved 9 Dec 2026): the whole title, yellow highlight and emoji are fully on screen from 0.0 s to the last frame, so viewers scrolling past see it instantly. (Earlier rule "words rise in one by one, highlight wipes" is retired.)
  - Put the highlighted keyword last in `TITLE` so the emoji follows it.
- Video card:
  - x 60–1020 (960 wide), top y=540, radius 34, 2 px white outline, shadow.
  - Height = 960 × source aspect, capped at 1080 (bottom ≤1620).
  - Vertical sources are cropped. `CROPY` (0 = top … 1 = bottom) keeps the action in frame.
- Progress bar 8 px under the card. Yellow fill grows with time; the cover shows only the grey track.
- Circle:
  - 260 px, 9 px white border, fully inside the card.
  - Top-right `CC=(795,718)` by default, or top-left `(245,718)` when the right side would cover the subject.
  - Contents: a close-up of the key object (`CIRC_IMG` + `CIRC_BOX`).
  - Emoji badge (84 px) on the circle's outer top corner (`EANG` -145 for right, -35 for left).
  - Pops in at ~0.7 s. Stays only while that object is on screen (`CIRC_END`), then shrinks away, so it never shows something stale.
- Arrow: draws in at ~1.05–1.4 s from a darker area toward the circle (`ARROW=(angle, reach)`). It has a dark outline and disappears with the circle.
- Captions:
  - Short Azerbaijani punch lines, timed exactly to what happens on screen. Never over the key action or a person.
  - Box: dark ≈92% with a 4 px yellow border, radius 20, 84 px high. Text Inter Display Bold 46 white, optional emoji 52.
  - Right-aligned to x=930 with the bottom at y=1474. Add `"L"` as the 5th tuple item to left-align at x=92 when the right side covers the action.
  - Pop-in animation.
  - The last caption is a comment question.
  - Keep each caption under ~840 px wide (about 32 characters).
- Workflow:
  1. Inspect the clip: ffprobe, contact sheet with timestamps every 0.5–1 s.
  2. Grab key frames for the circle/cover.
  3. Write cfg.py.
  4. Render the `cover` and 2–3 `still` frames and look at them.
  5. Render the video.
  6. Have a QA agent check the frames.
  7. Fix, re-render, deliver.

## Daily plan

- Minimum 7 posts a day: 2 Reels, 3 single images, 2 carousels (100-topic + daily news at 22:00). This is a floor; more is fine on busy news days.
- News mix follows the Tedroid analysis: ~50% viral/curious, 30% tech/gaming, 20% local.

## Tech Fokus

The second brand's full bible is `references/techfokus.md`. Never mix the two brands' designs.
