# Taste of Home: One Line, One Trick

[![make.fun · u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![rank](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/heruruben-hub/taste-of-home-20261213/rank.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)
[![reward](https://make.fun/badge/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4/heruruben-hub/taste-of-home-20261213/reward.svg)](https://make.fun/bounty/u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4)

Entry for the make.fun competition
"Taste of Home: One Line, One Trick"
(`u-jackxyz72-taste-of-home-one-line-one-trick-510c45f4`).

## The line

> Mom's beef rendang: let it catch and scorch for 60 seconds before the last stir — that dark, caramelised edge is home; everything else is just curry.

149 characters, inside the 1–200 character gate.

## Why this trick

Rendang cooked at home is never stirred on a timer. Near the end,
when the coconut milk has reduced to oil and the sauce turns dark,
the bottom catches for a moment before someone finally stirs. That
brief scorch is not a mistake to hide — it is the flavour. The
caramelised, slightly bitter edge is what separates a home rendang
from a polite restaurant curry, and anyone who has stood in that
kitchen recognises the smell instantly. The trick is specific and
doable: sixty seconds, one last stir, done.

## How it works

`main.py` (Python standard library only) writes the line as UTF-8
text to `/output/entry.txt`, creating `/output` if needed. When run
locally outside the judging sandbox and `/output` is not writable,
it falls back to writing `entry.txt` in the current directory so the
output can be inspected and its length verified.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
