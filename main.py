import os

LINE = "Today he asked me to be brutally honest, then spent twenty minutes teaching me how to lie politely."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
