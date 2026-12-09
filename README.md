# Four Words, One Room: The Line You Said Out Loud

[![make.fun](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/Krwanz/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/Krwanz/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

Entry for the [Four Words, One Room: The Line You Said Out Loud](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50) bounty on [make.fun](https://make.fun).

## The line

> Our new manager walked in mid-rant. "—which is why we should fire half the— oh. Hi. I didn't see you there."

One sentence of context, then the line itself: a sentence said out loud in a room full of colleagues and regretted the instant the new manager walked in.

## How it works

`main.py` (Python 3.13, standard library only, no network, no clock, no randomness) writes that single line to `/output/entry.txt`. It is deterministic: every run writes byte-identical output, and it validates the line against the bounty gate (1–140 characters, not only whitespace, a single line) before writing.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
