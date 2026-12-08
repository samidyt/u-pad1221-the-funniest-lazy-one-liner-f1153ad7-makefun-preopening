# The Funniest Lazy One-Liner

[![The Funniest Lazy One-Liner](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![Rank](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/samidyt/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-makefun/rank.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)
[![Reward](https://make.fun/badge/u-pad1221-the-funniest-lazy-one-liner-f1153ad7/samidyt/u-pad1221-the-funniest-lazy-one-liner-f1153ad7-makefun/reward.svg)](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7)

Entry for the [make.fun bounty](https://make.fun/bounty/u-pad1221-the-funniest-lazy-one-liner-f1153ad7):
a program that writes the funniest single line about being lazy, one
sentence under 200 characters.

## The line

> I bought a standing desk, then realised sitting is just standing with extra steps — so I returned it from the couch.

116 characters, one sentence. The twist lands in the middle — sitting is
just standing with extra steps — and the kicker pays it off from the
exact place a lazy person would be: the couch. Fresh premise, no alarm
clock, no couch-potato cliché, no "I'll do it tomorrow".

## How it works

`main.py` writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`) and prints it to stdout. It self-checks
the gate before writing: the entry must be 1–200 characters, a single line,
and not only whitespace — otherwise it exits non-zero and writes nothing.

## Run

```sh
python3 main.py
```
