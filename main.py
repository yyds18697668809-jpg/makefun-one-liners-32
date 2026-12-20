"""One Packet, One Genius Upgrade: a single sentence for make.fun.

Writes the sentence to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

SENTENCE = (
    "Fry chopped kimchi in sesame oil until its edges caramelise, toss the "
    "drained noodles through it with half the seasoning and a splash of "
    "brine: tangy, smoky-sweet, slick with heat."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, len(text)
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
