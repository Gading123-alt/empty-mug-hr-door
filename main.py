"""One 3 PM text from an empty desk mug, written to entry.txt."""

import os

TEXT = (
    "3:00 PM. Empty since 11:12, I propped open HR's door and heard "
    "your name twice—once after 'promotion,' once after 'but.' "
    "Refill me and I'll forget the second."
)


def main():
    assert 1 <= len(TEXT) <= 160
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
