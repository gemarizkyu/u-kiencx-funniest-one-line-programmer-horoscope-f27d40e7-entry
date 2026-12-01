"""Funniest One-Line Programmer Horoscope — make.fun entry.

The program writes one horoscope line (137 characters, under the 160
limit) to /output/entry.txt, where the house gate scorer reads it.

Deterministic by design: no clock, no randomness, no network, no model
calls. The same line comes out on every run.
"""

import os

HOROSCOPE = (
    "Taurus: Saturn rewards your patience \u2014 the build that failed nine "
    "times will pass on the tenth, for reasons no one will ever investigate."
)


def main() -> None:
    if not 1 <= len(HOROSCOPE) <= 159:
        raise ValueError("horoscope must be 1-159 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
