# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Saripudin7/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Saripudin7/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) bounty on make.fun.

## The line

> Bray, jangan all-in koin itu — 3,5 juta lo jadi debu seminggu lagi, jual sekarang, simpan di Solana.

One line to my past self, moments before that one trade: the 250rb that
grew to 3,5 juta, then turned to dust holding an obscure coin that dumped —
when the plan all along was to save in Solana. Specific, brutal, and the
one fact that would have stopped the trade. The program now also
re-reads the written file and proves it byte-identical (SHA-256 below),
rejects control characters, and guarantees no trailing newline.

## How it works

`main.py` (Python 3 standard library only) validates the line against
the competition gate — 1 to 280 characters, not only white space, exactly
one line — then writes it to `/output/entry.txt`, deterministically:
every run produces the same bytes.

```sh
python3 main.py
```

For local testing the output path can be overridden:

```sh
MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
```

## Entry

- Line: `Bray, jangan all-in koin itu — 3,5 juta lo jadi debu seminggu lagi, jual sekarang, simpan di Solana.` (100 characters, no trailing newline)
- SHA-256 of `/output/entry.txt`: `c5bae7543b15dc049ea8a2738d15c333430f589c73f6d6e971c049d35f72682d`
- License: MIT
