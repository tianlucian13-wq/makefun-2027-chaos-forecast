"""make.fun Growth entry: writes one text to /output/entry.txt."""
import os

ENTRY = 'In 2027, eggs cost $14 a dozen, and the stranger ahead of me sighs, "I remember when a crash meant stocks — now it means groceries."'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
