import os

ENTRY = "At 1%, final confession: your screen time got so bad I started rounding it down out of pity."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
