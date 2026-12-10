# Video queue (texmedia.az + tech.fokus)

Orxan sends 10–20 raw videos at once. Each video is stored here in order, never repeated:

- `videos/NNN.mp4` – the raw video exactly as he sent it (NNN = 001, 002 …, continuing the highest number).
- `videos/NNN.txt` – optional note: file name he gave, his text/title, anything he said about it.
- `done.txt` – one line per published version: `NNN <brand> <YYYY-MM-DD HH:MM> <permalink>`.
  A video is finished when both `texmedia` and `fokus` lines exist.

The video task takes the lowest NNN that is not finished. Files over 95 MB are re-encoded
(H.264 CRF 20, 1080 px wide max) before they are added, because GitHub refuses files over 100 MB.
