import os

LINE = "Sorry I'm late — I read this three times, nodded like we were talking in person, and forgot the typing part."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
