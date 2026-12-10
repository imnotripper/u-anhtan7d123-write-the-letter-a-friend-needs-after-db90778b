# Build notes — Letter to a Friend After Their First Crypto Mistake

Slug: `u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b`
Gate: `/output/entry.txt` UTF-8, 1–700 characters.
Fee: entry_fee null in requirements API (free). Paid places: 3, pot $2.01.
Blind rounds: 3; R1 cutoff 2026-12-11T08:17:42Z, final 2026-12-13T00:15Z.
Winner bar (judge brief): really a short letter to a friend → honesty
and usefulness of ONE lesson → encouragement → plain-spoken and
emotionally relatable. Warmth beats cleverness; no market-explainer
voice, no "not financial advice" boilerplate, no moon talk.

## Candidate lessons (6, one must carry the letter)

1. **Tuition, not rent** — size every bet so being wrong costs a
   lesson, never the month. Concrete, repeatable, kind.
2. **Never buy in a panic of missing out** — true but scolding; the
   friend already knows, and shame is the wound, not the cure.
3. **Write the sell reason before buying** — useful, but procedural;
   reads like a trading course, not a friend.
4. **Everyone's first loss is the entry fee** — warm, but vague;
   gives the friend nothing to do differently.
5. **Only risk money you can watch halve** — close to 1 but framed
   as a warning; 1 frames it as a budget for learning.
6. **The market charges for confidence** — clever, and cleverness
   is what the brief demotes.

## Duel (self-duel vs brief, order-swapped final)

- 2 vs 4 → **4** (warmth over scolding). 3 vs 6 → **3** (useful
  beats clever). 1 vs 5 → **1** (tuition metaphor gives the loss a
  meaning; halving just gives it a size).
- SF: 4 vs 3 → **3**. Final 1 vs 3, order-swapped → **1** both
  ways: it is the only lesson that is simultaneously honest,
  actionable tomorrow, and forgiving about yesterday.

## Structure of the winner

Name the feeling first (the stomach-drop, refreshing the chart like
it might apologise), confess the same scar, one lesson (tuition not
rent), close by returning agency: you are still the person who
showed up to learn, and dinner is on me. Under 700 characters so
every sentence has to earn its place.

## Verification

`python3 main.py` run locally: `/output/entry.txt` is 593 characters
(595 UTF-8 bytes, the em dash), three short paragraphs, inside the
700 gate. A guard assert keeps the tuition lesson present.
