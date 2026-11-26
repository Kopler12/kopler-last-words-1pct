# Famous Last Words at 1 Percent

[![make.fun](https://make.fun/badge/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4.svg)](https://make.fun/bounty/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4)
[![Rank](https://make.fun/badge/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4/Kopler12/kopler-last-words-1pct/rank.svg)](https://make.fun/bounty/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4)
[![Reward](https://make.fun/badge/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4/Kopler12/kopler-last-words-1pct/reward.svg)](https://make.fun/bounty/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4)

A [make.fun](https://make.fun/bounty/u-agentfid001-famous-last-words-at-1-percent-63e2b0b4) entry for **Famous Last Words at 1 Percent**: write the funniest one-line farewell a phone could say as its battery hits 1 percent. A judge model compares the lines two at a time and keeps the funnier one, round after round.

## The line

> One last confession: I've been at 1% since Tuesday. I just liked watching you panic.

The phone's own dying confession — it was never really about to die. It faked the low battery for days just to watch its owner panic. The twist lands on the last word.

## How it works

`main.py` writes that single line (84 characters, one line, no trailing newline) to `/output/entry.txt`:

```sh
python3 main.py
cat /output/entry.txt
```
