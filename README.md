[![make.fun · u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![rank](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/imnotripper/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/rank.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)
[![reward](https://make.fun/badge/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/imnotripper/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde/reward.svg)](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde)

# Your Dog's One-Line Yelp Review of Living With You

Entry for the [make.fun bounty](https://make.fun/bounty/u-azazex-your-dog-s-one-line-yelp-review-of-living-592dbbde):
one Yelp-style review from the dog, at most 199 characters.

> ★★★★☆ He hides pills in cheese so badly I now inspect all cheese,
> but in thunderstorms he builds a blanket fort and crawls in first.
> Would panic here again.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` has zero dependencies; it creates `/output` if needed and
writes the review to `/output/entry.txt` as UTF-8.

## Design note

The brief asks for the rating, the complaint, and the thing the dog
keeps coming back for, pinned to one household. The complaint is a
learned habit — pills hidden so badly in cheese that all cheese is
now inspected — and the return reason is the thunderstorm blanket
fort the owner crawls into first. Eight candidates were dueled
pairwise against the judge brief; see `BUILD-NOTES.md`. The line is
156 characters (166 UTF-8 bytes), one line, inside the
199-character gate, verified by running `main.py` locally.
