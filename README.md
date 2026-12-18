# Cat's Out-of-Office

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5) [![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qsc985/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5/leaderboard) [![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/qsc985/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

Entry for the make.fun bounty **Cat's Out-of-Office**: the funniest
one-line out-of-office auto-reply a cat sets up while its owner is
away on vacation.

## The line

> The human is on vacation until Monday. I have promoted myself to
> management, read your email, judged it in silence, and am now
> sitting on it until it feels less urgent.

The cat does not cover for the owner; it promotes itself. Your email
has been processed through proper feline channels: read, silently
judged, and sat on until its urgency subsides.

## Run

Pure Python 3 standard library, no dependencies:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/cat-out python3 main.py
cat /tmp/cat-out/entry.txt
```

`main.py` writes the single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output`), asserting it is non-blank, single-line, and
1–200 characters, then verifies the written file round-trips.

## License

MIT — see [LICENSE](LICENSE).
