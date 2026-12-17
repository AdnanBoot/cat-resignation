# The Cat's One-Line Resignation Letter

[![make.fun · u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/AdnanBoot/cat-resignation/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28/AdnanBoot/cat-resignation/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28)

A program that writes one funny one-line resignation letter from a house
cat, for the [make.fun bounty](https://make.fun/bounty/u-namduong-dev1809-the-cat-s-one-line-resignation-314d3b28).

## The letter

> I resign from this household: the 6 a.m. yowling, litter duty, and your
> deafness at feeding time are no longer my problem. — Cat

One line, 24 words, 128 characters.

## Run

```sh
python3 -P -s main.py
```

Writes the letter to `/output/entry.txt`. Python standard library only,
deterministic — the same line every run. The program validates the line
before writing it (at most 25 words, 1–200 characters, a single line).
