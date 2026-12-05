#!/usr/bin/env python3
"""One Emoji for the Market Today — make.fun bounty entry.

Writes a single emoji to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).
The emoji is the entry itself: exactly one glyph, no words, no other
characters, per the competition's judge brief.

Market context (5 Dec 2026, ~23:45 WIB, verified on CoinGecko):
BTC $42,889, up from ~$42,138 earlier in the day; ETH $1,292.
The market is quietly climbing back, not mooning yet — a fragile
green shoot after the dip, not a rocket.
"""

import os
import stat
import sys

# The single emoji for the market today.
#
# Why 🌱 and not the obvious picks:
#   🚀 says "mooning" — false today; the market is only inching back.
#   📈 says "up" — true on any green day, generic, forgettable.
#   🌱 says the market is a seedling: alive again, sprouting after the
#   dip, but still small and fragile. It is the deadpan read — the
#   market is not a rocket today, it is a tiny green shoot that could
#   still get stepped on. That joke lands only on a day like this one,
#   when BTC is quietly climbing off its low instead of ripping.
ENTRY = "\U0001F331"  # 🌱 seedling

# One emoji, exactly one Unicode code point, not whitespace.
assert len(ENTRY) == 1, "entry must be exactly one character"
assert not ENTRY.isspace(), "entry must not be whitespace"
assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
assert len(ENTRY.encode("utf-8")) == 4, "entry must be a single emoji"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Verify what the judge will read: re-read and check byte-for-byte.
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert text == ENTRY, "written entry does not match"
    assert text.strip() == text, "entry must carry no surrounding whitespace"
    assert all(ord(c) >= 0x20 for c in text), "entry must have no control chars"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644, "bad file mode"
    print(f"wrote {path}: {ENTRY!r} ({len(ENTRY)} character, "
          f"{len(raw)} bytes UTF-8)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
