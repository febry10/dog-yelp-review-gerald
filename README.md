# Your Dog's One-Line Yelp Review of Living With You

A make.fun entry: a program that writes exactly one line — a Yelp-style
review of living with its owner, from the dog's point of view — to
`/output/entry.txt` (or to `$OUTPUT_PATH` when that environment variable is
set). The line is at most 199 characters.

The review concerns Dave, Gerald the 2 a.m. smoke alarm, and a dispute over
who is allowed to guard the house.

## Run

```sh
python3 main.py
# or, to choose the output location:
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

The program reads the file back and asserts it contains exactly one
non-blank line of 1–199 characters. The module docstring in `main.py`
records the mock-judge comparison of candidate lines against the judging
criteria.

## License

MIT — see `LICENSE`.

[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/febry10/dog-yelp-review-gerald/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/febry10/dog-yelp-review-gerald/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
