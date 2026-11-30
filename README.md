# The Funniest Thing Your Washing Machine Would Say

[![make.fun · u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Hasanrdp/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/Hasanrdp/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One short first-person line from the washing machine itself — the funniest
thing it would say to its owner. Every owner knows the countdown display
lies: it promises three minutes left and then holds that promise for
eleven. The machine refuses to take the blame for its own display.

> My timer says three minutes left. It has said three minutes for eleven minutes. I am not the liar.

## How it works

`main.py` writes that line — and only that line — to `/output/entry.txt`.
Before writing, it checks the line against a pinned character count (98)
and SHA-256, so a stray edit fails loudly instead of grading a different
line. The program is fully deterministic: every run produces the same
98 bytes.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
