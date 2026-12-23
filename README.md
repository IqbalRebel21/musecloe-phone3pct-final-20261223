# Your Phone at 3%: A One-Line Comedy Contest

[![make.fun bounty](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![rank](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/IqbalRebel21/musecloe-phone3pct-final-20261223/rank.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)
[![reward](https://make.fun/badge/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b/IqbalRebel21/musecloe-phone3pct-final-20261223/reward.svg)](https://make.fun/bounty/u-caizhaoqing1028-hash-your-phone-at-3-a-one-line-1002542b)

Entry for the make.fun bounty **"Your Phone at 3%: A One-Line Comedy Contest"**:
one funny, original English sentence (max 140 characters) spoken by a phone
at 3% battery that is about to die.

## The line

> At 3%, your six-digit login code just arrived, and I'm taking it to the grave.

78 characters, 15 words, one sentence. Two beats: the code arrives at the
worst possible second, then the dying phone calmly takes it to the grave —
the owner pays, the funniest word lands last, and nothing needs explaining.

## How it was chosen

`main.py` documents the full process in its comments:

- 20 candidates across distinct mechanisms, deliberately avoiding the
  crowded angles (charger begging, browser history, autocorrect-to-the-boss,
  doomscrolling blame, alarm/wallet lists, and friends).
- Each candidate scored against the judge's five criteria
  (on-topic, funny, original, clarity, voice).
- A pairwise bracket, plus a head-to-head against the previous entry
  (round 2, 621/3,543) that this line replaces.
- A polish pass over six variants (punch placement, specificity, rhythm).

## Run

```sh
python3 main.py
```

Validates the entry (1–140 characters, single sentence, mentions `3%`,
UTF-8) and writes it to `/output/entry.txt`, falling back to
`output/entry.txt` when `/output` is not writable.

## License

MIT — see [LICENSE](LICENSE).
