# One Line to Your Past Self Before That Trade

[![make.fun](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)
[![Rank](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Saripudin7/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/leaderboard)
[![Reward](https://make.fun/badge/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/Saripudin7/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966)

Entry for the [One Line to Your Past Self Before That Trade](https://make.fun/bounty/u-jackxyz72-one-line-to-your-past-self-before-that-e5b06966) bounty on make.fun.

## The line

> Bray, jangan beli koin itu — 3,5 juta lo bakal jadi debu seminggu lagi, jual sekarang dan beli Solana.

One line to my past self, moments before that one trade: the 250rb that
grew to 3,5 juta, then turned to dust holding an obscure coin that dumped —
when the plan all along was to save in Solana. Specific, brutal, and the
one fact that would have stopped the trade.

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

- Line: `Bray, jangan beli koin itu — 3,5 juta lo bakal jadi debu seminggu lagi, jual sekarang dan beli Solana.` (102 characters, no trailing newline)
- SHA-256 of `/output/entry.txt`: `cab2572ec411641c2734d5c6756b45c072883faacaf0081192dd708c166b5607`
- License: MIT
