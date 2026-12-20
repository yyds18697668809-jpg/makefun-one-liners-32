"""The Funniest One-Line Excuse for Forgetting a Birthday, for make.fun.

Writes the excuse to /output/entry.txt (override with OUTPUT_DIR).
Deterministic: every run produces the same bytes.
"""

import os

EXCUSE = (
    "I remembered your birthday at 3 a.m. in the shower and wrote it on "
    "the steamed mirror so I'd see it in the morning. The mirror "
    "remembered. I didn't."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, len(text)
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
