# Production workflow and sourcing

## Setup in a new session

```bash
pip install pillow --break-system-packages   # if missing (needs Pillow ≥10 with variable-font support)
which ffmpeg ffprobe                          # needed for Reels
```

- Fonts, logo and common emoji come with the skill.
- Other emoji are fetched once by `tm_paths.emoji(code)` via `npm pack emoji-datasource-apple@15.1.2` and cached in `~/.cache/texmedia_emoji`.
- Emoji codes are lowercase hex with dashes, e.g. `1f633`, `2702-fe0f`.

## Work folder pattern

- Make a fresh work dir per post, e.g. `/home/claude/tm/2026-12-08-news/` with `src/` for downloaded photos.
- Copy the matching example from `examples/`, edit the texts, images and options, then run it with the work dir as its argument.
- Look at every output (contact sheet with `montage`) before QA.

## Finding images

- **Pexels.** The pexels.com search page is blocked from the shell, but the built-in browser works.
  1. Open https://www.pexels.com in the browser tab.
  2. Run JS there to read search results: `fetch('/search/'+q+'/').then(r=>r.text())`, then regex `/photo/<slug>-<id>/`.
  3. Download with curl: `https://images.pexels.com/photos/<id>/pexels-photo-<id>.jpeg?auto=compress&w=1800`.
- **Wikimedia Commons.** For logos, buildings and historic items, query the Commons API from the browser, then use `curl -A "texmedia/1.0"` on upload.wikimedia.org. It rate-limits (429), so be slow. Note the licence.
- **Pixabay.** Use it for stock video first (his rule for videos), then Pexels/Mixkit.
- **Google Flow.** Use it for object images only after asking him.
- **Photos of real public figures:** never download them into posts.
- **Contact sheets:** make one of candidates with `montage` and pick visually. Avoid photos with visible brand watermarks or other pages' logos.

## News research (daily digest)

- Search the web for the last 24–48 h of tech news. Fetch 2+ sources for each item.
- Get one Azerbaijan item from report.az / apa.az / tech.az / technote.az.
- Write cautious wording, and never invent numbers.
- Re-check every claim against the fetched text.

## QA (mandatory)

Before delivering, spawn a separate checking agent with:
- the previews,
- the caption,
- the list of facts and their sources,
- the relevant section of `references/rules.md`.

Fix everything it finds. He should never be the one who catches a mistake.

## Delivery

- Send the PNG slides / MP4, the cover and caption.txt with SendUserFile, using plain file names (letters, digits, spaces, `.`, `_`, `-`).
- Post only after his "paylaş" approval or from the auto-publish scheduled tasks he approved. Route: his Mac Chrome via Claude in Chrome (logged in as texmedia.az); the built-in browser cannot upload files. Steps: Oluştur (+) → Gönderi → file_upload to the hidden input (≤3.8 MB per call) → crop 4:5 for images, Orijinal for Reels → İleri → İleri → caption → "İçeriği planla" to schedule if needed → Paylaş/Planla.
- AI label on the share screen: follow the "Instagram AI label" rule in rules.md (OFF for real photos/videos, ON for AI-generated realistic media or when Instagram warns).
