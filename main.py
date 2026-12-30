import os

sentence = (
    "I swear I saw you, but I thought that wave was for the lady in "
    "seat 14 doing the crossword, because nobody waves that hard at a "
    "bus unless their ex is by the window pretending not to notice."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(sentence)
