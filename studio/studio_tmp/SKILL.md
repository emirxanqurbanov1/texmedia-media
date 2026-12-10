---
name: texmedia-studio
description: Make texmedia.az Instagram content in its approved styles. Covers the single image post (v4), the 100-topic carousel, the daily "Günün əsas texnoloji yenilikləri" news carousel and Reels (R1), with bundled renderers, fonts and the TEX logo. Use whenever Orxan asks for any texmedia post, carousel, Reels or cover.
---

# texmedia-studio

This skill produces texmedia.az content that is pixel-identical to the styles Orxan approved in Dec 2026. All rules are in `references/rules.md`. Read the section for the format you are making before you start, every time.

The renderers in `scripts/` are the approved code. Do not rewrite them or re-implement the design. Copy an example, change only the content (texts, photos, timings, crops) and run it. Changing a rule or a layout value needs his approval first. After approval, update the renderer, `references/rules.md`, the plan doc and memory.

## Which tool for which request

| He asks for | Renderer | Start from |
|---|---|---|
| "tək şəkil", single post, news image | `scripts/single_v4.py` | `examples/single_post_v4.py` |
| "100 mövzu karuseli", "karusel" (topic series), "digər karusel" | `scripts/single_v4.py` (one panel colour + `nav`) | `examples/carousel100_topic1.py` |
| "Günün əsas texnoloji yenilikləri karuseli", "günün xəbərləri" | `scripts/news_carousel.py` | `examples/news_carousel_2026-12-06.py` |
| "Reels", a video he sends "bizim stildə" | `scripts/reels_r1.py` | `examples/reel_airport_bags.py`, `examples/reel_robot_seat.py`, `examples/reel_laser_scissors.py` |

For the 100-topic series, take the next pending topic in order (one per day, never repeat):
- Read the status from memory `/areas/texmedia-carousel-topics.md` and mark the topic ✅ with the date after it is posted.
- If memory is not available (for example on another account), use `references/topics_100.md` and ask him which number is next.

The page strategy (news mix, daily output, his working rules) is in `references/strategy.md`. The skill is self-contained: it works the same on any account, even without memory or the plan doc.

## Steps (every format)

1. Read `references/rules.md` (the format's section, plus brand basics and captions), `references/workflow.md` and, for planning, `references/strategy.md`.
2. Gather the material:
   - verified facts or news;
   - real photos (Pexels/Pixabay/Wikimedia via the browser, see workflow);
   - or his video, inspected with timestamped contact sheets.
3. Make a work dir with `src/`, copy the example into it, and fill in the content.
4. Render:
   - Images: `python3 <copied example> <work_dir>`.
   - Reels: `python3 scripts/reels_r1.py cfg.py cover`, then `still <sec>` for 2–3 test frames, then the full video with no mode.
5. Look at every output yourself. Check the circle and arrow placement, that no text sits on the subject, and that no lone word sits on a subline's second line.
6. Write a short caption: emoji hook, 2–3 emoji lines, a question, 5 hashtags starting with #texmediaaz.
7. QA with a separate agent (facts, Azerbaijani spelling, safe zones, overlap). Fix what it finds, re-render, then deliver with SendUserFile.
8. Post only after he says "paylaş".

## Assets

- `assets/fonts`: Inter Display (Bold, ExtraBold, SemiBold, Medium) and Montserrat variable, both OFL.
- `assets/logo`: the TEX logo. `tex_watermark` is used on every image, `tex_profile` is the profile picture. `scripts/make_logo.py` regenerates both.
- `assets/emoji`: common Apple emoji. Others are fetched automatically by `scripts/tm_paths.py`.

## Verified

The examples reproduce the approved deliveries exactly:
- carousel #1 (7 slides): pixel-identical;
- news carousel of 6 Dec (10 slides): pixel-identical;
- 3 Reels covers: pixel-identical;
- laser-scissors Reel: identical video stream MD5.

## Second brand: Tech Fokus (@tech.fokus)

Orxan also runs Tech Fokus, a separate brand that posts the same stories in its own design. Everything about it is
in `references/techfokus.md` (read it fully before any Tech Fokus work). Render Tech Fokus with the brand switch
`TM_BRAND=fokus` (same renderers; `scripts/news_fokus.py` is its own digest design). Examples: `examples/fokus_*.py`.
Without `TM_BRAND` every renderer makes texmedia exactly as before.
