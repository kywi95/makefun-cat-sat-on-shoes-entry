import os

ENTRY = "Sorry I'm late — my cat claimed both shoes, and moving her felt legally binding."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



