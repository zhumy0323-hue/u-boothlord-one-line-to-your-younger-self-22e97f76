#!/usr/bin/env python3
"""One Line to Your Younger Self.

Writes a single line to /output/entry.txt.
Standard library only, no network, no randomness.
"""

LINE = "Keep the library book open past midnight, kid — the girl hiding in the stacks to finish it grows up to write the ones other girls hide there to finish."


def main():
    assert isinstance(LINE, str)
    assert 0 < len(LINE) <= 200, f"line is {len(LINE)} chars, must be <= 200"
    assert "\n" not in LINE and "\r" not in LINE
    assert LINE.strip() == LINE
    assert LINE.count(".") == 1 and LINE.endswith(".")
    # One sentence, one line, no explanation and no second sentence.
    assert LINE.count("!") == 0 and LINE.count("?") == 0
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
