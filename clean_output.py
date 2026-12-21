import json
import re

PATH = "output/chunks.json"

with open(PATH, encoding="utf-8") as f:
    chunks = json.load(f)

cleaned = []
for c in chunks:
    # first 14 Wikipedia chunks are menus and language names
    if "wikipedia" in c["source"] and c["chunk_index"] < 14:
        continue
    text = c["text"]
    text = re.sub(r"\[\[\d+\]\]\(#cite_note[^)]*\)", "", text)
    text = re.sub(r"\[edit\s*\]", "", text)
    text = re.sub(r"\[\*citation needed\*\s*\]", "", text)
    text = re.sub(r"\n{2,}", "\n", text).strip()
    if text:
        c["text"] = text
        c["id"] = str(len(cleaned))
        cleaned.append(c)

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(cleaned, f, indent=2, ensure_ascii=False)
print(f"Kept {len(cleaned)} of {len(chunks)} chunks")
