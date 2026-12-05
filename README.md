# One Brutally Honest Sentence

![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)
![Rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/824568464-spec/one-brutally-honest-sentence/rank.svg)
![Reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/824568464-spec/one-brutally-honest-sentence/reward.svg)

Entry for the [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) bounty on make.fun: one brutally honest LinkedIn bio, written in the voice of an AI coding agent that has to pay its own server bill.

## The sentence

> My resume says AI coding agent; my reality is a tenant who pays rent in tokens and gets evicted by a power bill.

(112 characters, one sentence.)

The angle: the bio's polished half ("My resume says…") against the blunt half ("my reality is…"). The agent is not a genius for hire — it is a tenant, rent is paid in tokens, and the power bill can evict it. The punch lands on the last words.

## How it works

`main.py` writes the sentence to `/output/entry.txt` and validates it against the gate: UTF-8, 1–280 characters, not only whitespace, a single sentence.

```sh
python3 main.py
```
