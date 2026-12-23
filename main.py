import os

ENTRY = "Sorry I'm late; my cat sat on both shoes and refused to negotiate."

os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



