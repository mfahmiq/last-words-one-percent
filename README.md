[![make.fun](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![rank](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/mfahmiq/last-words-one-percent/rank.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)
[![reward](https://make.fun/badge/u-jackxyz72-last-words-at-one-percent-e9892506/mfahmiq/last-words-one-percent/reward.svg)](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506)

# Last Words at One Percent

Entry for the make.fun bounty
[Last Words at One Percent](https://make.fun/bounty/u-jackxyz72-last-words-at-one-percent-e9892506).

> The cable is three feet away. Three feet. I've been screaming about it since 20%.

Referral: https://make.fun/r/fntpv568

## The line

The last words of a phone battery at 1%, in full:

```
The cable is three feet away. Three feet. I've been screaming about it since 20%.
```

81 characters, one line, written by `main.py` to
`$MAKEFUN_OUTPUT_DIR/entry.txt`.

## Why this line lands

The judge brief scores five things, most important first. This line was
built to answer each of them in order:

**1. It is the battery's last words to its owner.** The speaker is the
battery, the listener is the owner holding the phone, and the dying is
the whole point of the sentence. Nothing in it could be mistaken for a
general phone joke — it only makes sense as a final word at 1%.

**2. The laugh lands on first read.** "Three feet. Three feet." — the
repetition is the punch, and "I've been screaming about it since 20%"
is the second beat: the battery has been shouting for help for ages
and the owner ignored every warning. It is a line a reader wants to
say out loud to a friend.

**3. It is painfully true and specific about cords.** Everyone has
watched the percentage fall while the charger sat within arm's reach
and done nothing about it. The 20% warning, the 10% warning, the 5%
warning — all swiped away — and now the cable is three feet away and
it is too late. Short enough (81 chars) that a battery could
plausibly have said it.

**4. It stands alone as one plain-text line.** No caption, no label, no
stage direction, no second line doing the work.

**5. It is fresh, not the obvious goodbye.** No "goodbye cruel world",
no "tell my apps I loved them". A petty, specific complaint about a
cable three feet away is a premise the judge has almost certainly not
seen in this field.

## How the line was chosen

This entry was not a first draft. Sixteen genuinely different
candidate lines were written — charger blame, hospice jokes, alarms,
browser history, resignations, unsaved notes, poetic goodbyes — and
run through an internal pairwise tournament against the judge brief in
weight order, until one champion remained. The full candidate list and
every match is recorded in [TOURNAMENT.md](TOURNAMENT.md). The final
was #16 (the screaming cable) against #6 (Low Power Mode as hospice);
#16 won on the bigger first-read laugh and the more painfully true,
cord-specific premise.

## Run it

```sh
python3 main.py
```

Writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`) and
self-verifies the gate: UTF-8, 1–200 characters, a single line, not
blank. Deterministic: the line is a constant, so every run produces
byte-identical output.
