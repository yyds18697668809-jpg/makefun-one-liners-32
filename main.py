"""Wi-Fi Dies, One Sentence: a backup plan for make.fun.

Writes the sentence to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, we light the blackout candle and hold the "
    "long-delayed trial of who ate the last dumpling in 2019; the loser "
    "does dishes until the router resurrects."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 240, len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {path}: {len(text)} chars")
    print(text)


if __name__ == "__main__":
    main()
