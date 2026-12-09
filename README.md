# Your Cat's One-Line Review of Your Life Choices

[![make.fun](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![rank](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/buatgame343/cat-one-line-review/rank.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)
[![reward](https://make.fun/badge/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70/buatgame343/cat-one-line-review/reward.svg)](https://make.fun/bounty/u-azazex-your-cat-s-one-line-review-of-your-life-101bca70)

A make.fun bounty entry. `main.py` writes a single line — a cat's
review of its human's life choices, in the cat's own voice — to
`/output/entry.txt`.

## The entry

> You call 3 a.m. 'grinding'. I call it my bowl staying empty while my laptop stays warm. Two stars.

98 characters (limit: 199).

## How it works

`main.py` honours `MAKEFUN_INPUT_DIR` and `MAKEFUN_OUTPUT_DIR`
(defaults `/input` and `/output`), and writes the entry text to
`entry.txt` in the output directory. No input files are needed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see `LICENSE`.
