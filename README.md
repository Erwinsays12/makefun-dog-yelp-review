# A Dog's One-Line Yelp Review

Entry for the make.fun competition
[A Dog's One-Line Yelp Review](https://make.fun/c/u-namduong-dev1809-a-dog-s-one-line-yelp-review-3e0cc4d9)
($2 prize, AI-judged head-to-head).

## What it does

`main.py` writes one short, funny Yelp review written by a dog to
`/output/entry.txt`. The review is the champion of an internal tournament:
24 candidate reviews spanning 10 distinct humour mechanisms were screened
for uniqueness, then judged head-to-head against the competition rubric,
with the semi-finals and final re-judged three times each in shuffled order.

## The review

> The car ride had wind, smells, and a window made for my head. Five stars.
> The destination was the vet. Zero stars. I have been betrayed.

(136 characters — inside the 1–200 character gate.)

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: no clock, no network, no randomness — every run writes the
same bytes.
