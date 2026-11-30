# Routes

Macro routes for `tools/trace.py`, `tools/why.py` and `tools/polish.py`. The first two lines are a header;
each later line is one macro (`fly F ; open R,C ; kill R,C ; go R,C ; shop NAME ; altar life ; ...`).
Coordinates are (row, col), 1-based. Each route was replayed from the save named here.

| File | Start save (in the original backups) | Covers |
| --- | --- | --- |
| r49_to_ending.txt | saves/12_F49_after_zeno.dat | **Planned** (solver + polish for score) F49 → ending: HP 5348 / 398 / 378, vs. 4115 / 398 / 373 played. Fights the Great Magic Master down to 48 HP, so keep a margin in real play. |
| check_zeno49.txt | saves/11b_F49_before_zeno.dat | **Verified** Zeno event; ends at the real HP 5384. |
| check_dragon_sword.txt | saves/12_F49_after_zeno.dat | **Verified** Dragon, F33 key, Snow Crystal, Sacred Sword; real HP 6836, ATK 388. |
| check_gmm_ending.txt | saves/15b_F25_before_great_magic_master.dat | **Verified** Great Magic Master, princess, F24 corridor, F50; real HP 4115. |
| r44_as_played.txt | saves/10_F44_sacred_shield.dat | **Verified.** F44 → F49 gate exactly as played; matches saves/11 and the F49 save to the HP and gold. |
| rw40p.txt | saves/08_F41_wing_appeared.dat | Wing, Lucky Gold, Super Mattock, Shield. Valid up to F48; its tail used a gate rule later disproved. |
| r45p.txt | 1130-1407 F28 | F45 corridor, Wing up, Ball, Shield. Valid up to F48 (same reason). |
| r44p.txt | saves/10_F44_sacred_shield.dat | Superseded by r44_as_played.txt (wrong F48 gate rule). |
| rswC.txt | 1130-1422 F48 | Superseded (tested a disproved gate hypothesis). |
| r43p.txt | saves/06_F43.dat | Historical: written before the Magician A retreat and the F41 / F48 events were known. |
| r31p.txt, r41q.txt | 1130-1103 F31, 1130-1135 F41 | Historical: written before the F41 mirror event was known. |

Endgame checks use `FLAGS=red12,m38,m31,gifts2,boss40,gk32,life45,mattock47,m39`. Saves whose name starts with a timestamp are raw backups
that stay local; they are not in the repo.
