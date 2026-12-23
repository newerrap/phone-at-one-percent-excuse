"""
make.fun bounty entry: phone's funniest excuse for dying at 1% battery.
"""
import os

# Phone's voice: shifts blame to the last app, then escalates to mock-legal drama for the punchline.
ENTRY_TEXT = "I begged that app for one more notification and it left me on read at 1 percent, so technically this is a homicide."

MAX_LEN = 140

def get_entry_text():
    assert len(ENTRY_TEXT) <= MAX_LEN, f"Entry text exceeds {MAX_LEN} chars: {len(ENTRY_TEXT)}"
    assert "\n" not in ENTRY_TEXT, "Entry text must be a single line"
    assert ENTRY_TEXT.strip() == ENTRY_TEXT, "Entry text has leading/trailing whitespace"
    assert ENTRY_TEXT, "Entry text must not be empty"
    return ENTRY_TEXT

def write_entry(path="/output/entry.txt"):
    text = get_entry_text()
    out_dir = os.path.dirname(path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path

if __name__ == "__main__":
    p = write_entry()
    print(f"Wrote entry to {p}")
