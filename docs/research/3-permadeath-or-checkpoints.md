# #3: Permadeath or checkpoints?

**Recommendation (not a decision):** Use permadeath for the first playable version. Give the
presenter a rehearsed seed and a planned failure, then relaunch if time allows. This keeps the score
to one attempt and makes the failure screen a clear ending. If the talk must show later levels even
after a mistake, choose level checkpoints instead.

## Evidence

**Read (2026-12-21):** [The owner's issue](https://github.com/adamkielar/lanternfall/issues/3)
asks whether darkness or death ends the run or returns the player to the start of the current level.
**Read (2026-12-21):** [The current game code](https://github.com/adamkielar/lanternfall/blob/d3836261f0b6f98fd6c171969cfb43f352ae38c3/lanternfall/game.py)
keeps the room, position and turn count in memory; only successful moves add turns, and the loop
exits on `q` or EOF. It has no oil, death, level progression, save state or score.

**Read (2026-12-21):** [The oil ticket](https://github.com/adamkielar/lanternfall/issues/4)
specifies 60 starting oil and one oil per successful move;
[the stairs ticket](https://github.com/adamkielar/lanternfall/issues/11) derives the next level from
seed and depth; [the flask ticket](https://github.com/adamkielar/lanternfall/issues/12) removes
flasks on pickup; [the score ticket](https://github.com/adamkielar/lanternfall/issues/13) calls for
depth reached and turns taken on the last screen, then exit status 0.

**Read (2026-12-21):** [The Berlin Interpretation as posted by Jeff Lait](https://groups.google.com/g/rec.games.roguelike.development/c/Orq2_7HhMjI)
describes permadeath as restarting from level one and treats optional save-and-quit as distinct
from a reusable checkpoint. **Read (2026-12-21):**
[Celeste's developer page](https://maddymakesgamesinc.itch.io/celeste) presents fast respawns as
a way to keep players moving and learning after a death. These are design precedents, not
measurements of a Lanternfall talk.

**Ran (2026-12-21):** `@('ddd','ss','q') | python -B -m lanternfall | Select-String '^turn '`
printed status lines beginning `turn 0`, `turn 3`, and `turn 5`. That was a baseline movement
session, not a test of either proposed failure policy.

## Option previews

**A. Permadeath (recommended)**

```text
move -> lantern empty or player dead
     -> show cause, deepest level reached, total turns
     -> exit 0; next launch starts a new run
```

Proposed state: keep only live run state; no restore point or disk save. Count successful turns
through the fatal move, then freeze the score and ignore leftover movement keys on that line.
For a five-minute talk, this gives the presenter a clear ending to show; an early mistake could
force a replay of the opening instead of showing descent. Rehearse a descent and a failure on the
same seed before relying on either fitting the slot.

**B. Retry the current level**

```text
enter level -> capture in-memory level-start state
move -> lantern empty or player dead
     -> restore that state; keep total turns and deepest level
     -> show cause and retry; wait for fresh input
```

Proposed state: restore position, entry oil, health if present, and level contents including
flasks. Seed and depth can regenerate the starting layout; they cannot recover the player's
entry resources. No disk save. Keep turns spent on failed attempts in the score so retries are
not free, and show retries separately if needed to explain the total. For the talk, a mistake
would not force a replay of earlier levels. But a checkpoint entered with too little oil could
strand the presenter in the same failure loop. If choosing checkpoints, also choose an entry
oil rule; a full refill at each level start is a simple proposal, not a guarantee a route fits
the budget. A retry is not the last screen, so explicitly revise the score ticket's exit
condition for this option.

## Proposed tickets

Both proposals wait for the owner's recorded choice. Implement only the selected path.

- **If A: Implement terminal failure and score (existing #13).** Acceptance: lantern exhaustion
  and any implemented death path each show one final screen with the cause, deepest depth and
  successful turns (including the fatal move when it costs a turn), then exit 0. Extra keys on
  that input line cannot change the score. A fresh launch starts a new run. Cover the failure
  and score in tests and show a seeded piped session once seeded levels are available.
- **If B: Implement level-start restore and revise #13's score/exit contract.** Acceptance:
  same-seed retries restore the same start position and level contents, including consumed
  flasks, plus the agreed entry oil and health if present. Failure shows the cause, discards
  leftover movement keys, and resumes at the same depth on fresh input. Total turns and deepest
  depth do not roll back; explicit `q` shows the final score and exits 0 instead of ending on
  the first failure. Tests cover repeated failures and cumulative turns; a seeded piped
  session shows a retry after descent and the final score on quit. Rehearse that seed to
  verify the retry budget and talk timing.
