# Tower of the Sorcerer – solved with a simulator

Notes, tools and saves from beating *Tower of the Sorcerer* (Windows, English Ver1.2) with an exact route
simulator. The first run was completed on 2026-11-30. A second, fully planned run (new game to ending, every save checked
against the model) ended on 2026-12-02 with HP 5849 / ATK 398 / DEF 378 (first run: 4115).

**Walkthrough PDF of the second run: [`guide/TSW_run2_walkthrough.pdf`](guide/TSW_run2_walkthrough.pdf)**

Better solutions exist. A YouTube player reaches the last Zeno fight with HP 38161 / ATK 440 / DEF 582:
[part 1, main game](https://www.youtube.com/watch?v=pxF2GwxAI1U) and
[part 2, the New Game+ round](https://www.youtube.com/watch?v=XKY2Lgx1ygY).

## Contents

| Path | What it is |
| --- | --- |
| `guide/TSW_run2_walkthrough.pdf` | Printable walkthrough of the second run, F3 → ending (HTML source next to it, built by `tools/make_guide.py`). |
| `guide/WALKTHROUGH.md` | The distilled walkthrough: rules, hidden triggers, floors 1–30 map, the verified F31 → ending route, lessons. |
| `PROGRESS.md` | The full session log, newest at the bottom. Every discovery, model fix and plan given. |
| `PLAY_NOTES.md` | Player-reported events that the saves alone could not explain. |
| `PLAN_F31_to_F49.md` | An older generated step-by-step plan (superseded by the routes below). |
| `tools/` | Python tools (see below). |
| `routes/` | Route files that replayed exactly against real saves. |
| `saves/` | Milestone saves (incl. `19_run2_start_F3.dat`, the second run's start), from the oldest backup (F3) to just before the ending. |
| `data/` | A save the model needs for the F35 map after the thief's tunnel. |
| `backup.py` | Copies every game slot here with the stats in the file name. Run it after each in-game save. |

## Tools

All tools run with plain Python 3 (`python -I`). The ones that matter:

- `tools/tsw.py` – `stats SLOT`, `grid SLOT FLOOR`, `plan SLOT FLOOR`, `calc HP ATK DEF` (fight costs vs. every monster).
- `tools/sim.py` – exact simulator on real save maps: magic tolls, Sergeant halving, Magician A retreat (F47).
- `tools/model.py` – `sim` plus all events: altars, merchants, Lucky Gold, the F41 mirror event and wings, the F48
  gate-keeper event, Ball, Super Mattock, gates. It infers items and events already done from the save.
  It reads `data/f35_after_thief_tunnel.dat` for the F35 map after the thief's tunnel.
- `tools/solve2.py` / `tools/solve3.py` – beam search; `solve3` drives it through milestones (`PLAN=lucky,mattock47,...`).
- `tools/polish.py` – local search over a route's macro order (`OBJ=hp`); also repairs a failing route.
- `tools/trace.py SAVE ROUTE [n]` – per-macro log of a route; `tools/why.py` – why a route fails.

Typical environment for the late game, as used in the run:

```
STAFF=0 FLAGS=red12,m38,m31,gifts2,boss40,gk32,life45 LIFE45=once \
  python -I tools/trace.py saves/10_F44_sacred_shield.dat routes/r44_as_played.txt
```

Route files skip their first two lines (a header). `FLAGS` lists one-time merchants and events already used in the
save. Zero-damage kills wait for the Lucky Gold by default (`LATEFREE=0` turns that off).

The model covers the whole game from F31 to the ending: the F49 Zeno fight (dice-5 seal), the Dragon, the Snow Crystal
and Sacred Sword, the Great Magic Master, the princess and the gate of time and space. Every one of those events was
checked against before/after saves from the real run (`routes/check_*.txt`). `solve3.py` stages for the endgame are
`zeno49, dragon, sacred, gmm, end`, and `polish.py` with `OBJ=score` optimizes the game's final score (HP + ATK + DEF).
Floors 1–30 are only partly modelled (see "Open work").

`FLAGS` must list every one-time merchant already used, because the saves don't record purchases:
`red12 m31 m38 m39 life45 mattock47 gifts2` (plus event flags `boss40 gk32`).
`tools/bench.py` and `tools/check.py` need the raw backups from the original run, which are not published.
`tools/savediff.py OLD NEW [floors]` shows every stat, inventory and tile change between two saves.

## Saves

Game saves live in `%LOCALAPPDATA%\VirtualStore\Program Files (x86)\Tower of the Sorcerer\Savedat\saveN.dat`.
Copy one of `saves/*.dat` there as `save1.dat`–`save8.dat` to load it in the game. See `saves/README.md`.

Format: 2-byte header, then floors 0..50 × (121 tiles row-major + 2 bytes), then int32 stats at offset 6273:
HP, ATK, DEF, gold, floor, highest floor, col, row, yellow, red, blue keys, altar uses (171 values in all).
The game rejects edited saves unless value 157 = -4, value 164 = sum of values 0..163 and value 165 = their
alternating sum (+even, -odd). Value 159 is the New Game+ multiplier minus 1.

## New Game+

After the ending the game restarts with a red background. You keep your stats; every monster's HP/ATK/DEF and every item
value is ×44 (save value 159 = 43, set at the ending if it was 0; it never grows). Gold is not multiplied. With the model
in normal units (stats / 44) the solver gets past F10 only with about ATK 440 / DEF 440 and HP ~16,500 at the NG+ start
(a normal start ×44); the second run's 5849/398/378 stalls at F10. Details at the bottom of PROGRESS.md.

## Open work

- The second run's route (`routes/run2_full_F3_to_ending.txt`) is good but not optimal: aim the solver at ATK+DEF
  (DEF altar uses) instead of HP, as the YouTube run suggests. Exact (non-rounded) NG+ thresholds need fractional stats.
- Fairy special ranks (FIGHTER, BRAVE MAN, HERO, SWORD EMPEROR, FIGHTER GOD): thresholds not decoded yet.
- Magician A retreat: only seen on F47 (one even stepped back on approach); on F41 and F46 they stood still.
- Unexplored events: the F23 field of ~45 event squares and the F30 event (6,6).
- The key part of the fairy score is not decoded yet (the high-score files hold the entries if needed).
