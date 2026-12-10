"""EXAMPLE Reels R1 config (approved 7 Dec 2026). Copy to the work dir, set paths/texts/timings, then:
   python3 <skill>/scripts/reels_r1.py cfg.py cover     -> cover PNG
   python3 <skill>/scripts/reels_r1.py cfg.py still 3.0 -> test frame at 3.0 s
   python3 <skill>/scripts/reels_r1.py cfg.py           -> final 1080x1920 MP4 (original audio kept)
Replace WORK/ with the real work folder; CIRC_IMG/COVER_IMG are frames grabbed with ffmpeg (-ss T -frames:v 1)."""
SRC = "WORK/bfee3df3-10E4DFB2-3A85-4A5B-A343-D2DA71B899EA.mp4"
OUT = "WORK/reel.mp4"
SW, SH, DUR, CROPY = 576, 1024, 10.38, 0.6
TITLE = [("Bu", "w"), ("qayçı", "w"), ("kəsəcəyin", "w"), ("xətti", "w"), ("lazerlə göstərir", "h")]
TITLE_EMOJI = "2702-fe0f"
CAPS = [(1.6, 3.0, "Düyməni basırsan…"),
        (3.0, 5.0, "…və lazer xətti çıxır", "1f534"),
        (5.0, 8.4, "Sonra düz bu xətt üzrə kəsirsən", "2702-fe0f"),
        (8.4, 10.5, "Belə qayçı istərdin?", "1f447")]
CIRC_IMG = "WORK/c6.png"; CIRC_BOX = (310, 500, 576, 766); CIRC_EMOJI = "1f534"; CIRC_END = 99
ARROW = (150, 200)
COVER_IMG = "WORK/c6.png"; COVER_OUT = "WORK/cover.png"
