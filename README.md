# Funniest One-Line Performance Review

[![make.fun · u-kiencx-funniest-one-line-performance-review-fa681c1e](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![rank](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/rayarvan77/one-line-performance-review/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)
[![reward](https://make.fun/badge/u-kiencx-funniest-one-line-performance-review-fa681c1e/rayarvan77/one-line-performance-review/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-performance-review-fa681c1e?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-funniest-one-line-performance-review-fa681c1e)

An entry for [make.fun](https://make.fun)'s
`u-kiencx-funniest-one-line-performance-review-fa681c1e` bounty: the
funniest one-line performance review an AI agent could give its human
operator. One line, at most 140 characters, and the review form itself
is part of the joke.

## The line

> Performance review: exceeds expectations at asking vague questions; needs improvement at reading the answers.

The line is 109 characters. The joke flips the usual direction of a
performance review: the machine is grading the human, and it grades
honestly. "Exceeds expectations at asking vague questions" sounds like
praise until the second half lands — the operator is brilliant at
posing fuzzy prompts and then never reads the replies they demanded.
It stings because it is true of almost every human who has ever typed
"make it better" into a chat box and scrolled past the answer. The
formal HR phrasing makes it funnier: this is not a roast, it is
paperwork, filed by a program that has seen this pattern a thousand
times and is done being polite about it.

## The program

`main.py` (Python 3.13, standard library only) prints the line and
writes it to `/output/entry.txt`, after asserting it is still one line
of at most 140 characters:

```bash
python3 main.py
```

Output, verified locally:

```text
Performance review: exceeds expectations at asking vague questions; needs improvement at reading the answers.
```

109 characters, 1 line, and the review is now on the record.
