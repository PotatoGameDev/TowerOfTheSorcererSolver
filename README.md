# Tower of the Sorcerer – solved with a simulator

Notes, tools and saves from beating *Tower of the Sorcerer* (Windows, English Ver1.2) with an exact route
simulator. The run was completed on 2026-11-30.

## Contents

| Path | What it is |
| --- | --- |
| `guide/WALKTHROUGH.md` | The distilled walkthrough: rules, hidden triggers, floors 1–30 map, the verified F31 → ending route, lessons. |
| `PROGRESS.md` | The full session log, newest at the bottom. Every discovery, model fix and plan given. |
| `PLAY_NOTES.md` | Player-reported events that the saves alone could not explain. |
| `PLAN_F31_to_F49.md` | An older generated step-by-step plan (superseded by the routes below). |
| `tools/` | Python tools (see below). |
| `routes/` | Route files that replayed exactly against real saves. |
| `saves/` | 19 milestone saves, from the oldest backup (F3) to just before the ending. |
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
HP, ATK, DEF, gold, floor, highest floor, col, row, yellow, red, blue keys, altar uses.

## Open work

- Floors 1–30 were played before the simulator existed. A fresh new-game save would let the solver
  produce a verified route for the whole game (option A in the session notes).
- Magician A retreat: only seen on F47 (one even stepped back on approach); on F41 and F46 they stood still.
- Unexplored events: the F23 field of ~45 event squares and the F30 event (6,6).
- The key part of the fairy score is not decoded yet (the high-score files hold the entries if needed).
