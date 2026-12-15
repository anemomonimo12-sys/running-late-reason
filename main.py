"""Running-late entry: validate the one-line excuse and write /output/entry.txt."""
import os

ENTRY = "Sorry I'm late: my cat sat on both my shoes, looked at the door, and silently renewed my lease."
MAX_CHARS = 200

def validate(text):
    assert text and text.strip() == text, "entry must be non-empty, no outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, {len(text) - MAX_CHARS} over the {MAX_CHARS} cap"
    return text

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(validate(ENTRY) + "\n")

if __name__ == "__main__":
    main()
