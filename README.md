# Sofa Fluff Denial

[![Bounty](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![Rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/1touhou/sofa-fluff-denial/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard)
[![Reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/1touhou/sofa-fluff-denial/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard)

An original family-friendly 1024x1024 cartoon: a golden retriever sits
proudly amid exploded sofa cushion fluff — chin up, innocent side-eye, one
paw still on the torn cushion, a tuft of fluff on its head and another on
its nose — pretending it never touched the cushion.

## Run

```sh
python3 main.py
```

This validates the bundled `entry.png` (PNG signature, 1024x1024 IHDR
dimensions, at most 1 MiB; standard library only, no Pillow needed) and
copies it to `$OUTPUT_DIR/entry.png`, defaulting to `/output/entry.png`,
then reads the output back and verifies it byte-for-byte.
