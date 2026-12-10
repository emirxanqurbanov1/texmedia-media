"""EXAMPLE Tech Fokus Reels F-R1 config (approved 10 Dec 2026). Same as texmedia R1 but run with TM_BRAND=fokus:
   TM_BRAND=fokus python3 <skill>/scripts/reels_r1.py cfg.py cover|still 3.0|(none)
Circle sits in the card's top-LEFT (TM_BRAND=fokus default), so ARROW comes from the lower right, e.g. (35, 200).
Title words differ from the texmedia version of the same video (same meaning, other words)."""
SRC = 'WORK/clip.mp4'
OUT = "WORK/reel_fokus.mp4"
SW, SH, DUR, CROPY = 816, 804, 12.12, 0.5
TITLE = [('Çinin', 'w'), ('parkinqləri', 'w'), ('sanki', 'w'), ('gələcəkdən gəlib', 'h')]
TITLE_EMOJI = '1f697'
CAPS = [(1.2, 4.5, 'Maşınlar rəflərə düzülür', '1f697'), (5, 8.5, 'İçəridə görünən budur', '1f440'), (8.8, 12.2, 'Bakıda belə olsa?', '1f447')]
CIRC_IMG = "WORK/circ.png"; CIRC_BOX = (200, 340, 440, 580); CIRC_EMOJI = '1f17f-fe0f'; CIRC_END = 99
ARROW = (35, 200)
COVER_IMG = "WORK/cover_frame.png"; COVER_OUT = "WORK/cover_fokus.png"
