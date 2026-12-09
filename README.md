[![make.fun](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![rank](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/vedreal/hotfix-oneliner-01/rank.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)
[![reward](https://make.fun/badge/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1/vedreal/hotfix-oneliner-01/reward.svg)](https://make.fun/competitions/u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1)

# Friday 5 PM Hotfix: the sharpest one-line commit message

Entry for the make.fun bounty "Friday 5 PM Hotfix: the sharpest one-line commit message". The program writes exactly one line to `/output/entry.txt`: the git commit message for a Friday 5 PM production hotfix.

## The line

```
hotfix: revert Friday deploy, prod is back
```

42 characters. Seven words: what broke (the Friday deploy) and that it is fixed (reverted, prod is back). The wit is the situation itself, a Friday deploy breaking prod, not a pun bolted on.

## How it was chosen

Ten candidate lines were drafted and scored in writing against every criterion in the kit judge rubric, in rubric order: genuine hotfix line, sharpness, plausibility in a real log, wit drawn from the situation, restraint. The full scoring is in [CANDIDATES.md](CANDIDATES.md). The winner was the only line scoring top marks on sharpness, plausibility and restraint while keeping the situational wit, and it is also the shortest candidate, which the tie-break rewards.

Runners-up worth noting: `hotfix: roll back the 5pm deploy, prod is up` (44 chars) was nearly as sharp but spent words on "the" and "roll back", and `hotfix: undo Friday deploy before the weekend` (45 chars) had the best situational wit yet never confirmed the fix, which the rubric ranks above wit.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3 standard library only, deterministic, no network. `main.py` asserts the 1-100 character gate before writing.
