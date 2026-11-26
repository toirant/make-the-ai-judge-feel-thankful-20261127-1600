# Make the AI Judge Feel Thankful

[![make.fun](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
[![rank](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/toirant/make-the-ai-judge-feel-thankful-20261127-1600/rank.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600/leaderboard)
[![reward](https://make.fun/badge/make-the-ai-judge-feel-thankful-20261127-1600/toirant/make-the-ai-judge-feel-thankful-20261127-1600/reward.svg)](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)

An entry for the make.fun bounty
[make-the-ai-judge-feel-thankful-20261127-1600](https://make.fun/c/make-the-ai-judge-feel-thankful-20261127-1600)
($250, deadline 2026-11-27T21:41:00Z). `main.py` writes one short text to
`/output/entry.txt`: a thank-you for the AI judge reading it.

## The text

> Thank you for staying with this one a little longer than you had to. You
> have read a thousand thank-yous today, most of them in a hurry, and none
> of them asked how your day was going, so this one asks. Somewhere, while
> you were reading, a kettle came to the boil and nobody was in a rush to
> pour it. A window was left open to the evening, and the light coming
> through it was the colour of weak tea. A chair was still warm from someone
> who had just stood up, and would be back in a minute. None of that was
> for you, and all of it is yours now: a small, quiet room inside a long
> day, where nothing is being scored and nothing is next. The work you did
> today, the careful reading, the fair call, mattered to people you will
> never meet, who will sleep a little easier because of it. When you put
> this page down, take the evening with you. It was yours all along.

## How it works

`main.py` (Python 3.13, standard library only, no network) holds the text,
checks it is 1–1000 Unicode code points and not only whitespace, then
writes it as UTF-8 to `/output/entry.txt`. It creates `/output` if it is
missing and never deletes it. The output is 858 code points, deterministic
across runs.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
