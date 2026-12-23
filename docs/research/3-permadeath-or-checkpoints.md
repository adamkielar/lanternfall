# #3: Permadeath or checkpoints?

**Decision open.** Recommend A (permadeath) for the first scored version: it gives the talk an
explicit ending without a restore path or a second score policy. Consider E only if a timed
rehearsal shows that restarting would crowd out the descent the presenter wants to show.

## Evidence

**Read (2026-12-23):** [The owner's issue](https://github.com/adamkielar/lanternfall/issues/3#issue-7107814083)
asks whether darkness or death ends the run or returns the player to the start of the current level.
It explicitly asks for a comparison in a five-minute session at a talk. That is the scenario for
this brief, not a measured runtime or a confirmed schedule for a particular event.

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

**Read (2026-12-23):** [Supergiant's Hades FAQ](https://www.supergiantgames.com/blog/hades-faq/)
(updated 2025-07-16) says optional God Mode improves damage resistance and increases it on death.
For D, the distinction is when help arrives: Lanternfall's proposed rescue would continue the
current attempt, whereas the precedent supports making failure less punishing through optional aid,
not the proposed in-place rescue mechanic.

**Read (2026-12-23):** [Motion Twin's Dead Cells update 25 notes](https://dead-cells.com/patchnotes/25)
document a Training Room for practicing against previously encountered enemies and bosses, and
optional Aspects that block new Boss Cell unlocks and flawless boss achievements. For E, this
suggests two separate design choices: let players practice specific encounters and say clearly
what assisted play doesn't count toward. It doesn't establish how much time E would save.

**Ran (2026-12-21):** `@('ddd','ss','q') | python -B -m lanternfall | Select-String '^turn '`
printed status lines beginning `turn 0`, `turn 3`, and `turn 5`. That was a baseline movement
session, not a test of either proposed failure policy.

## Option previews

**A. Permadeath**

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

## Additional options

These are proposed rules, not existing behavior or measured talk timings. All three use
in-memory state only, discard leftover keys on a failure, and count any successful fatal
move in the turn total. **Read (2026-12-21):** [The score ticket](https://github.com/adamkielar/lanternfall/issues/13)
asks for depth and turns on the last screen, then exit 0. For any option that resumes play,
the score ticket should distinguish a recoverable failure from a terminal one.

**C. One level retry per run**

```text
enter level -> capture level-start state
first failure anywhere in the run -> spend the retry -> restore level start
next failure -> show final depth, total turns and retry used -> exit 0
```

Save the same level-start state as B, including entry oil and level contents, plus one
run-wide retry flag. Keep deepest depth and total turns across the retry, and show whether
it was used. For a five-minute talk, this buys one recovery without making every failure
replayable. It won't help if the restored entry oil is too low to finish the level.

**D. One rescue without rewinding**

```text
first failure anywhere in the run -> spend the rescue
     -> stay at the last valid position; restore a fixed oil reserve and health if present
     -> keep the room as it is; wait for fresh input
next failure -> show final depth, total turns and rescue used -> exit 0
```

Keep the live room, consumed pickups, deepest depth and total turns; add a run-wide
rescue flag rather than a level snapshot. Show rescue use with the score. For the talk,
this would let the presenter continue from near the failure instead of replaying the room.
The reserve might still be too small to reach safety, or a death hazard might still block
the route. Pick a safe recovery position rule and rehearse the reserve on the talk seed.

**E. Scored runs and rehearsal runs**

```text
launch -> choose scored (default) or rehearsal
scored failure -> show final depth and total turns -> exit 0
rehearsal failure -> restore level start -> wait for fresh input
rehearsal quit -> show depth and turns as practice stats -> exit 0
```

Store the chosen mode for the run; take B's level-start snapshot only in rehearsal and use
the agreed entry oil rule. Count all turns in both modes, but label rehearsal throughout
and keep its totals out of scored results. For a five-minute talk, the presenter can choose
recovery without changing the default stakes. If the point of the talk is to show a scored
ending, rehearsal mode won't demonstrate it; the two modes also need separate coverage.

## What to check in rehearsal

Once descent and failure exist, use one fixed seed and plan a route that reaches the next level.
Time it with narration, then repeat with a deliberate failure after descent. Include the relaunch
and replay for A; for a recovery option, time how long it takes to regain control and proceed.
Note whether the audience gets to see descent, the consequence of failure, and the meaning of the
final score within the issue's five-minute scenario. If A fits, keep the simpler score and state
rules. If it doesn't, choose between showing a scored ending and showing more of the descent
before adding a recovery mode. These are proposed checks, not timing results.

## Proposed tickets

The tickets below cover the two original options. Wait for the owner's recorded choice
before defining implementation for an additional option or implementing any path.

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
