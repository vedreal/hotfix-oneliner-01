# Candidate lines for "Friday 5 PM Hotfix: the sharpest one-line commit message"

Judge rubric (from the kit's competition.yaml, in priority order):
1. **Genuine hotfix line** - a one-line git commit message for a Friday 5 PM production hotfix, clearly about that hotfix, not a slogan or headline.
2. **Sharpness** - cuts to the point in the fewest hard words; a tired engineer glancing at the log at 5 PM on a Friday knows what broke and that it is fixed.
3. **Plausibility** - could sit in a real shared history without embarrassment; follows commit-subject conventions.
4. **Wit from the situation** - the late hour, the panic, the broken deploy; not a pun bolted on.
5. **Restraint** - no filler, no ticket noise, no explaining, no exclamation marks doing the work of precision.

Scores are 1-5 per criterion. Criterion 1 is a gate (a line that fails it loses outright); criteria are then weighed in rubric order.

## Candidates

### 1. `hotfix: revert Friday deploy, prod is back` (42 chars)
- C1 genuine hotfix line: 5. `hotfix:` scope, a revert, production. Reads exactly like a real Friday hotfix subject.
- C2 sharpness: 5. Seven words. Names what broke (the Friday deploy) and that it is fixed (reverted, prod is back) with nothing extra.
- C3 plausibility: 5. Lowercase imperative-style subject, conventional `hotfix:` prefix, comma splice is normal in commit subjects. Sits in any log without embarrassment.
- C4 wit from the situation: 4. The wit is the situation itself: a Friday deploy broke prod and got reverted. No bolted-on pun; "Friday deploy" carries the whole joke every engineer already knows.
- C5 restraint: 5. No filler, no ticket, no exclamation, no explaining.
- **Total: 24/25. WINNER.**

### 2. `fix: revert bad Friday deploy, prod is back` (43 chars)
- C1: 5. Genuine hotfix line.
- C2: 4. "bad" adds a hard word that says nothing "Friday deploy" does not already imply; one word longer than candidate 1 for no gain.
- C3: 5. Plausible, conventional.
- C4: 4. Same situational wit as candidate 1.
- C5: 4. "bad" is mild filler.
- **Total: 22/25.** Loses to candidate 1 on sharpness and restraint.

### 3. `hotfix: roll back the 5pm deploy, prod is up` (44 chars)
- C1: 5. Genuine hotfix line.
- C2: 4. "the" and "roll back" cost words versus "revert"; "5pm" is precise but "Friday" is the sharper hook.
- C3: 5. Plausible.
- C4: 4. "5pm" draws wit from the hour itself, good, but "Friday deploy" is the stronger situational anchor.
- C5: 5. Restrained.
- **Total: 23/25.** Close, but wordier than candidate 1 and "Friday" beats "5pm" for the situation.

### 4. `fix: Friday deploy broke checkout, reverted` (43 chars)
- C1: 5. Genuine hotfix line.
- C2: 4. Names a specific breakage (checkout), which is informative, but "broke checkout, reverted" is clunkier than "revert Friday deploy, prod is back"; it says the deploy was reverted but not that prod is actually back.
- C3: 5. Plausible.
- C4: 3. "Friday deploy" wit is there, but the checkout detail reads like a status report rather than the Friday story.
- C5: 5. Restrained.
- **Total: 22/25.** Specificity helps, but it confirms the revert, not the recovery, and reads flatter.

### 5. `hotfix: undo Friday deploy before the weekend` (45 chars)
- C1: 5. Genuine hotfix line.
- C2: 3. "before the weekend" is wit, not information: it never says prod is back, so the tired engineer does not actually know the fix landed.
- C3: 5. Plausible.
- C4: 5. Best situational wit of the set: the whole joke is the Friday hour, nobody wants to babysit prod all weekend.
- C5: 5. Restrained.
- **Total: 23/25.** Strongest wit, but criterion 2 outranks criterion 4 and this line fails to confirm the fix.

### 6. `fix: revert the deploy that broke prod at 5pm` (45 chars)
- C1: 5. Genuine hotfix line.
- C2: 3. "the deploy that broke prod" is a relative clause doing the work of two words; "Friday" is missing, so the Friday anchor is only "5pm".
- C3: 5. Plausible.
- C4: 3. "5pm" nods at the hour but the line is mostly mechanism, not situation.
- C5: 4. "the" and "that" are filler words.
- **Total: 20/25.** Wordy for what it says.

### 7. `hotfix: Friday deploy took down checkout, reverted` (50 chars)
- C1: 5. Genuine hotfix line.
- C2: 3. Longest of the serious contenders; "took down checkout" is vivid but costs five words, and again it confirms the revert, not the recovery.
- C3: 5. Plausible.
- C4: 3. Vivid, but the drama is in the verb, not the Friday hour.
- C5: 5. Restrained.
- **Total: 21/25.** Too long; sharpness is the second criterion and this line spends words on the crash instead of the fix.

### 8. `fix: roll back Friday deploy, prod stable again` (47 chars)
- C1: 5. Genuine hotfix line.
- C2: 4. "roll back" is two words where "revert" is one; "stable again" is good confirmation but wordier than "is back".
- C3: 5. Plausible.
- C4: 4. "Friday deploy" carries the situational wit.
- C5: 5. Restrained.
- **Total: 23/25.** Solid, but loses to candidate 1 on sharpness word for word.

### 9. `hotfix: revert Friday deploy, prod back for the weekend` (55 chars)
- C1: 5. Genuine hotfix line.
- C2: 3. Confirms the fix AND adds the weekend wit, but at 55 chars it is the longest line here; "for the weekend" is four extra words.
- C3: 5. Plausible.
- C4: 5. The weekend payoff is the best situational wit after candidate 5.
- C5: 5. Restrained.
- **Total: 23/25.** The wit does not buy back the sharpness it costs; criterion 2 outranks criterion 4.

### 10. `fix: revert Friday deploy, checkout works again` (47 chars)
- C1: 5. Genuine hotfix line.
- C2: 4. Names the specific breakage and confirms recovery, but "checkout works again" is three words where "prod is back" is three shorter ones, and checkout is a guess at what broke while prod covers everything.
- C3: 5. Plausible.
- C4: 4. "Friday deploy" wit is present.
- C5: 5. Restrained.
- **Total: 23/25.** Good, but "prod is back" is both shorter and more general than "checkout works again".

## Decision

**Winner: candidate 1, `hotfix: revert Friday deploy, prod is back` (42 chars).**

It is the only line that scores 5 on sharpness, plausibility and restraint while keeping the situational wit intact: seven words, the Friday deploy named as what broke, the revert plus "prod is back" as the fix confirmed, and the joke is the Friday deploy itself rather than any bolted-on pun. Every longer or more specific rival spends words the judge's second criterion punishes, and every wittier rival (candidates 5 and 9) spends those words on the weekend instead of confirming the fix. At 42 characters it is also the shortest candidate, which the tie-break (smaller text wins an exact tie) rewards.
