import os

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry, I accepted the invite like terms and conditions without reading a single word.")
