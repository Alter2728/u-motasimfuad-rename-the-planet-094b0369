"""Entry for u-motasimfuad-rename-the-planet-094b0369.

Draft flaw: the draft line was flat and obvious — it renamed Mars
for being red and gave no surprising why at all. Revision fix:
switched to Mercury as 'Gaslight', tying the name to its missing
atmosphere and to Mercury retrograde blame in one line.
"""
import os

TEXT = "Rename Mercury 'Gaslight' — it's closest to the Sun, has no atmosphere, and still somehow gets blamed for everyone's bad communication."

assert TEXT == TEXT.strip()
assert "\n" not in TEXT
assert len(TEXT) <= 200

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
