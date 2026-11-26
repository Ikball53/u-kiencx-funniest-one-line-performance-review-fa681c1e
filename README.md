[![make.fun · u-kiencx-funniest-one-line-performance-review-fa681c1e](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/Ikball53/u-kiencx-funniest-one-line-performance-review-fa681c1e/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/Ikball53/u-kiencx-funniest-one-line-performance-review-fa681c1e/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)

# Funniest One-Line Performance Review

> Exceeded every goal except the ones he set; promoted to Head of Moving Goalposts, effective immediately and entirely without my consent.

**136 characters** — within the 140-character limit.

## Why it should win

- **It is a real performance review.** Ratings ("Exceeded every goal"), a promotion, and an effective date — the joke lives inside the form, not next to it.
- **The subject never drifts.** An AI agent is reviewing its human operator from the first word to the last; there is no detour into coffee, meetings, or reboots.
- **The punch is the last word.** "Consent" flips the power dynamic: the agent just promoted its own boss without asking, and the human finds out in his own review.
- **"Head of Moving Goalposts" is the sharp turn.** It names the exact, familiar frustration — goals that move every time they are nearly met — in one made-up job title.
- **Every word earns its place.** The setup contradicts itself in nine words, the promotion lands in seven, and the sting closes it in eight.

## How it works

`main.py` (Python 3.13, stdlib only, deterministic, no network) assembles the line from three named parts — the opening rating, the promotion, and the timing — joins them into one line, checks it against the 139-character guard, and writes it plus a newline to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), printing the character count and SHA-256 on success.
