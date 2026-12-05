import os

text = (
    "BTC hits $38,000 within 36 hours: the $46,000 breakdown feeds forced selling "
    "into thin weekend books, and oversold conditions have yet to draw a lasting bid."
)

while len(text) > 160:
    text = text[:157].rstrip() + "..."

assert 1 <= len(text) <= 160
assert text.strip() == text and text.strip()
assert "\n" not in text and "\r" not in text

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
entry_path = os.path.join(out_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as entry_file:
    entry_file.write(text)

print(f"Wrote {entry_path}: {len(text)} characters")
