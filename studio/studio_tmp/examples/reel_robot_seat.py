"""EXAMPLE Reels R1 config (approved 7 Dec 2026). Copy to the work dir, set paths/texts/timings, then:
   python3 <skill>/scripts/reels_r1.py cfg.py cover     -> cover PNG
   python3 <skill>/scripts/reels_r1.py cfg.py still 3.0 -> test frame at 3.0 s
   python3 <skill>/scripts/reels_r1.py cfg.py           -> final 1080x1920 MP4 (original audio kept)
Replace WORK/ with the real work folder; CIRC_IMG/COVER_IMG are frames grabbed with ffmpeg (-ss T -frames:v 1)."""
SRC = "WORK/e2b5c372-EA085493-91C0-43EE-9C44-90340046AEC5.mp4"
OUT = "WORK/reel.mp4"
SW, SH, DUR, CROPY = 576, 1024, 15.44, 0.25
TITLE = [("Maşının", "w"), ("oturacağını", "w"), ("artıq", "w"), ("robot", "w"), ("belə yerləşdirir", "h")]
TITLE_EMOJI = "1f916"
CAPS = [(1.0, 3.0, "Robot oturacağı götürür…"),
        (3.0, 5.5, "…və qapıya aparır", None, "L"),
        (5.5, 9.5, "Qapıdan içəri salır", "1f4ba"),
        (9.8, 12.4, "Bunu robot özü edir", "1f916"),
        (12.6, 15.5, "Robot yaxşıdır, yoxsa usta?", "1f447")]
CIRC_IMG = "WORK/c1.png"; CIRC_BOX = (180, 40, 540, 400); CIRC_EMOJI = "1f4ba"; CIRC_END = 8.6
ARROW = (30, 200)
CC = (245, 718)
EANG = -35
COVER_IMG = "WORK/c1.png"; COVER_OUT = "WORK/cover.png"
