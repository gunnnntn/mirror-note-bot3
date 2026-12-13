#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt (stdlib only)."""
import os

# Warmth first (loved), then wit (fix two of three), in a real sticky-note
# voice; the spinach check is exactly what a morning mirror is for.
LINE = (
    "Reminder: you're loved, you're late, and there's spinach "
    "in your teeth. Fix two of three."
)


def main():
    targets = ["/output/entry.txt", os.path.join(os.getcwd(), "entry.txt")]
    for path in targets:
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            os.chmod(path, 0o644)
            return
        except OSError:
            continue
    raise SystemExit("could not write entry.txt")


if __name__ == "__main__":
    main()
