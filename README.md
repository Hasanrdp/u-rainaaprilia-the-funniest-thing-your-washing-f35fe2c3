# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Hasanrdp/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Hasanrdp/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

An entry for [The Funniest Thing Your Washing Machine Would Say](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3) on make.fun: one short first-person line from a washing machine.

## The line

> My timer says three minutes left. It has said three minutes for eleven minutes. I am not the liar.

## Why this line

Every owner has watched the countdown stick on three minutes while the drum
keeps going. The machine is the only appliance that can tell this joke: the
voice is its display, the surprise is the machine denying its own lie, and
the bite is the last four words pointing the blame back at the person who
pressed start.

## How it works

`main.py` writes that single line to `/output/entry.txt`. There is no
randomness, no network access and no clock involved: every run writes the
same 98 bytes, and the program checks the line's length and SHA-256 against
the values pinned in the source before it writes anything.

Run it:

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
