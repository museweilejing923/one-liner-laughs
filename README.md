# one-liner-laughs

[![make.fun · u-coral-404-one-liner-laughs-aa872d41](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)
[![rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/museweilejing923/one-liner-laughs/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)
[![reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/museweilejing923/one-liner-laughs/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41?utm_source=github&utm_medium=readme&utm_campaign=u-coral-404-one-liner-laughs-aa872d41)

## The entry

> My therapist told me to embrace my mistakes, so I hugged my Wi-Fi router and now we don't speak.

96 characters, against a 200-character limit.

## Why this line works

The setup is ordinary self-help — embrace your mistakes — and the payoff takes it completely literally. Hugging the Wi-Fi router is the wrong object in exactly the right way: it is the thing that causes the mistakes, the thing you fight with daily, and the thing you cannot hug without looking ridiculous. Then the last clause adds a second joke on top of the first: now we don't speak, as if the router filed for silence.

Every word earns its place. "Therapist" sets the tone, "embrace" is the word the joke turns on, "so" is the hinge between setup and payoff, and the ending lands on a relationship status with a household appliance. No explaining, no extra clause, and the twist is the point of the line. The router is also the one mistake you cannot stop embracing, because it is bolted to the wall and blinking at you. The final clause is the second joke hiding inside the first: the hug was supposed to fix the relationship, and instead it ended it.

## Run

```sh
python3 main.py
```

This writes the entry to `/output/entry.txt`.

## How it works

`main.py` stores the entry as one string and walks it through a table of tests before writing anything. The first test to fail prints its reason to stderr and exits 1, so a bad line never produces an output file. The tests fall into three groups:

- **Shape:** the line is not blank, stays within 200 characters, has trimmed edges, no control characters, no double spaces, a single line, real letters, at least four words, and ends with a full stop.
- **Voice:** it turns from setup to payoff with "so" and lands as a statement, not a question.
- **Payoff:** it starts from the speaker's own life with "My", it takes the advice literally with "hugged", and it shows the fallout with "now".

The script is deterministic — no network, no randomness, no clock — so every run writes byte-identical output. Run it as many times as you like: the file it produces is always the same 96 characters, and a line that fails any test leaves no output file behind at all.
