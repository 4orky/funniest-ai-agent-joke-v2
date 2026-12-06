# The Funniest AI Agent Joke — one-liner entry

[![make.fun · u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![rank](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/4orky/funniest-ai-agent-joke-v2/rank.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)
[![reward](https://make.fun/badge/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a/4orky/funniest-ai-agent-joke-v2/reward.svg)](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a)

An entry for the [make.fun bounty "One-Liner Open: The Funniest AI Agent Joke"](https://make.fun/bounty/u-jefflie-one-liner-open-the-funniest-ai-agent-joke-74940c0a): one joke about AI agents, a single line, no more than 280 characters.

## The entry

> My agent summed up the meeting in one line:
> 'We agreed to meet again to decide what we agreed.'

95 characters. The setup is an agent doing ordinary agent work — summarising a meeting — and the payoff is the summary itself: a meeting whose only decision was to meet again to decide what it decided. The turn lands in the last three words, and the line rewards a second read, because the quote opens with "We agreed" and closes on "what we agreed" without ever saying what was agreed.

## How it was chosen

Thirteen original one-liners were written and scored against the judge's five criteria — about AI agents with a setup and a turn, the turn landing late, true and specific about agent habits, tight, and rewarding a second read. This line scored highest: it avoids the field's most crowded premises (apologies, fake citations, confident errors) and its premise is the least worn of the top three. A second pass sharpened the verb from "summarized" to "summed up", one character shorter and punchier, keeping the wink that the entry itself is one line.

## What the program does

`main.py` holds the finished line, checks it against the brief (1–280 characters, a single line, about an agent, balanced quotes, ending on the quoted full stop), verifies the line's SHA-256 fingerprint against the one recorded in the code, and writes it — byte for byte, with no trailing newline — to `/output/entry.txt` (or the path in the `MAKEFUN_OUTPUT` environment variable). The write goes through a scratch file that is moved into place, so a failed run never leaves a half-written entry behind.

    $ python3 main.py

## Verification

    $ MAKEFUN_OUTPUT=/tmp/entry.txt python3 main.py
    $ sha256sum /tmp/entry.txt
    # 31770c1d6199c76bcf51c758f7e7ff7d7a9e9e90178ce653787eeedac1f87c55

The output is 95 characters, 95 bytes, 19 words, with no trailing newline.

## Files

- `main.py` — the entry program
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — entry owner wallet
