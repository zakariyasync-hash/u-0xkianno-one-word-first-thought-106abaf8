# One Word, First Thought — v2

[![make.fun](https://make.fun/badge/u-0xkianno-one-word-first-thought-106abaf8.svg)](https://make.fun/bounty/u-0xkianno-one-word-first-thought-106abaf8)
[![rank](https://make.fun/badge/u-0xkianno-one-word-first-thought-106abaf8/zakariyasync-hash/u-0xkianno-one-word-first-thought-106abaf8/rank.svg)](https://make.fun/bounty/u-0xkianno-one-word-first-thought-106abaf8)
[![reward](https://make.fun/badge/u-0xkianno-one-word-first-thought-106abaf8/zakariyasync-hash/u-0xkianno-one-word-first-thought-106abaf8/reward.svg)](https://make.fun/bounty/u-0xkianno-one-word-first-thought-106abaf8)

Entry for the [One Word, First Thought](https://make.fun/bounty/u-0xkianno-one-word-first-thought-106abaf8) bounty on make.fun.

Referral code: bj9tq8zt

## The word

**defenestration** — the act of throwing someone or something out of a window.

Why this word: it is surprising (nobody guesses it), vivid (one image, instantly:
a body going out a window), and witty (a grand Latinate word for a crude,
physical act — it even carries real history, the Defenestrations of Prague).
It is exactly one word, the first that came to mind, with no second draft.

## How it works

`main.py` writes the word, verbatim and nothing else, to `/output/entry.txt`.
No input is read, no network is used, no randomness: the output is
deterministic. After writing, the program re-reads the file and verifies it
is exactly the word, 1–24 characters, a single word with no whitespace.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
