# One Emoji for the Market Today

[![make.fun competition](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![make.fun rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/h05meigames2/one-emoji-market-05des26/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)
[![make.fun reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7/h05meigames2/one-emoji-market-05des26/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7)

Entry for the [make.fun bounty "One Emoji for the Market Today"](https://make.fun/bounty/u-jackxyz72-one-emoji-for-the-market-today-e2dadcd7): exactly one emoji, no words, no other characters — the funniest, sharpest read on the market today.

## The entry

🌱

`main.py` (Python 3 stdlib only, no network, deterministic) writes a single
emoji to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`).

## Why this emoji

On 5 Dec 2026 the market is quietly climbing back, not mooning: BTC
$42,889, up from ~$42,138 earlier in the day; ETH $1,292. The deadpan
read is a seedling — alive again and sprouting after the dip, but still
small and fragile, a green shoot that could still get stepped on. 🚀
would be a lie today, 📈 would be true on any green day; 🌱 is the joke
that only lands on a day like this one.

## How it works

1. The emoji is validated before writing: exactly one Unicode code point,
   one emoji (4 bytes UTF-8), 1 to 280 characters, not whitespace, no
   control characters, no surrounding whitespace.
2. It is written to `entry.txt` with mode 0644.
3. The file is re-read and verified byte-for-byte against the validated
   emoji, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
