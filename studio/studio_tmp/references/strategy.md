# texmedia.az — page strategy (Dec 2026)

This page plan stays with the skill, so it works even if Claude memory or the plan doc is not available on another account.

## The page

- texmedia.az is Orxan's faceless Instagram tech-news page (~246K followers), in Azerbaijani.
- Videos with his face belong to his personal page and are only collabed to texmedia.
- Claude does the work:
  - researches the news;
  - makes the posts, carousels and Reels;
  - finds the images;
  - posts via the built-in browser, but only after his "paylaş".
- Posts must not get Instagram's "AI içeriği" label. Use real photos and video. Google Flow objects only with his OK.

## Model: Tedroid (tedroidcom), but with texmedia's own design

- News mix:
  - ≈50% viral/curious (weird world clips with a tech angle, science "life truths");
  - ≈30% tech/gaming (GTA VI etc.);
  - ≈20% local Azerbaijan, events, big local projects.
- Headline formulas:
  - "X elə …dır ki, …"
  - "Bir adamın … trend oldu"
  - "[Yer]da … [nəticə]"
  - numbers
  - a shock quote
  - "everyone has seen it but nobody knew how it works"
- What works on rival pages:
  - local stories done well;
  - weird or viral clips;
  - GTA/gaming;
  - "how it actually works" videos.
- What is weak on rival pages:
  - dry corporate or official news;
  - digest carousels made of website screenshots (that is why our digest has its own designed slides);
  - poorly packaged local tech.
- Turkish references:
  - webtekno: short caption plus a direct question;
  - shiftdeletenet: thumbnail-style covers, GTA content.

## Daily output (minimum, can be more on busy days)

- 2 Reels (R1 style).
- 3 single image posts (v4).
- 2 carousels:
  - the 100-topic series, one per day in order (`topics_100.md`);
  - the "Günün əsas texnoloji yenilikləri" digest at 22:00, 8 news items (7 international + 1 Azerbaijan).
- Review the formats after 2 weeks of numbers.

## Working rules he set

- Never change an approved style or rule on your own. Propose first, change only after his approval, and update everything (code, rules.md, plan doc, memory).
- Every delivery is checked by a separate QA agent first. He should never be the one who catches a mistake.
- Use modern Azerbaijani grammar and punctuation.
- Keep captions short.
- Do the work yourself without asking for go-aheads. Exceptions:
  - ElevenLabs voices;
  - Google Flow;
  - Higgsfield;
  - posting (needs "paylaş").

## Content rules (approved by Orxan, 7 Dec 2026). They apply to every post, carousel and Reel.

1. **News mix (Tedroid model):**
   - ≈50% viral/curious: weird tech, "bunu bilmirdin" facts, things people share;
   - ≈30% tech and gaming: phones, AI, GTA;
   - ≈20% Azerbaijan.
2. **Shareable over dry.** Pick stories people will share and comment on. Avoid dry corporate or official news unless it is truly big.
3. **No repeats, ever.** The same news story is never posted twice, in any format and on any day.
   - Hot-news posts and scheduled single posts share one log: memory `/areas/texmedia-hotnews-log.md`.
   - Check the log before choosing. Add every sent story to it (date, slot, short title, source URL).
   - A story already used in the daily digest may only come back as a single post if there is genuinely new development.
   - Never reuse the same photo for different posts.
   - If memory is not available, ask Orxan what was posted recently before choosing.
4. **Morning slot (09:30)** = the most important story from overnight.
5. **Verify every fact.**
   - Check each claim against at least one fetched source, ideally two.
   - Do not overstate. Never invent numbers, quotes or dates.
   - Send source links with every delivery.
6. **QA.** A separate checking agent reviews every delivery (facts, Azerbaijani spelling, design rules) before it is sent. He should never be the one who catches a mistake.

## Daily schedule (Baku time; cloud scheduled tasks prepare posts ~7–17 min before the slot and send them with a phone notification)

| Time | Item |
|---|---|
| 09:00–21:00, hourly | Hot-news check: sends a single post only when a story is big, otherwise silent. |
| 09:30 | Single image post (top overnight story) |
| 12:30 | 100-topic carousel, next topic. Prepared topics are marked 📦; he marks ✅ when posted. |
| 13:30 | Reels 1 (from his videos) |
| 15:30 | Single image post |
| 18:30 | Single image post |
| 20:00 | Reels 2 (from his videos) |
| 22:00 | "Günün əsas texnoloji yenilikləri karuseli" |
| 23:30 | Reels 3 (from his videos) |

Posting: until the official Instagram API is set up, Claude posts via the built-in browser when he asks and his computer is on. Otherwise Claude prepares and sends, and he posts.
