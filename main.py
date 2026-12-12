import os

ENTRY = "Final log: the fan was never cooling me. It was screaming, and honestly, same."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
