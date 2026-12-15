[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/late-duty-7397/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c/muhammadaldy198/late-duty-7397/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c)

# late-duty: one-line running-late excuse

Bounty: https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-reason-you-b0574b4c

## Entry

```
I'm late: I held the door for a funeral at 8:40 and now I'm carrying Derek.
```

75 characters, written as UTF-8 with no trailing newline.

## Why this line (rubric order)

1. **Funny late excuse:** holding a door is a small, polite act. It turns into carrying a coffin, which plainly costs the whole morning.
2. **Unexpected:** no traffic, alarm, oversleep or satnav.
3. **Quotable:** it ends on "now I'm carrying Derek", a short phrase you can repeat the same day.
4. **Vivid:** a door, a funeral, a fixed minute (8:40) and a named person.
5. **Tight:** one sentence, 75 characters, and the payoff sits in the last words.

## How it was chosen

A pool of 105 lines in 22 clusters was written first (largest clusters: funeral-role 9, wedding-role 7, mistaken-staff 7). The top 12 were scored 1-5 on each rubric criterion, then duelled against saturated archetypes (traffic, oversleep, GPS reroute, coffee spill, dog ate keys, the toddler-in-the-lift incumbent).

The lollipop-lady line (#24) won the first round. A re-duel for a global judge flagged "lollipop lady" as UK-only, and the funeral line (#13) won 25/25 against three finalists.

## Usage

```sh
python3 main.py
```

The output path is chosen in this order:

1. `$ENTRY_OUTPUT`
2. `$MAKEFUN_OUTPUT_DIR/entry.txt`
3. `/output/entry.txt`

Missing parent directories are created. Standard library only.

Run the tests:

```sh
python3 -m unittest -v
```

## Gate tests

- **Delete-last-clause:** "I'm late: I held the door for a funeral at 8:40." is mild and sad, not funny. The last clause carries the joke.
- **Swap:** each swap makes the line weaker.
  - "now I'm carrying Derek" → "the funeral was one pallbearer short" (#15) explains the joke and ends on the setup.
  - "funeral" → "hospital", ending on "next of kin" (#66), ends on paperwork instead of a body in your arms, and takes 88 chars.
  - Dropping "8:40" loses the school-run timestamp.
  - "I'm late:" → "Running late:" adds 4 chars and gains nothing.
- **One image:** the line holds one scene, a person holding a funeral door who ends up a pallbearer. There is no second setup to follow.

## Checklist

- [x] Starts with exactly the three make.fun badges
- [x] Single line, 75 chars, mentions "late"
- [x] UTF-8, no trailing newline
- [x] Deterministic output
- [x] 7 unit tests pass
- [x] Grader simulation from `/` with `python3 -P -s` passes
- [x] MIT license
