# Tower of the Sorcerer – coaching progress

Last session: 2026-11-19/20. Resume by telling Claude "let's continue Tower of the Sorcerer".

## Where we are (slot 7, backup `1120-1027_save7_F33_HP432_A132_D86_G273_Y4.dat`) – 2026-11-20
- Floor 33, got the Knight Sword (+40 ATK). HP 432, ATK 132, DEF 86, gold 273, 4 yellow keys, 0 red/blue. Altar used 9x.
- HP is now the bottleneck. Done on F31-34: F31 blue key, F32 crystals (+4 each at 31-40), both blue potion rooms (800 each), F32 altar (ATK+8, then life +900), F33 trap + sword.
- F33 sword trap: stepping on (5,10) walls you in with 2 Ghost Soldiers + 2 Soldiers (had to gold-farm old floors for an altar purchase first).
- F32 forced Golden Knight event on the way up; F33 old man: "more haste, less speed".
- Altar prices seen: 580 (8th), ~740 (9th). Floor-32 altar: life 800->900?, ATK+8, DEF+16.

## Update 11:00 (slot 4): F34 HP830 A132 D86 G271 Y0
- Earlier slot-8 line was a dead end (HP too low); reloaded slot 6, redid gold run with 6 ZKs, trap+sword, then F34 blue pot route.
- F7 merchant is gone; F28 merchant buys yellow keys for 100 (useful for altar gold).
- Potion values by tier: F1-10 red 50 / blue 200; F11-20 ~100/400; F31+ red 200 / blue 800. Crystals +4 at F31-40.
- F2: prison block behind Bdoor (1,3); thief in cell (11,11), 3 blue pots cell (10-11,3-4), merchant (4,11), old man (7,11), GK B (2,6),(2,8).
- F13: sword in the middle of a lava field (needs an item; F37 Item2a?). Wings of descent (F45) -> floor 0 Lucky Gold.
- Old man F31: attack the Swordsman only when your attack beats his (he probably hits twice).
- Plan: F32 Gate-Keepers (2x376) -> Bkey + 4Y + 200g; then F18 Bdoor room / sell keys -> altar. tools/search.py = order search.

## Update 13:45 (slot 3: F38 HP1298 A162 D146 G536 Y2, Warp Staff 2 uses left)
- Mattock = Giant Octopus drop (F15), single use, breaks 4 adjacent walls. Took F37 bottom-left room (2 Bkeys).
- F39 riddle: open top-middle (2,4) + middle-right (4,6) doors in the left door grid (behind Bdoor 8,2) -> Warp Staff (3 uses, mirrors you through floor centre: (r,c)->(12-r,12-c); can't land on items/objects).
- F38 shield (+40 DEF): walk onto trap (6,2), take shield (7,2), warp out from (6,1).
- F40 boss: touching red door (8,6) starts cutscene + forced fights WITH MONSTERS STRIKING FIRST:
  3 Ghost, 3 Soldier, 3 Swordsman, 3 Knight. At 162/146 = 204+486+1602+756 = 3048 HP. Swordsman = 534 each (680-DEF).
  Killing them beforehand (via warp) doesn't help - they respawn. Search says ~900 HP short with all remaining resources.
- Merchants: F12 right red key gone; F12 left (hidden) sells keys 1000 each; F38 3 yellow keys/200 (bought); F39 3 blue keys/2000.

## Update 2026-11-21 01:10 - FLOOR 40 BEATEN (slot 5: F41 HP2724 A178 D122 G1015 Y5, Warp Staff 2 charges)
- Replayed from the F31 backup with tools/solver.py routes (solver_route_from_slot*.txt). Re-plan from each new save; real game differs a bit.
- F40 boss room needs a RED KEY or the WARP STAFF (warp from (9,6) to (3,6), then touch the door from inside).
  Ambush: Golden Knight + 3 Ghost + 3 Soldier + 3 Swordsman + 3 Knight, monsters strike first. Kill Golden Knight + Swordsmen
  first via warp for extra gold (they respawn for the cutscene anyway). Hall afterwards is full of potions/crystals.
- F12: red key merchant is the hidden one at (1,1) behind Ydoors (5,4),(4,1) - one-time 800. Right merchant (1,11) sells Y keys 1000 each.
- F41: Magic Sergeants (4,5),(4,7): standing on (4,6) HALVES HP EVERY TIME. Arrival column is isolated; warp from (2,6) lands
  at (10,6) next to the upstairs. Side loot needs blue keys (doors 6,5 / 6,7). Hidden wall (2,10).
- Strings: Magician attacks with magic when adjacent; sacred shield (anti-magic) on non-existent floor 44 (teleport only);
  Lucky Gold floor 0 (needs Wings of descent, F45); F13 lava sword.

## Session end 2026-11-21 ~01:35 - resume from SLOT 2 (F43 arrival)
- F42: Magician B hits 100, Magician A 200 per step adjacent. Took F42 top-right keys + 1 blue key. Bottom-right keys/Bkey
  behind Sergeant pair (8,9)/(8,11) - (8,10) halves HP. Red key (2,6) behind Dark Knight (DEF 210 -> need ATK > 210).
  Skipped Vampire Bat corner (blue pot 9,1, keys, blue crystal) ~1070 HP.
- Warp Staff: 1 charge left. Next altar ~1580 gold (life ~+1300).
- Ideas: F45 wings (10,2) behind gate -> fly up from F43 to F44 (sacred shield, anti-magic, at 6,6). F43 shield item 3b (4,9).
- Solver (tools/solver.py) is modelled up to F40 only; floors 41+ need Sergeant halving + Magician adjacency added.

## Next steps
- F31: red potions (11,2) [Ydoor 7,1 + Ghost 9,1] and (1,10) [Ydoor 5,11 + Ghost 3,10]; merchant (11,1), old man (1,11) – find out what they offer.
- Thief moved F29 -> F2 (11,11): talk to him (F35 Dragon tunnel?). F35 is blocked by the Dragon (can't hit).
- F32 Gate-Keepers B (10,1),(10,3) ~376 HP each, 100g each -> gate (9,2) -> 4 Ykeys + blue key (8,4).
- F34: blue potion (11,1) via Slime Man(3,2), Ydoors (4,2),(8,2), Ghost (9,3), Soldier (11,2) ≈ 640 HP; red crystal/potion (11,11),(10,11) via Ydoor (10,8) + Soldier (10,9).
- Blue doors worth keys: F18 (6,6) room (2 red pots, red+blue crystal, gold), F20 (6,2),(6,10), F33 (3,1).
- Old floors are fully farmed (only ~90g of slimes left).

## Lessons learned (important!)
- Blue keys are the scarcest resource. Before opening any blue door, check the whole area's blue doors vs. keys.
- Hidden walls (tile code 0a) hide events: floor 12 key shop, floor 16 Elixir man, floor 19 Cross. Floor 14 top-left pocket (blue door + 3 Zombie Knights) hid the red key.
- Altar: floor 12's gives double floor 4's (ATK +4 / DEF +8 / life +400). Prices 20,40,80,140,220,320,440,560…
- Merchants: 6F blue key 50 (once), 7F five keys 50, 12F red key 800, 15F blue key 200 (once).
- Elixir: HP scales with ATK+DEF ("the later you use it, the better"). A second elixir exists somewhere.

## Files
- `tools/solver.py [save] [beam] [per_bucket]` – route solver (floors 1-40, goal = survive F40 ambush). Game model reads real maps,
  auto-collects items/free kills, models events (F32 GK, F33 trap, octopus+mattock, F2 prison/thief tunnel, F38 shield, F39 staff,
  F40 first-strike ambush), merchants, altar (price 20+10u(u+1), life 100(u+1)), key selling. Weights via env TSWW="threat=0.1,y=160,...".
  STATUS: model reproduces the real route within ~50 gold (tools/replay.py), but the beam search still gets stuck before the F33 sword
  trap (myopic heuristic) – needs better search (rollouts / milestone-guided) next session.
- `backup.py` – run after every save: copies all slots here with stats in the name (skips duplicates).
- `tools/tsw.py` – `stats [slot]`, `calc HP ATK DEF`, `plan SLOT FLOORS [HP,ATK,DEF] [first_new_floor]`, `grid SLOT FLOOR`.
- `tools/render.py SLOT FLOORS out.png` – draws floors with the game's tiles (needs Pillow).
- Saves live in `%LOCALAPPDATA%\VirtualStore\Program Files (x86)\Tower of the Sorcerer\Savedat` (Windows redirect). The game UI shows slots 1–8 only.

## Session 2026-11-21 (cont.) - F43 plan from slot 2 (HP1172 A178 D122 G1095 Y7 B1)
- F43: arrive (1,1); upstairs (11,1) via Bdoor (4,1) + Ydoor (8,1). Magician A (4,4) [avoid (3,4),(5,4)], Magician B (7,9) [(6,9) unavoidable, 100/step].
- Phase A (bottom): Bdoor 4,1 -> SlimeLord 5,2 -> Ydoor 6,3 -> SlimeLord 7,5 -> BluePot 6,6 -> Ydoor 6,8 -> RedPot 7,11 -> Ykey 8,10
  -> Ydoor 9,11 -> Bkey 11,11 -> Ydoor 10,8 -> Bdoor 11,6 -> 3 BluePots (9-11,4). Expected HP ~3620, Y4, B0.
- Phase B (top): Ydoor 1,3 -> SlimeLord 1,5 -> Ydoors 1,7/1,8 -> Magic Sergeant 1,9 -> shield 4,9 (via 2,9/3,9). ~1032 HP at DEF 122.
- Later floors: F45 row 1 is a free corridor to upstairs (1,11); F46 has an altar (1,5-7). Final boss likely Great Magic Master (4500/560/310) -> need ATK > 310.
- Phase A done (slot 4): HP 4570 Y4 B0 G1175 - F41+ potions are worth more than F31-40 (~+850 over the 800/200 model; blue ~1000?).
- Halving rule (user's point): a Sergeant-pair tile costs HALF CURRENT HP -> cross with low HP and drink potions after, or kill one Sergeant
  of the pair first when half your HP > its fight cost. F45 halving tile (10,8); F47 (4,7),(4,9). Solver does NOT model 41+.
- F43 shield (4,9) = +50 DEF (172). It's a TRAP: Sergeant (1,9) flees to (1,11), walls at (1,7),(1,10) seal the pocket (only exit = Dark Knight 4,7).
  Escape = last Warp Staff charge from (1,8) -> (11,4). Slot 6 = before shield (HP4094 Y1).
- Slot 5 = F45 arrival HP3994 A178 D172 G1215, 0 keys. F45/F46 need keys -> go back for keys first.
- Key sources: F33 Ykey (10,5) free (Soldier 28HP). F42 BL: Ydoor 6,1, Vbat 8,3 -> Y(9,2),(9,3); BluePot (9,1) [take LATER], Vbat 10,1 -> Y(11,1),(11,2), BlueCrys.
  F42 BR: magician B hits at (5,9),(6,10); (8,10) halves; kill Sergeant 8,9 (556) -> 5Y + Bkey. Do BL bats first to lower HP before halving.
  F41: big loot both sides behind Bdoors (6,5),(6,7); Bkeys (1,4),(1,8). F20 Bdoor rooms still closed.
- F33 (10,9) tile 07 = old sword-trap trigger: walls (10,8) again. Not a real trap (exit north via 7,10 -> row 1). F33 key (10,5) now needs
  Bdoor (11,4) from the left side -> not free. Slot 3 = F33 after this, HP3994 0 keys. Code 07 tiles = event triggers, warn the user.
- Plan: F42 BR first (halving at ~3794), then BL with the new keys.
- F42 done (slot 3): HP1269 A178 D177 G1415 Y8 B1. Confirmed F41+ potions: blue 1000, red 250; blue crystal +5 DEF.
- F41 plan (arrive 11,6): Ydoors 9,6/8,6/7,6 -> (6,6) [never go north of 5,6: halving 4,6]. Right side via Bdoor 6,7:
  SlimeLord 7,8 + Ydoor 8,8 -> RedPot 9,9, Y 10,8/10,9/11,9, BlueCrys 11,8; then (6,9),(5,10) Magician B hits -> Ydoors 4,11/3,11/2,11
  -> RedPot 1,11 -> hidden wall 2,10 -> Bkey 1,8. Left side Bkey 1,4 needs killing Magician B 5,3 (579). Altar u=12 costs 1580.
- F41 hidden wall (2,10) does NOT open from the (2,11) side. Fallback for Bkey (1,8): kill Magician B (5,9) from (5,10) (~564 + 100 magic)
  -> Ydoor 4,9 -> 3,9 -> 2,9 -> 2,8 -> 1,8. Autosave (slot 0) at that point: HP1303 D182 G1455 Y4 B0.
- Slot 6: F41 right side done + Bkey 1,8 (Magician B killed from 6,9): HP589 D182 G1535 Y6 B1. Top-right Ydoors 4,11/3,11/2,11 still shut.
- Next: Bdoor 6,5 -> SlimeLord 7,4 (256) -> Ydoor 8,4 -> RedPot 9,3, Y 10,3/10,4/11,3, RedCrys 11,4. Then decide: Vbat+3Y blue pots (net +584),
  Bkey 1,4 (Magician B 5,3 564 + Magician A (2,2) 200 hits each way at 2,3). F46 altar reachable from arrival via Bdoor 1,9.
- Slot 4: F41 left-bottom done: HP583 A183 D182 G1575 Y8 B0 (red crystal +5 ATK). NOTE: 0 Bkeys -> F46 altar (behind Bdoor 1,9) needs Bkey 1,4.
- Plan: Vbat 6,11 -> 3 Ydoors -> BluePot 11,11; (6,3) hit, Vbat 6,1 -> 3 Ydoors -> BluePot 11,1; Magician B 5,3 from 5,2; Ydoor 4,3 ->
  (2,3) Magician A hit 200 each way -> Bkey 1,4. Expect HP~587 G1755 Y1 B1. Then F46 altar via Bdoor 1,9.
- Slot 7: F46 after altar life+1300 (u=13 now; F46 altar offers life 1300 / ATK 10 / DEF 20 for 1580): HP1987 A183 D182 G175 Y1 B0.
  DEAD END: F46 needs 3 Ydoors (3,11),(5,11),(8,11) to reach upstairs; no keys obtainable without keys/gold. My error: 6 Y spent on F41 pots.
- Exe strings: merchants include "four keys and a blue key for 1000 Gold" (probably F31 merchant 11,1, free to reach, never bought),
  "life +2000 for 1000 Gold", "super mattock 4000". Items: Snow Crystal (lava->stone, F13 sword), Magic Key (opens all doors on a floor),
  wings up/down, Lucky Gold (x2 gold, floor 0). Item30 F46 (8,3), Item2a F37 (sealed room).
- New plan from slot 4 (F41 HP583 Y8 B0 G1575): F31 merchant 4Y+1B (-1000g), then both F41 blue pots, skip Bkey 1,4 and altar,
  F46 3 Ydoors -> F47 with ~HP1550 Y3 B1 G~675.
- F31 merchant ALREADY USED (4Y+1B deal gone). Remaining gold->keys: F12 right merchant 1000g/Y key; F39 3 Bkeys 2000g.
  Unverified: "life +2000 for 1000g" merchant (F45 3,9?) and "super mattock 4000g" (F47 2,5?).
- Chosen plan from slot 4: right F41 blue pot only (Vbat 6,11 + 3Y), skip Bkey 1,4 / altar / left pot, keep gold (~1625)
  -> F46 Ydoors 3,11 / 5,11 / 8,11 -> F47 with ~HP1067 Y2 B0 G1625.
- Slot 5: F47 arrival HP1067 A183 D182 G1625 Y2 B0. ANALYSIS: also a dead end. F47 left route to upstairs (Ydoors 11,7/11,3,
  Magician A 9,1, magic hits around Magician B 11,5) -> F48 with ~420 HP, 0 keys; F48 needs much more (Vbat 5,11, MagB 7,10,
  halving squares (4,7),(4,9) on row 4). F47 top route needs Bdoor (1,3). F45 wing (10,2) is behind a RED door (8,2).
- Endgame facts: Great Magic Master 4500/560/310, Zeno 8000/5000/1000 (F50?). Sacred Sword (F13 lava, Snow Crystal) and
  Sacred Shield (F44, reached by Wing to fly up from F43 - probably land on same (r,c): stand on F43 (6,6) -> F44 shield (6,6)).
  F48: Sword36 (10,8) behind gate 04 (8,8) - opens after beating its guards.
- DECISION NEEDED: reload an earlier save (F43 arrival backup 1121-0132_save2...) and plan 41-50 with a solver that models
  magician tolls + halving (tools/solver.py only covers 1-40).

## 2026-11-22 ~01:00 - Simulator + verdict on the F43 line
- NEW tools/sim.py: exact route simulator on real save maps (Magician tolls on ENTERING an adjacent square, Sergeant halving,
  F43 shield trap, Orb of Flying arrival rules, F43->F45 stairs). Reproduces real results exactly (F43 phase A 4570; F42 1269).
  Route file commands: go/kill/open/up/down/fly/warp/altar/buy12/buy39/buy45/magickey/set/assert.
- NEW tools/search41.py: beam search over macro moves (F41-F48 areas). From the F43 shield save
  (1121-1814_save7_F43_HP4094_A178_D172_G1215_Y1.dat, staff 1) the best route reaches F48 with only ~1200 HP, 0 keys;
  NO route crosses F48 (Vbat + 2 halving squares + SlimeLord + Vbat + Magician B), even assuming a life+2000/1000g merchant.
- Extra blockers: F49 arrival has a RED door (11,3) right after the stairs. Red keys: F42 (2,6) behind Dark Knight (DEF 210,
  needs Holy Sword F48 +50), F37 sealed room (Super Mattock 4000g). F48 Holy Sword gate (8,8): "never a gate without a
  Gate-Keeper" - guards unknown. Item codes: 0x2c Wing up (F45), 0x30 Magic Key (F46 8,3), 0x2a Destructible Ball (F37).
- Exe hints: "41st floor is perfectly symmetrical", "symbol of 5 on a pair of dice seals magic - remember it for the boss of
  this area", Magic Master halves HP, Dragon needs holy sword+shield+Dragon Slayer.
- Verdict: the current resources from F43 are thousands of HP short. Needs a replay from much earlier with an end-to-end plan.

## 2026-11-22 - Web findings (baike.baidu.com EN page; matches our data: Holy Shield F43 +50, potions 250/1000, GK A 180/460/360)
- Magic Key (F46 8,3) is meant for F41 (opens every yellow door there).
- Wing to fly DOWN appears on F41 after killing ALL monsters there except the Magic Sergeants -> use on F1 -> floor 0 Lucky Gold (x2 gold).
- Snow Crystal ("Freeze Magic") appears on F35 after killing the Dragon -> F13 lava -> Sacred Sword +100 ATK (also F26 red doors).
  Dragon (1500/600/250): hint says holy sword + holy shield + Dragon Slayer needed; Dragon Slayer is on F49 after the "fake" boss.
- Wing to fly up (F45 10,2, behind red door 8,2) -> use on F43 -> F44 Sacred Shield +100 DEF, immune to magic.
- F45 merchant: +2000 HP for 1000 gold. F47 merchant: Super Mattock (all walls on a floor) 4000 gold -> F37 warehouse.
- F49 boss 8000/5000/1000 ("Zeno"/fake king), F50 true boss 5000/1580/190 (per Baike). Holy Sword F48 +50.
- tools/model.py (exact model incl. F2/F15/F32/F33/F38/F39/F40/F43 events) + tools/solve2.py (auto macro beam search from F31):
  runs, but still stalls around F34/35 (needs smarter guidance). WIP.

## NEXT SESSION (2026-11-22 end) - start here
1. Add to tools/model.py: F41 wing-down (appears when all F41 monsters except Sergeants are dead), floor 0 Lucky Gold (x2 gold),
   F45 life merchant (shop life45: +2000 HP / 1000g - check if repeatable), F47 Super Mattock (4000g, all walls on a floor),
   F35 Dragon -> Snow Crystal -> F13 lava -> Sacred Sword +100.
2. Rerun tools/search41.py (macros) from the F41 arrival backup 1121-0101_save5_F41_HP2724_A178_D122_G1015_Y5.dat (STAFF=2)
   with macros for: kill-all-F41 -> wing down -> F1 -> floor 0, Magic Key on F41, life45 purchases.
3. If still short: improve tools/solve2.py guidance (stalls at F34/35 from the F31 backup 1120-0257_save1_F31...).
No game action is pending for the user. All slots are backed up.

## Session 2026-11-22 (day) - solver steps 1-2 (no game actions; tools backup: tools_bak_20261122/)
- Exe strings (authoritative): Destructible Ball = "Enemies on all sides died!" (4 orthogonal neighbours); Super Magic Mattock =
  "All the walls fell down on this floor!"; Magic Key = all doors on the floor; Lucky Gold = x2 gold from kills; F45 merchant
  "I will increase your life 2000 points at 1000 Gold" (repeatable? unknown); F47 Super Mattock 4000 (once); F39 3 Bkeys 2000.
  Hints: "44th floor is an illusion ... impossible to get there without teleporting"; "sacred shield defends against magic";
  "Dragon needs holy sword + holy shield + Dragon Slayer and high level"; "symbol of 5 on a pair of dice seals magic - remember it
  for the boss of this area" (F48 4 Sergeants in a dice-5 square around (4,8); F49 DK/MA in dice-5 corners around gate (9,6)).
  "red key at two places in this area". Fan wiki: F44 High Guard (2 Gate-Keeper A, DEF 360) is beaten with the explosive = Ball.
- Dependency chain for the Sacred Shield: 4000g Super Mattock (F47) -> F37 warehouse (Ball, Rkey, 9 red pots, blue pot, 6Y,
  3+3 crystals) -> F45 red door (8,2) -> Wing to fly up (10,2) -> use on F43 -> F44 same square -> Ball at (9,6) -> gate (8,6)
  -> shield (6,6) +100 DEF, magic immune -> F44 upstairs (1,1) -> F45. Second red key (F49 door 11,3): F42 Dark Knight (ATK>210).
- model.py: lucky / wingup / ball R,C / smattock commands; gates open when guards die (F44; F48 = 4 Sergeants, UNVERIFIED,
  GATE48=none disables); immunity (IMMUNE=2 also blocks halving); gold x2; shops life45 (LIFE45=once|repeat), mattock47;
  past events inferred from the save (prison, staff, boss40, gk32, lucky). sim.py: gold multiplier + immunity hooks.
- solve2.py: monsters, merchants and altars are now chain targets; dominance pruning (same maps/flags -> keep Pareto resources);
  value has remaining-gold potential; GOAL front output. NEW solve3.py: staged milestones (PLAN=...).
- RESULT from F41 arrival (1121-0101_save5..., STAFF=2, FLAGS=red12,m31,m38,gifts2): no milestone reached
  (mattock47 tops out ~2950 gold with HP ~0; lucky/F41-clear stalls at 4 monsters left; Dark-Knight red key not reached).
  The beam runs out of HP/keys around F46-48. Assumed already used: F12 red key, F31 4Y+1B, F38 3Y, F2 gifts - CONFIRM WITH USER.
- Longer runs (beam 60): PLAN=f49 alone -> stalls on F48 (HP ~200, 0 keys), same as last session's verdict.
  LIFE45=repeat PLAN=life45,... -> never reaches the F45 merchant with gold+HP to spare. Logs: run_f49.log, run_life.log.
- NEXT: (a) run solve3 from an earlier backup (F31 1120-0257_save1_F31... or F35/F38) where Lucky Gold/Mattock can be planned
  with more slack; (b) improve the search itself (lookahead / bigger beam on a faster core) - beam may be the limit, not the game.
- F31 runs (1120-0257_save1_F31..., beam 40, 3 plans A mattock-first / B lucky-first / C f49): ALL stall on F40 with HP ~0-340,
  A158-166 D138-146, never passing the F40 ambush. The REAL play from the same save reached F41 with HP2724 A178 D122 G1015 Y5,
  so the search is weaker than human play (or the model is too pessimistic) -> failures do NOT prove the game is unwinnable.
  Benchmark for the next solver version: from F31 it must at least match the real F41 arrival state.
- NEW tools/check.py (backup checker): for every backup finds its parent save, predicts keys/gold/ATK/DEF exactly and HP
  bounds from the tile changes (+ known merchants/altars/gifts), flags what the model cannot explain. Report: check_report.txt.
  Result: 102/110 save pairs fully explained. HP was NEVER above the model's best case (except the F16 Magic Elixir) ->
  the model is not pessimistic; the F31 solver failure is a SEARCH weakness.
  Model fixes found: F40 ambush - you strike the Golden Knight first (model 4100 -> 4060 = real); F42 Golden Knight is
  killed by Zeno in a cutscene (no +100 gold). Open: 1120-1138 save8 F31 y+5 b+1 gold-1100 (F31 deal + 1 key for 100?),
  1120-1241 save1 F38 HP +16 (tiny), elixir formula unknown (already used).

## Session 2026-11-22 (later) - search improvement
- NEW PLAY_NOTES.md: player's own event log (merchants, altar picks, surprises). Read it when checking backups.
- Exe text confirms F31 merchant = "four keys and a blue key for 1000 Gold". Also in the exe (location unknown):
  "My store will sell as many keys as you need. They are 1000 Gold each" and hint "on this floor HP 1500, ATK 80, DEF 98,
  5 keys + 1 blue key is almost ideal".
- Real F40->F3 trip (1121-0018 -> 1121-0029): 29 fights, mostly 0-damage monsters behind yellow doors (F18 room), Zombie
  Knights (20 dmg / 30 g), then altar LIFE (+1200). solve2.py: added sweeps() macro (kill all reachable monsters with
  dmg <= ratio*gold on a floor, env SWEEP=0.6,1.2).
- NEW tools/bench.py: runs solve2 GOAL=41 from 6 points of the real route -> bench_report.txt (finds where search loses).
- MODEL FIXES (F40 boss, verified on 1121-0047 -> 0050 -> 0101): (1) boss40 from INSIDE the room (Warp Staff from (9,6)
  lands at (3,6)) did not work -> fixed; (2) upstairs to F41 appears at (1,6) after the ambush -> added; (3) ambush kills give
  gold (+700) -> added; (4) ALL 13 ambush monsters strike first incl. the Golden Knight (real cost 4100) -> earlier "GK
  first-strike" fix REVERTED (model.py + check.py). Unexplained: 1121-0050 -> 0100: -40 HP +265 gold, no map change
  (tile 0x17 appeared at F40 (6,6) after the ambush, gone at 0101).
- Real route facts: red key (F12) is spent on a door BEFORE F40; the boss room is entered with the Warp Staff
  (F31 merchant 4Y+1B -> blue key -> F39 riddle door (8,2) is BLUE -> staff 3 charges).
- solve2.py: val() now has AMB (ambush HP shortfall penalty) and access (red key / staff / blue key for the riddle) terms.
- BENCH (beam 40, GOAL=41): from F12 (2353), F40 (0018), F3 (0029), F40 (0047) the solver now reaches F41 with about
  HP 2400-2950 A178 D166 G700-850 vs real HP 2724 A178 D122 G1015 -> matches/beats the human (+44 DEF).
  From F35 (2307) and F31 (0257) it still fails (arrives at F40 without staff or with too little HP).
- solve3.py: new stages access40 (staff), boss40, f41. From F35/F31 still failing at depth 40; deeper runs (depth 80-120) started.

## NEXT SESSION (2026-11-23) - start here
- Player went to sleep. No game action pending. Open question for the player is in PLAY_NOTES.md (F40 -40 HP / +265 gold).
- Deeper runs were left running overnight; check their results first:
  bench_report.txt (lines tagged W[AMB=1] ... beam 60 depth 120, points 0 = F31, 1 = F35),
  s3_35_40_d80.log and s3_35_80_d80.log (solve3 PLAN=access40,boss40,f41 from F35, depth 80; look for "STAGE").
- Goal: from F35 and F31 the solver must reach F41 at least as well as the real play (HP 2724 A178 D122 G1015).
  If still failing: seed the search with the real route's waypoints (F35 -> F12 -> F40 saves), or add a stage
  "m31" (buy the F31 4Y+1B deal) before access40, and keep HP high (altar LIFE) rather than DEF before the ambush.

## 2026-11-28
- Player answer: after the F40 ambush a FAIRY appears at F40 (6,6) (tile 0x17, talk event) + lots of loot in the hall.
  Model the fairy as a no-cost talk event; the -40 HP / +265 gold between 1121-0050 and 0100 is still small/unexplained (not important).
- solve3.py: NEW waypoint stages `wp:SAVE.dat` (imitate the real route: tiles changed START->SAVE must change; WPTH=0.9,
  cosmetic floor tiles 06/09 and the F2 thief 0x15 ignored; prints missing tiles per depth).
- solve2.py fixes: (1) F15 Octopus special 'fly 15;event 8,6;octo;go 5,6' (chains never valued the hidden Mattock);
  (2) F39 riddle approach 'open 10,4;kill 10,2' before Bdoor (8,2); (3) F38 shield trap removed from chain EVENTS (solver
  walked in with no exit); (4) after buying m31, keep 1 Bkey for the F39 riddle until the staff (KEEPB=0 disables).
- BENCH PASSED from F35 (1120-2307, FLAGS=gifts2, PLAN=wp:2350,wp:0018,wp:0029,access40,boss40,f41, beam 40 depth 40):
  F42 with HP2614 A188 D168 G592 Y11 (real F41: HP2724 A178 D122 G1015 Y5). Route: wp35.txt. Ambush survived with 46 HP (tight).
  Some beam states reached F46 (HP5788 A184 D219). Next: same from F31 (wp31.log), then plan 41-50.
- MODEL BUG FIXED: F32 gate (9,2) never opened after the Gate-Keepers B (10,1),(10,3) died -> GATES[32] added; solve2 has a
  'kill both gate guards' special (loot behind gates is invisible to chains). GK B needs ATK > ~100 (A80 can't hurt them).
- BENCH PASSED from F31 (1120-0257): F41 HP2808 A186 D166 G715 Y10 staff1 (real: HP2724 A178 D122 G1015 Y5 staff2).
  PLAN=wp:1923,wp:2221,wp:2307,wp:2350,wp:0018,wp:0029,access40,boss40,f41 (beam 40 depth 40, ~9 min). Route: wp31.txt.
- Step 2 started: same + mattock47,f37,wing,shield,lucky,dk,f49 -> full31.log / full31.txt.
- full31.log (PLAN ...f41,mattock47,...): mattock47 FAILED - best ~F48 A203 D228, gold <1500 when HP hits 0.
- full31b.log (...f41,lucky,mattock47,...): LUCKY DONE (F41 cleared, wing down, x2 gold): HP929 A201 D242 G735 Y3 B1 top47;
  mattock47 FAILED again (F48, HP ~0, G<1000). F41-49 monster gold = 6483 (x2 = ~13000) -> HP, not gold supply, is the limit.
- KEY UNKNOWN NOW: is the F45 life merchant (+2000 HP / 1000g) repeatable? Testing LIFE45=repeat -> full31c.log.
- full31c.log (LIFE45=repeat): IDENTICAL to full31b - the solver never even reaches the F45 merchant (3,9) with 1000 gold.
  The merchant pocket needs Ydoor (5,11) or the monster at (4,11) first; chains only path to a merchant when gold >= price
  at that moment -> the search never "prepares" the path. So repeatability is NOT yet the deciding question.
- NEXT: (1) special 'open path to F45 merchant' macro (and same for F47 mattock merchant (2,5)); (2) rerun from the
  lucky-stage state (save the stage seeds to a pickle so the 20-min F31->F41 part is not recomputed each time).
- solve2: PREP moves (open the way to merchants life45/mattock47 before having the gold, W prep=400); solve3: SAVEAT=stage
  SAVEFILE=x.pkl saves stage seeds, LOAD=x.pkl resumes (seeds_f41.pkl = F41 seeds from the F31 run, ~20 min saved).
- full31d (prep + LIFE45=repeat): unchanged, mattock47 fails at F48 with HP ~0.
- ECONOMICS at the lucky state (A201 D242, x2 gold): SlimeLord 68 HP/160g, Vbat 148/200, MagB 256/160, MagA 276/180 (+magic
  tolls), Sergeant 416/200; Dark Knights (x11, 240g each) need ATK>210. If life45 is REPEATABLE (1000g -> 2000HP) most
  F41+ fights are HP-positive -> mattock reachable on paper; if ONCE, very tight. => life45 repeatability is the key unknown.
- No backup can test it cheaply: F45 merchant (3,9) needs Ydoors (2,6),(6,6),(5,11) + SlimeLord (4,11); 1121-1818 F45 has 0 keys,
  1122-0035 F47 dies to magic on the way. Web search (EN + CN) found nothing.
- User idea (2026-11-28): solver wastes HP walking past toll monsters repeatedly. CONFIRMED: lucky-stage route lost
  3700 HP to magic hits + 1814 to halving (crossed F42 (8,10) twice). NEW tools/polish.py = local search over macro order
  (move/swap/delete/split/insert pre-kill of Magician/Sergeant), exact sim, incremental re-sim; OBJ=hpg.
  full31d -> full31d_polished.txt: tolls 3700->2500, halving 1814->859, end HP929 G735 -> HP811 G1235 (11 moves, 6 pre-kills).
- solve2: toll-source kill bonus (W tollA=400, tollB=200, tollS=0.15*HP). Rerun from seeds_f41.pkl -> full41e.log.
- full41e (toll bonus): no change (mattock47 fails). UPPER BOUND from polished lucky state (HP811 A201 D242 G1235 Y3 B1):
  door-free reachable = 1480 gold for ~2100 HP (excl. tolls) -> 4000g mattock is KEY-limited (74 Ydoors vs 14 Ykeys on maps),
  not HP-limited. Potions left 7850 HP are all behind doors.
- Trying route WITHOUT the Super Mattock: lucky -> dk (F42 Dark Knight red key, needs ATK>210) -> F45 red door (8,2) -> Wing up
  -> F43 -> F44 shield -> f49  (full41f.log). Open issue: F49 red door (11,3) then needs a 2nd red key (F37 warehouse)
  unless the Magic Key also opens red doors ("all doors on this floor").
- dk route FAILED: Dark Knight (180/430/210) needs far more than ATK 211 (at A211 the fight is ~32000 HP; ~A240+ needed).
- MAGIC KEY never used by the solver! F41 has 19 Ydoors; F46 Magic Key (8,3) opens all doors on a floor (meant for F41).
  New stages mkey (get it) / mk41 (use it on F41) -> PLAN=mkey,mk41,lucky,mattock47,... (full41g.log).
- full41g (mkey,mk41,lucky,...): Magic Key obtained (F46, top48) and used on F41, but HP drops to ~17-176 on the way;
  lucky then FAILS (F41 9 monsters left). Every late order tried from the F41 seeds (HP2808 A186 D166 G715 Y10) runs dry.
- HYPOTHESIS for next session: the waypoints force the HUMAN F31-F40 spending pattern (made without endgame knowledge:
  ATK/DEF altar buys, keys on F31-40 side rooms). Next: keep only early waypoints (F35/F12), make the F41 objective
  "keys + gold + HP" (not DEF), polish (tools/polish.py) the whole route, then retry mkey -> mk41 -> lucky -> mattock47.

## DECISION PLAN (agreed 2026-11-28) - when to abandon the F31 start
STOP the F31 start and move earlier when EITHER:
 (1) after Test 2 the best F41 state from F31 is below the Test-1 target by more than ~1000 gold or 2 keys (after polishing), or
 (2) 3 more solver experiments from F31 (~1 session) don't close the gap.
 EXCEPTION: if Test 1 finds no win even from a generous F41 (HP~6000, Y20, B3, G3000) -> the late-game model/search is the
 problem; fix that first, a restart would not help.
Test 1: late game F41->F49 from SYNTHETIC F41 states (raise keys/gold/HP stepwise) -> minimal winning F41 "target".
Test 2: F31 start with only early waypoints (F35, F12), F41 objective = keys+gold first, polish.py on the whole route.
Restart order if stopped: F20/F12 backup first (model missing events: hidden walls, F16 Elixir, F19 Cross, F14 red key pocket,
early merchants; validate with check.py), floor 1 only if the F12 start also fails Test 2.
- TEST 1 RESULT (2026-11-28): from synthetic F41 = real F41 seed (HP2808 A186 D166 G715 Y10 B0 staff1) +L1 (+2000HP +10Y +2B
  +1500g) the solver completes mkey,mk41,lucky,mattock47,f37,wing,shield,f49 (LIFE45=once): shield at HP650 A243 D381 (tight);
  L2 (+4000/+20Y/+3B/+3000g) -> HP9919 D380 at the shield; L3 easily. => late game IS winnable by the model up to F49.
  Not modelled yet beyond F49 arrival: F49 red door (11,3), F49/F50 bosses, Dragon/Snow Crystal/Sacred Sword.
  Logs t1_L1..L3.log. Running variants K (+10Y+2B only), GH (+2000HP+1500g only), H (half of L1) -> t1_K/GH/H.log.
- Variants ALL WIN to F49 (LIFE45=once): K (+10Y+2B only) shield HP691 D374; GH (+2000HP+1500g only) HP3696 D364;
  H (+1000HP+5Y+1B+750g) HP1910 D348. Target is small. Running Q (+500HP+2Y+400g) and Z (no boost, same plan) -> t1_Q/Z.log.
- Q (+500HP+2Y+400g) FAILS at mattock47; Z (no boost) fails at lucky. TARGET F41 ~= HP3800 A186 D166 G1465 Y15 B1 staff1
  (or keys-heavy: Y20 B2 at HP2800 G715). Real F41 was HP2724 G1015 Y5.
- TEST 2 running: t2a (waypoints up to F35) / t2b (up to F12), W y=400 b=1000 g=1.0 d=25, seeds saved seeds_t2a/b.pkl.
- TEST 2: t2a (waypoints to F35) F41 HP2548 A186 D162 G747 Y16 B0 staff1; t2b (to F12) HP2420 G712 Y16. +6 Ykeys vs before,
  still below target on HP/gold/B. Decisive check running: late game from seeds_t2a/b.pkl -> t2a_late.log / t2b_late.log.
- *** FIRST FULL ROUTE F31 -> F49 *** t2b (waypoints to F12, then free; W y=400 b=1000 g=1.0 d=25) + late plan
  mkey,mk41,lucky,mattock47,f37,wing,shield,f49 (LIFE45=once): F49 arrival HP1873 A218 D348 G1637 Y2 (Sacred Shield, magic
  immune, Lucky Gold). Route t2b_late.txt. t2a (waypoints to F35 only) failed at mattock47. F31 start is KEPT (stop rule not hit).
  Not modelled yet: F49 red door (11,3), F49 boss, Dragon/Snow Crystal/Sacred Sword, F50 boss.

## 2026-11-29 - endgame facts (exe strings) + red key for F49
- F49 map: stairs (11,1) -> RED door (11,3) mandatory -> row 11 -> (10,6) between Magician A (10,5),(10,7) -> gate (9,6)
  -> (8,6) between Dark Knights (8,5),(8,7) -> gate (7,6) -> event (6,6) = Zeno ("as promised, I'll fight with you man to man").
  Dice-5 = the 4 corners DK/MA around gate (9,6). F50 is a sealed 3x3 room ("you cannot go up to the 50th floor").
- Story (exe): thief = Zeno; after the F49 fight he reveals himself, wants the Sacred Sword 'Weaponer'; final fight; then score
  ("Judging by your vital power, offensive power, defensive power, and number of keys ... points", rank SWORD EMPEROR).
  Exe table: "Zeno" 8000/5000/1000, Great Magic Master 4500/560/310, Dragon 1500/600/250 (Dragon Slayer doubles ATK vs Dragon).
  Without the shield Magicians hit 8800/4400 somewhere (F49 boss phase?) - shield/dice-5 needed.
- Red keys: F12 red merchant (800g) is ALREADY used by the t2b route (F31-F41), F37 warehouse key -> F45 red door.
  => F49 red door needs the F42 Dark Knight key. After the Sacred Shield (D348) the DK costs only 1804 HP at A218 (738 at A228).
- New solve3 stage r49 (F49 red door 11,3 opened). Run: t2b late + shield,dk,r49 -> t2b_r49.log (seeds after shield:
  seeds_t2b_shield.pkl). Polisher on t2b_late.txt (OBJ=hpg, from F31) -> polish_t2b.log / t2b_late_polished.txt.
- RESULT t2b_r49 (2026-11-29): F31 -> F49 PAST THE RED DOOR. After the shield: fly F42, kill Dark Knight (4,6) -1066 at A223
  D348, red key (2,6), fly F49, open (11,3), kill Magician A (10,5). End HP840 A223 D348 G597 Y5 (alt: HP699 G2217 Y1).
  157 macros, replay verified. Route t2b_r49.txt. Model stops here: F49 gates (9,6)/(7,6) + Zeno event unknown.
- Polisher OBJ=hpg on t2b_late: prekills raised F49 arrival HP1873->2144; later rounds traded HP for gold (G3767 HP463)
  because hpg weighs gold x2 - stopped. Needs an objective that prefers HP / min-HP margin. File t2b_late_polished.txt.
- POLISHED (OBJ=hp, new in polish.py): t2b_r49 -> t2b_r49_polished.txt: F49 past red door HP2489 A223 D348 G421 Y7
  (was HP840 Y5). Uses F32 altar life (-1580g, +1300HP) at the end. Min HP along the route 12 (F34 Soldier (10,9)).
- NEW tools/plan.py ROUTE.txt OUT.md: route log -> numbered play plan with 🛑 saves (every 12 steps at floor changes, before
  traps/forced fights/halving/steps that leave HP<100). PLAN_F31_to_F49.md = 504 steps, 37 saves (slots 1-8 rotating).
- F45 merchant repeatability test SKIPPED (no save can reach him without edits); plan assumes once.
- 2026-11-29 REAL PLAY started from slot 1 (= F31 start). Slot 1 save after F32 forced Golden Knight: HP1218 (model said 1286)
  -> FIX model.py: the F32 forced Golden Knight STRIKES FIRST (fcost first=True, -272). Old polished route then died at F34
  Soldier (10,9). polish.py: REPAIR mode (failing route -> accept moves that survive further, progress = commands done),
  always writes OUT. Repaired route from the real save 1129-0330_save1_F32...: r32_polished.txt, F49 past red door HP2455
  A223 D348 G421 Y7, min HP 20. PLAN_F31_to_F49.md regenerated from it (501 steps).
- Closure free kills (0-damage monsters, e.g. Rocks at ATK>68) were SILENT in plans -> now logged as 'FREE ... anytime' steps. Real slot1 F31 HP532 G235 = plan minus 140g of 5 Rocks (F14 5,6 / F16 6,3 / F18 5,3,5,1 / F19 6,7). Plan regenerated from 1129-0341 save (r31b.txt).

## SESSION END 2026-11-29 ~04:15 - RESUME HERE
- REAL PLAY in progress, ALWAYS save in slot 1 (backup.py after each save). Current: slot 1 = 1129-0411_save1_F34_HP248_A140_D86_G297_Y0
  (F34 at (10,3), right after killing Ghost Soldier (9,3)). Every save so far matched the model exactly (after the 2 fixes).
- Current route file: r34b.txt (from that save; first macro "kill 11,2 ; go 11,1"); replay -> F49 past red door HP2455 A223 D348 Y7.
  Regenerate plan: STARTNOTE=... python -I tools/plan.py r34b.txt PLAN_F31_to_F49.md
- NEXT for the user: F34 kill Soldier (11,2) -> HP20, blue potion (11,1) -> HP820 G342; save. Then F32 Gate-Keeper B (10,1),(10,3)
  -> gate (9,2) should open (UNVERIFIED model assumption GATES[32]) -> Bkey (8,4) + 4 Ykeys (7,1..4); save.
- How to continue each step: after "saved", run backup.py + tsw.py stats 1, rebuild the route from the save (drop finished macros,
  or the remaining part of a half-done macro), replay with polish.py ... 0 rounds (REPAIR if it fails), give the user ~10 steps in chat
  (user prefers chat chunks, not the file; always state key counts before AND after doors).
- Fixes this session: F32 forced Golden Knight strikes first; closure free kills now logged ("FREE ... anytime"); plan.py labels
  off-floor free pickups "on F.. (free, no fight, anytime)". TODO: plan.py should describe shops in words (red12 = F12 red key 800g,
  m38, m31, sell28 = sell Ykeys 100g).

## 2026-11-30
- Slot 1 save 1130-0038_save1_F32_HP256_A140_D86_G542_Y4 (B1) = model exactly. GATES[32] VERIFIED (gate 9,2 opens after both GK B die).
- Next: PLAN_F31_to_F49.md steps 11-23 (F18 two side rooms) -> HP456 A142 D88 G632 Y4 B0.
- plan.py BUG: 'FREE ... anytime' steps are printed at floor arrival even if physically unreachable yet (F36 Swordsman 11,9
  listed before the right-column fights). TODO: print them after the step that makes them reachable. Tell user order manually.

## SESSION END 2026-11-30 ~02:00 - RESUME HERE
- REAL PLAY: every slot-1 save this session matched the model exactly. Last verified save: 1130-0158_save1_F38_HP1552_A170_D146_G1157_Y10
  (after PLAN step 162, Warp Staff 2 uses). Steps 163-186 were GIVEN to the user (F33 sweep, F32 altar life 1340g, F34 top row,
  F39 Ghost 7,11 + red crystal 6,11) -> expected HP2954 A174 D150 G152 Y10. Check with backup.py + tsw.py stats 1 which is done.
- NEXT: steps 187-192 (F32 Ydoor 3,5 area, F38 shop m38, F40 warp -> 3,6), SAVE, then 193 boss ambush (-2790 -> HP164).
- Method used this session: before each chunk run tsw.py grid 1 FLOOR and give explicit paths; reorder FREE/off-path items
  (plan.py puts them too early, e.g. F36 Swordsman 11,9, F38 Ykey 2,6, F39 red potion 11,9).

## 2026-11-30 (evening) - real play continues
- Saves matched the model exactly through 1130-0223 (F42, after both SlimeLords). F40 ambush cost exactly 2790 (no extra -40); fairy gave user "place 5 in the fairy hall of fame".
- User took ALL 6 F42 top-right keys (1130-0232_save1_F42_HP1172..._Y18 B1). Route r42b.txt (r34b minus the later 'go 2,9/1,11/2,11', 'fly 42 ; kill 8,11'):
  F49 past red door HP2755 (was 2455). Taking F43 Ykey (8,10) early (r42c) is WORSE (2483) - keep it for later.
- Replay cmd: STAFF=0 FLAGS=red12,m38,gifts2,boss40,gk32 LIFE45=once OUT=x.txt python -I tools/polish.py SAVE.dat ROUTE.txt 31 0
- NEXT given: F43 macro (blue door 4,1, Ydoor 8,1, up to F45->F46, fly back 43 (10,1), SlimeLords, potions, shield 4,9) -> expect HP2154 A186 D212 G972 Y12 B0.

## SESSION END 2026-11-30 ~02:50 - RESUME HERE
- Last verified slot-1 save: 1130-0239_save1_F43_HP4154_A186_D212_G972_Y13 (B0, shield taken, F43 Ykey 8,10 + blue potions 10,4/9,4 taken).
  Highest floor = 45 (user did NOT go up F45->F46 earlier; route fixed with 'fly 45 ; up').
- CURRENT ROUTE: r43p.txt (polished OBJ=hp, 3 rounds) -> F49 past red door HP2955 A223 D348 G421 Y7 (best so far).
  Replay: STAFF=0 FLAGS=red12,m38,gifts2,boss40,gk32 LIFE45=once OUT=x.txt python -I tools/polish.py SAVE.dat ROUTE.txt 31 0
  New tools/why.py SAVE ROUTE (same env) = prints the exact Dead reason of a failing route.
- GIVEN to user (maybe not done yet - check with backup.py + tsw.py stats 1): gold run of 11 FREE kills
  (F31 3,11 9,2; F32 4,1; F33 7,6 10,1; F36 11,3 1,3; F38 11,9; F39 9,3 5,11; F40 10,9 -> G1427), then fly 45, up, F46 Ydoors
  3,11 5,11 8,11 (-100 at 9,11), up to F47 -> expect HP~3954 G1427 Y10. Next macros after that: F31 Knight 10,4 + Ydoor 9,4 + blue
  crystal 8,4, F31 shop m31 (1000g -> 4Y+1B), then F47 (see r43p.txt).
- User style: always grabs obviously free loot (keys/potions) even if plan says leave it -> re-plan from the save rather than argue
  unless the model shows a real loss.

## 2026-11-30 10:16 - gold run done, exact match
- Saved 1130-1016_save1_F47_HP3954_A186_D212_G1427_Y10 (matches model). Remaining route = r47.txt (r43p minus first macro; note
  polish.py/why.py skip the first 2 lines of a route file = header). Replay -> F49 HP2955 A223 D348 G421 Y7 unchanged.
- GIVEN next: F31 Knight 10,4 + Ydoor 9,4 + crystal 8,4, shop m31; F47 (11,7)->(9,1) MagA, up F48; F47 6,2/8,4 area; F42 left
  column (6,1), bats 8,3 10,1 -> expect F42 (11,3) HP3856 A196 D226 G682 Y14 B1. Then F46 sweep (r47 macro 8+).

## 2026-11-30 ~10:40 - NEW MECHANIC: Magicians retreat
- Slot 2 (1130-1034_save2_F47_HP1794...) : Magician A (9,1) attacked from (10,1) stepped straight back each time up col 1
  to (2,1) (blocked by stairs) -> 8x200 magic + 492 fight. Model said 692 total; real 2092.
- Rule now in tools/sim.py (fight -> retreat): Magician A/B, when attacked, moves one square straight away from you if that
  square is plain floor (0x06); you follow and take the toll again; fight only when blocked. Sideways escape not used
  ((2,2) was open). Sim picks the attack side by trying all. Reproduces slot 2 exactly. Backup: tools/sim.py.bak1130.
- Old route r43p/r47 kills 17 Magicians -> must be re-planned. tools/trace.py SAVE ROUTE [n] = full per-macro log.
- Slot 1 still = 1130-1016 F47 HP3954 (pre-chunk). User suggests killing F47 Magician B (11,5) early.
- RE-PLAN (retreat rule): solve3 from slot 2 (PLAN=mkey,mk41,lucky,mattock47,f37,wing,shield,dk,r49, beam 40 depth 40) ->
  s3_slot2.txt; + 'fly 32 ; altar life' at end = r_s2.txt -> F49 past red door HP2915 A270 D360 G469. Polish found nothing.
  Min HP 155 (F42 magic hit (5,9), trace line 302 in r_s2_trace.txt). From slot 1 the same search FAILED at mattock47.
- GIVEN: r_s2 macros 0-5 (up/fly47 items 6,2 8,4 7,5 7,6 8,6; F42 left column; F46 bottom sweep + MagB (9,4)->(9,3) + Magic
  Key (8,3); F31 shop m31) -> expect F31 HP1596 A196 D226 G5 Y17 B1. Next: macro 6 'fly 41 ; magickey'.
- 11:03 slot 1 = 1130-1103_save1_F31_HP1796_A196_D226_G1005_Y13 (B0). m31 was ALREADY bought (in the 1034 chunk) -> FLAGS must
  include m31. F46 Magician B (9,4) did NOT retreat -> sim: only Magician A (0x97) retreats. User trick: fly away and back
  to F46 to arrive at the bottom stairs (skips the (10,10) hit). model.py now infers magickey=1 (F46 8,3 taken, F41 doors shut).
  Re-plan running: s3_31a/b (beam 40/60, FLAGS +m31).
- NEW ROUTE r31p.txt (solve3 beam 40 from 1130-1103 + altar life + polish OBJ=hp): F49 past red door HP2990 A268 D348 G627 Y1.
  Tight spots: F41 SlimeLord (7,8) -> HP31, F41 Magician A (2,2) kill -> HP23 (macro 13). Trace: r31p_trace.txt.
- GIVEN: macros 0-4 (F42 bottom-right keys via (5,9),(6,10) hits + halving (8,10) twice; F41 Magic Key, Bdoor 6,7, SlimeLord
  7,8, RedP 9,9, Vbat 7,10, BlueP 11,11) -> expect F41 (11,11) HP1117 A196 D226 G1095 Y18 B0.
- 11:35 slot 1 = 1130-1135_save1_F41_HP1122_A196_D231_G1095_Y21 (user took F41 10,8 10,9 11,9 Ykeys + 11,8 crystal early).
  D231 made 4 Knights FREE -> closure killed them before Lucky Gold (x1 gold) -> mattock47 short of gold. FIX: env LATEFREE=1
  (solve2.closure skips free kills while Lucky Gold is still on F0). ALWAYS run with LATEFREE=1 now.
- ROUTE r41q.txt (from 1135, LATEFREE=1, polished OBJ=hp): F49 past red door HP3048 A268 D348 G627 Y1. Trace r41q_trace.txt.
- GIVEN: macros 0-10 (rest of F41 incl. MagA (2,2)->(2,1) -> HP83, Lucky Gold) -> expect F1 HP83 A201 D231 G1535 Y24 B1.
  Next: free Knights F36 (5,1),(1,9), F38 (10,10), F39 (9,7) at x2 gold, then macro 11.
- 12:54 slot 1 = 1130-1254_save1_F41_HP983_A201_D231_G1535_Y24 B1. F41 cleared except Sergeants -> NO wing given (model wrong).
  F41 Magician A (2,2) did NOT retreat -> sim retreat now only on F47. Wing to fly down (0x2d) is on no map = event item.
  Exe hint: "The 41st floor is perfectly symmetrical, and therefore," (truncated). Chinese guides (ximalaya/tieba): kill the LEFT
  red magician on F41, then touch the SAME spot on the right side (mirror of (2,2) = hidden wall (2,10)) -> the
  "fly down one floor" item appears. GIVEN as a test: bump (2,10) from (2,9) and from (2,11). Wing up (0x2c) = F45 (10,2).
- 13:04 slot 2 = 1130-1304_save2_F41_HP685_A201_D231_G1625_Y24 B1: CONFIRMED wing event: touching (2,10) after killing MagA
  (2,2) -> a red Magician A appeared (user killed it, -298-? HP), then walls (6,5),(6,6),(6,7) closed, (7,5),(7,7) opened,
  Wing to fly down (0x2d) appeared at (5,6) - only reachable via (4,6) (Sergeant halving), from the F41 downstairs side
  (fly to F41 from above -> arrive next to (1,6)). model.py: wing = pick 0x2d (F41-cleared auto grant removed).
  Re-plan running: s3_w40 / s3_w60 (PLAN=lucky,...,r49, LATEFREE=1).
- solve2: new macro 'fly 40;fly 41;go 5,6' (wing). ROUTE rw40p.txt (solve3 beam 40 from 1130-1304 + altar + polish):
  F49 past red door HP2576 A268 D348 G151. Min HP 171 right after the wing. Trace rw40p_trace.txt.
- GIVEN: macros 0-4 (wing via F40->F41 arrive (2,6), halved 685->342->171, F32 altar LIFE 1580g -> 1471, Lucky Gold, free
  Knights F36 1,9 5,1 F38 10,10 F39 9,7, F38 bottom row + GK B 10,3 10,1, F36 door 2,6 Ghost 5,6 Knight 7,6 slimes)
  -> expect HP1471 A201 D231 G1431 Y21 B1. Next: macro 5 F46 (Vbat 4,9, Ydoor 4,3, MagB 4,2).
- 13:40 slot 1 = 1130-1340_save1_F39_HP1471_A201_D231_G1431_Y21 B1 altar13 - EXACT match (wing, altar, Lucky Gold, free kills).
- GIVEN: rw40p macros 5-28 (F46 Vbat 4,9 / Ydoor 4,3 / MagB 4,2 / crystal 3,1 / pot 2,1 / SlimeLord 6,10; F47 SlimeLord 9,8;
  F34 Knight 8,9 + Swordsman 4,7; F43 Vbat 9,2; F28 sell 18 Ykeys) -> expect F28 HP867 A206 D231 G3991 Y0 B1.
  Next: F48 Vbat 5,11, F47 Bdoor 1,3 + Super Mattock (4000g), F37 smattock.
- 13:55 slot 1 = 1130-1355_save1_F28_HP867_A206_D231_G3991_Y0 B1 - EXACT match.
- GIVEN: rw40p macros 29-37 (F48 Vbat 5,11; F47 Bdoor 1,3 + Super Mattock 4000g; F37 smattock + all items; F47 Ydoor 7,11,
  Vbat 6,11, Ykey 6,8, Ydoor 4,8, SlimeLord 3,9, items 3,11 2,11 1,11, MagB 5,9; F28 sell 3) -> expect HP1950 A218 D248 G731 Y4 R1.
  Next: macro 38+ F45 (2,6)/(6,6) double-magic -300 hits, life45, wing up, F44 ball + shield.
- 14:07 slot 1 = 1130-1407_save1_F28_HP2150_A218_D248_G731_Y4 R1: +200 vs model because F47 Magician A (2,8) moved to (1,8)
  on its own while user was nearby (F47 Magician A seem to back off on approach). model.py infers ball=1 from save.
  Route r45p.txt (rw40p from macro 38) -> F49 past red door HP2776.
- User asked: kill F48 MagB (7,10) instead of Vbat (5,11)? Simulated: 2559 vs 2576 - Bat still needed later, shield makes MagB 44.
- GIVEN: r45p macros 0-6 (F45 corridor, MagA 8,10, life45, potion 11,11, red door 8,2 wing up, F43 wingup, F44 ball + shield)
  -> expect F44 (5,6) HP3782 A218 D348 G91 Y0 R0 (+500 if (6,5)/(6,7) potions taken).
- 14:13 slot 1 = 1130-1413_save1_F44_HP4282_A218_D348_G491_Y0 (shield taken; +400g from Ball-killed Gate-Keepers, +500 potions).
  model.py infers immune from save (F44 6,6 taken). Route r44p.txt (6 macros) -> F49 past red door + altar = HP3276 A268 D348.
  UNVERIFIED: shield blocks Sergeant halving (IMMUNE=2). With IMMUNE=1 r44p FAILS at F48 Sergeant (5,7).
- GIVEN: test halving at F48 (4,9) with the shield (save in slot 2 first), then macros 0-1 (F48 SlimeLord 5,3, Vbat 7,1,
  MagB 9,1, up to F49; F48 4 Sergeants -> gate 8,8) -> expect HP3788 A218 D348 G1631.
- 14:17 slot 1 = 1130-1417_save1_F48_HP3788_A218_D348_G1631 (slot 2 = 1415 before F48). CONFIRMED: shield blocks halving AND
  magic. F48 gate (8,8) did NOT open after the 4 Sergeants -> GATE48 guess wrong (use GATE48=none until known).
  Without the sword: F49 past red door + altar = HP3212 (DK -1804 at A218). WITH sword (+50?) first, DK costs only 246!
- GIVEN test: kill F48 Magician B (7,10) (-44, in route anyway) and see if gate (8,8) opens.
- 14:22 slot 1 = 1130-1422_save1_F48_HP3744_A218_D348_G1791_Y0: killing F48 MagB (7,10) did NOT open gate (8,8) either.
  F48 (10,8) item = 0x36 = HOLY SWORD (exe: Iron 33, Silver 34, Knight 35, Holy 36, Sacred 37). Old-man hint (exe):
  "There is never a gate without a Gate-Keeper... So," -> hypothesis GATE48=mag: keepers = Magicians (7,4)+(7,10).
  FLAGS must now include life45 (bought). model: GATE48=mag|dk options; solve3 stage sword48.
- PLAN rswC.txt (GATE48=mag): F12 Ykey (1000g, merchant 1,11), F48 Ydoor 6,4 + MagB 7,4 (gate test) + crystal 8,3 + pot 8,5,
  sword 10,8, F45 MagB 3,5 MagA 5,5, F42 4,9 6,11 4,11 Sergeants 8,9 8,11, F43 MagB 7,9, F42 DK 4,6 (cheap with sword) + Rkey,
  F49 red door + MagA 10,5 10,7, altar life -> HP4766 A273 D348. Without sword: HP3212.
- GIVEN: macros 0-3 (key, gate test, sword) -> expect F48 (10,8) HP3950 A273(if +50) D348 G951.
- 14:36 slot 1 = 1130-1436_save1_F48_HP3950_A223_D348_G951_Y0. Gate (8,8) did NOT open after MagB (7,4); user also tested
  F48 Dark Knight (10,4) (reloaded) - no. Remaining F48 unknowns behind BLUE door (4,2): Magician A (3,2), old man (2,3),
  EVENT tile 07 at (1,1), blue potion (1,2). Hypothesis: (1,1) event spawns the gate keepers.
- ENDGAME: at A223 Dragon (DEF 250) and Great Magic Master (DEF 310) CANNOT be hit -> the F48 Holy Sword is essential.
- GIVEN: gold run F45 MagB 3,5 MagA 5,5; F42 MagB 4,9 6,11 MagA 4,11 Sergeants 8,9 8,11 -> G2191; F39 m39 (3 Bkeys 2000);
  F48 Bdoor 4,2, MagA 3,2, BlueP 1,2, talk old man 2,3, save slot 2, step on (1,1) -> expect HP4488 G371 B2 before (1,1).
- 14:43 CONFIRMED F48: talking to old man (2,3): "symbol of five on dice has the power of opening sealed doors". Stepping on
  event (1,1) spawned a Magic Sergeant (0x5d) at (1,1); killing it OPENED gate (8,8). Holy Sword (10,8) = +50 ATK.
  slot 1 = 1130-1446_save1_F48_HP4386_A273_D348_G571_Y0 B2.
- At A273: Dark Knight 164, Dragon 16380 (needs Dragon Slayer), Great Magic Master still CANNOT be hit (DEF 310).
- GIVEN: F43 MagB 7,9; F42 DK 4,6 + Rkey 2,6; F49 red door 11,3 + MagA 10,5 10,7 -> expect HP4136 G1331 B2 R0;
  then report whether F49 gate (9,6) opens (dice-5: MagA 10,5 10,7 + DK 8,5 8,7 around gate 9,6).
- 15:00 slot 1 = 1130-1500_save1_F49_HP4136_A273_D348_G1331_Y0 B2: F49 red door, MagA 10,5 10,7 killed -> gate (9,6) OPENED.
  ** F49 PAST THE RED DOOR - real play reached the model's goal with HP4136 (model said 3276 w/o sword). **
- Remaining world (scan): cheap kills worth ~5584 gold (x2) mostly F43/45/46/47 Magicians + Dark Knights (164 each at A273),
  Great Magic Master is at F25 (6,6) (4500/560/310, cannot hit at A273), Sacred Sword 0x37 at F13 (5,6) in lava,
  no Dragon / Dragon Slayer / Snow Crystal on any map (event-spawned). Zeno (event 6,6 F49) stats in exe 8000/5000/1000.
- GIVEN: F49 kill DK 8,5 8,7 (164 each) -> gate 7,6; save slot 1; save slot 2 copy; then step on (6,6) as a TEST, use Orb of
  Hero on Zeno if possible, report stats/what happens.
- 15:09 Zeno F49: killed the 4 orthogonal clones -> Zeno /10 (800/500/100) -> killed. Two variants: slot2 (also killed
  diagonal clones) HP2384 G4411; slot3 HP2792 G3611 -> chose slot 2 (gold). Then F49 loot (9 crystals, blue potions, Rkey,
  Dragon Slayer 0x2e, fairy at 2,6): slot 1 = 1130-1513_save1_F49_HP5384_A288_D363_G4411_Y0 R1 B2.
- Endgame map facts: F35 Dragon = 3x3 tiles 0x73-0x7b at rows 5-7 cols 5-7, fight from (8,6) (reach from F35 bottom stairs
  11,6). Dragon w/ Slayer (ATK x2): ~5 hits, ~948 HP, +1600g -> Snow Crystal. F13 Sacred Sword (5,6) behind Ydoor (10,6) + lava.
  F25 Great Magic Master (6,6) 4500/560/310 behind RED door (10,6) + event (9,6); beating it -> 'gate of time and space'.
  F23 event (1,2). Chinese guides (different version) say true boss on F50 is reached after F25 boss; not verified for TSW.
- GIVEN: Dragon test (save slot 2 first, Orb of Hero forecast, fight from 8,6).
- 16:17 Dragon killed (Slayer works: -948 exact; Orb forecast IGNORES the Slayer). Drops: Snow Crystal (inv bit 16) + 3 blue pots.
  slot 1 = 1130-1617_save1_F35_HP6836_A288_D363_G6011_Y0 R1 B2.
- Remaining: cheap kills 5104 gold (x2) for 1604 HP; potions F48 (blue+3 red), F46/F20/F3 red; crystals F45 2R 2B, F48 1B, F20.
  Altar prices next 1840/2120/2420/2740. Rough GMM math (if Sacred Sword +100 -> A~400, D~380): ~49 GMM hits x (560-D);
  each LIFE altar (+1400..1700) beats DEF (+20 -> ~-980) and ATK -> plan: altars on LIFE, unless the Orb shows otherwise.
- GIVEN: F33 Bdoor (11,4) -> Ykey (10,5) (+ free Soldier 9,6, Slime Man 10,7); F13 Ydoor (10,6), use Snow Crystal, Sacred Sword
  (5,6); then on F25 use Orb of Hero on the Great Magic Master and report the forecast (don't fight).
- 16:29 Sacred Sword = +100 ATK. slot 1 = 1130-1629_save1_F25_HP6836_A388_D363_G6161_Y0 R1 B1. Orb: GMM forecast 11229 (=57x197).
- PLAN GMM: keyless cheap kills F41 Serg 4,5 4,7; F43 MagA 4,4 Vbat 10,10 DK 9,6 4,7 3,6 SlimeLord 1,5; F45 MagA 3,7 MagB 5,7
  DK 4,3 6,3 + crystals rc 3,1 3,2 bc 5,1 5,2; F46 MagB 9,10 MagA 1,2; F47 MagB 11,5 5,6 Vbat 5,3 MagA 4,5 1,8 (=3420g, ~335HP);
  F48 Bdoor 2,11 -> red pots 1,7-1,9 (+750); 4x altar LIFE (1840+2120+2420+2740=9120 -> +6200).
  -> ~HP13451 A398 D373 G~460; GMM then costs ~9537 (51 x 187) -> ~3900 left. LIFE beats ATK/DEF for every altar slot.

## 2026-11-30 ~16:50 - GAME ESSENTIALLY COMPLETE
- F25 Great Magic Master killed (13652 -> 4115, exact). 5 red keys -> F26 4 red doors -> princess (6,6); F24 red door (8,6)
  -> gate of time and space in the wall -> corridor -> F50: thief = Zeno, 8000/5000/1000, cannot be hit.
  slot 1 = before F50 dialogue (1130-1647..), slot 2 = 1130-1651_save2_F50_HP4115_A398_D373_G2281 (after dialogue).
- TSW.txt (manual): Zeno "is the last boss, and if you should fight him seriously, you will have done nothing but killed
  yourself" -> F50 is the unwinnable epilogue by design. Exe table has only ONE Zeno entry (8000/5000/1000).
- Official scores = fairy after area bosses (option3.dat = F25, option5.dat = F49; option41 = F40). Score =
  HP+ATK+DEF+key points. Player's entries: F25 rank 1 (5051 points); F49 rank 2 (3100 points, registered at HP2384,
  before the F49 loot); F40 552 points.
- FINAL: bumping into the F50 Zeno does NOT fight - he is a special character that triggers the outro. GAME COMPLETED 2026-11-30.

## 2026-11-30 evening - model corrected to match real play (repo commit 2)
- model.py: F48 gate = `event 1,1` spawns a Magic Sergeant on (1,1), killing it opens (8,8) (old GATE48 guesses removed);
  F41 mirror event = `mirror41` (after MagA 2,2 dead) spawns MagA at (2,10), killing it closes (6,5..7), opens (7,5),(7,7),
  wing 0x2d at (5,6); Ball kills pay base gold (F44 +400 observed); events inferred from saves; F35 tunnel map from data/.
- solve2: LATEFREE default on; macros for mirror41 and the F48 event; F41/F48 heuristics follow the real triggers.
- Verified: mirror41 from 1130-1254 -> HP685 (real); routes/r44_as_played.txt from saves/10 -> F48 4386/273/571 and
  F49 4136/273/1331 (real); Ball gold G491 (real).

## 2026-11-30 night - endgame modelled (part 1 of "complete model")
- New tools/savediff.py (stats / inventory / tile changes between two saves). Endgame rules read from save pairs:
  F49 event (6,6): Zeno (0x5b) at (3,6) + 8 clones = Magic Sergeants (230/450/100) in the 3x3; gate (7,6) closes. Zeno
  unhittable until the 4 orthogonal clones die, then 800/500/100, pays 500 (x gmul); death clears clones (no gold), drops
  Rkey (2,5), Dragon Slayer (2,7), 3 red crystals (4,2-4), 3 blue crystals (4,8-10), 3 blue pots (5,5-7), reopens (7,6).
  F35 Dragon tiles 0x73-0x7b: Slayer doubles ATK; death -> gate (3,6), Snow Crystal (inv 16), +3 blue pots, 800 gold.
  F13 Snow Crystal: all lava -> floor. F25 GMM death: +5 red keys. F26 princess (0x1b at 6,6) after 4 red doors: F26 lava
  clears, F24 (2..4,6) open + (1,5),(1,7) walls; F24 red door (8,6) -> (1,6) gate -> F50 Zeno = ending.
- model.py commands: event 6,6 (F49), dragon, snow, princess, ending; solve3 stages zeno49, dragon, sacred, gmm, end;
  polish OBJ=score. FLAGS must include every used one-time merchant (mattock47, m39 were missing -> phantom purchases).
- Verified: routes/check_zeno49 (5384), check_dragon_sword (6836, A388), check_gmm_ending (4115) = real saves.
- Planned: routes/r49_to_ending.txt from saves/12 -> HP5348 A398 D378 (real 4115); routes/r44_to_ending.txt from saves/10
  same result. Direct solve3 from saves/10 with all 8 stages only got 2460 (too many stages for the beam).

## 2026-11-30 late - part 2 started: new game + floors 1-30 modelled
- New game: intro is forced (beaten, prison, wise man), first save possible on F3. saves/00_newgame_F3_after_intro.dat
  (HP976 A10 D10 G5 Y5 B1; F3 key/potion room already taken). All other floors equal the 2026-11-19 run's start, so
  that run's saves (2157 .. 1120-0257) were used as before/after pairs for F1-F30.
- Inventory slots (int32 after the 12 stats): [2] areas cleared, [3]/[4] sword/shield level, [5] Orb of Flying (start),
  [6] Wisdom, [7] Hero, [8] Cross, [9] Elixir, [15] Dragon Slayer, [16] Snow Crystal, [19] Lucky Gold; one-time deals:
  [30] F2 gifts, [31] F6, [32] F7, [33] F12 red key, [35] F15, [37] F31, [38] F38 -> model infers these flags now.
- Verified rules (model.py): F10 boss = event (5,6) behind red door (9,6): 9 skeletons, normal fights (real 396/82g);
  loot + gates (4,4),(4,8), walls (6,5),(6,7), upstairs (11,6). F20 boss = event (8,6) behind red door: Vampire, normal
  fight, Cross x2 (real 615/144g); Big Bats vanish; loot, gate (3,6), upstairs (1,6). F30 event (6,6): 6 slimes, upstairs
  (1,6) (real +22g). Gates: F8 (4,10) <- GK C (5,9),(5,11); F11 (4,2) <- Superion Priests (5,1),(5,3); F17 both columns
  <- their 4 guards. Thieves: F15 opens (1,8), F29 digs (3,6). Hidden 0a: F12 (1,11) key merchant, F16 (11,11) Elixir
  old man, F19 (3,6) Cross. F23 event tiles = invisible walls. Altars: life +100*uses; ATK/DEF +2/+4 (F4), +4/+8 (F12),
  +8/+16 (F32), +10/+20 (F46). F2 old man = +3% ATK/DEF (floor). Merchants F6 Bkey 50, F7 5Y 50, F15 Bkey 200 (once).
- Cross now matters: x2 vs Zombies/Vampire only when held (sim.cross from inv[8]).
- OPEN: Elixir formula (ASSUMED ELIXIR_K*(ATK+DEF), K=10) -> save before/after drinking it. Only one Elixir exists
  (the two exe texts are two translations). Fairy score formula still open.
- solve2: early altars/merchants/boss events/hidden items as moves; THREATF=lo-hi picks the floors whose monsters drive
  the ATK/DEF value (use 3-20 early). Late regression unchanged (check_* routes and r44_to_ending 5348).

## 2026-12-01 - part 2: new run played to F10, replay F10->F31 rebuilt
- New run (user): followed the replayed first-run route to the F10 red door; save 1201-1839_save8 matches the model exactly
  (HP 743 A28 D34 G124 Y3 R1; only 3 free green slimes left).
- Model fixes found by replaying the first run's saves (replaydiff now matches F10->F31 exactly in ATK/DEF/gold/keys, HP -48):
  * closure: the top floor's upstairs is no entry point (it grabbed F9 (10,2) too early).
  * F15 thief digs (1,8) when you come next to him from the right ((1,10)/(2,9)), not only from the left.
  * F17 gates: each opens when the 2 guards right below it die: (7,2)<-(8,1),(8,3); (4,2)<-(5,1),(5,3); same on the right.
  * F14 top-left pocket (blue door (4,2), 3 Zombie Knights): when they die, wall (3,1) opens and you get a RED key (for F20).
  * Magic Elixir = +10*ATK + 5*DEF (first run 0140->0145: F16 Slime Man -396, HP 844->1498 at A68 D74). One data point.
  * Keys: tile 0x1e = red key (v[9]), 0x1f = blue key (v[10]); door 02 = blue, 03 = red (checked over all first-run saves).
  * First-run main line F10->F31: 2322,2325,2343,2350,2355,0000,0005,0007,0016,0029,0039,0042,0046,0051,0119,0128,0134,0151,
    0154,0232,0249,0255,0257 (0225 = abandoned F14-pocket branch; 0056-0113 and 0140/0145, 0201-0223 = abandoned branches).
- replaydiff: altar uses wait for the best altar the real save had reached; altar choice from the real stat gap; look-ahead
  (LOOKAHEAD=8 rollouts) so a greedy step doesn't strand later targets; drinks the Elixir when the real save no longer has it.
- ng2_replay.txt (from save8, F31 HP 1594) -> polish -> ng2_polished.txt: F31 HP 1805 A80 D82 G511 Y6 (first run: 1642).

## 2026-12-02 - part 2: new run F10 -> F31 played, F31 -> ending planned
- User played parts 1-4 (F10 -> F31) from ng3/ng4/ng5 routes; every save matched the model exactly (part 1: -52 HP from a
  skipped blue crystal F10 (6,2)). New F31 = 1202-0110_save8 (HP1753 A80 D82 G511 Y6) = first-run F31 +111 HP -74 gold.
- Magic Elixir CONFIRMED a 2nd time: +10*ATK + 5*DEF (HP 107 -> 1197 at A72 D74; saves 1202-0059 save2/save3).
- Model fix: F33 sword trap walls (10,8) (not (10,9)); (10,9) event clears (real 1129-0353 -> 0356).
- F31 -> F44: plain solve3 (named stages / loose waypoints) kept failing (keys spent early, F41 doors opened by hand
  before the Magic Key, gold for the 4000g Super Mattock). Imitation tools added to solve3:
  * waypoints: ignore F23 invisible walls and monsters that are free at the waypoint's stats; require the waypoint's
    one-time merchants (WPFLAGS) and every key (WPITEMS=1: + potions/crystals) the real run had picked up;
    WPMUST="name:f/r.c+..." tiles that must change; WPFULL=name -> 100%.
  * STRICT=final.dat + STRICTMODE=stage + STRICTWHAT=doors: a door may only be opened once the real run had opened it by
    the next waypoint; NONWP=k lets named stages look k waypoints ahead; ALTARCAP=1 (altar uses <= real count at the
    next waypoint) / ALTARMAXFIX=n; ALTARSEQ="7:atk,atk,life,..." (solve2) fixes the altar choices; MKFIRST=1 (no F41
    door by hand before the Magic Key); NOSHOP=m39,keys12.
  * SAVEALL=prefix (seeds after every stage), PRE=route + PRESKIP=n (start from a fixed prefix), LATEFREE_AFTER=stage.
  * 'latefree 0|1' route command (state attribute g.latefree, overrides env LATEFREE in solve2.closure).
  * polish.py OBJ=same: maximise HP but every tile must end as in the original route (pure reordering).
- Result: ng6_pre0216_pol.txt (F31 -> before F40 boss, HP 3045 > real 2954) = parts 5a/5b. Then solver to the F31
  revisit (seeds/c_07), then the FIRST RUN'S OWN macros: r31p[0:5] + F41 items + r41q[0:10] + F41 (1,1),(1,11) potions
  + mirror41 + rw40p[0:38] (one sell28 fewer) + r45p[0:7] -> ng6_full_a.txt (F44 shield HP3528 A218 D348 G441), then
  + F44 potions + routes/r44_to_ending.txt -> ng6_full_b.txt (fails at F25 Great Magic Master by 206 HP) -> polish.
- ng6_full_b fixes by hand (-> ng6_full_c): altar life #16 (2420g) before the Great Magic Master instead of after;
  F47 Magician A is at (2,8) in this run, MagB (11,5) already dead; F45 Sergeant (11,8) kill before the last altar.
  Then polish OBJ=score from F41 -> ng6_full_d.txt = routes/newrun_F31_to_ending.txt: ENDING HP 5549 A398 D378
  (first run 4115/398/373). Macros 0-69 (to the F40 boss) unchanged. Tight spots: F34 Soldier (11,2) HP 5,
  F33 (1,4) HP 69, F41 SlimeLord (7,8) HP 26. Replay: LATEFREE=0 python -I tools/trace.py SAVE ROUTE (route has 'latefree 1').
- Part 5a played: 1202-0957_save7_F19_HP453_A142_D88_G562_Y6 = route macro 20 exactly (stats + map). Only diff was the
  thief: F29 (2,7) -> F2 (11,11) on first reaching F32 (same in the first run, 1129-0330). model.after() now moves him and
  removes him once top>=36 after the prison opened (first run 1130-0111: still there with the F35 tunnel; gone by 0125).
  Full route trace unchanged (ending HP5549). Given next: part 5b = macros [20..39] (to the F15 Magic Mattock, HP435 A162 D90
  G107 Y12 R1), then 5c = [40..66] (to before the F40 boss).
- Part 5b played: 1202-1141_save7_F15_HP435_A162_D90_G107_Y12 (R1) = route macro 40 exactly. Only diffs: 33 F36 0x09
  "secret" tiles shown as floor in the real save (0x09 is passable in sim, cosmetic). Given next: 5c = macros [40..66].
- Part 5c played: user missed F33 Ghost (7,6) (35g short at the 1340 altar), fixed it; 1202-1239_save8_F32_HP3045_A174_D150
  = route macro 67 exactly. New fact: solving the F39 riddle also opens the door (4,4) by itself (now in model.after()).
  Given next: part 6 = macros [67..82] (F40 boss ambush -> F43 shield -> F31, ends HP4077 A186 D216 G587 Y16 B1).
- Part 6 played: 1202-1314_save7_F31_HP4077_A186_D216_G587_Y16 = macro 83 exactly (cosmetic: F35 (10,5) thief gone,
  F40 (7,6) boss event tile cleared). Given next: part 7 = macros [83..99] (F46/F47/F42/F41, ends F41 HP1117 A196 D231).
- Part 7 played: 1202-1327_save5_F41_HP1117_A196_D231_G1275_Y20 = macro 100 exactly. Given next: part 8 = [100..115]
  (F41 rest, wing, F32 altar life, Lucky Gold + 4 free Knights; ends HP1450 A201 D231 G785 Y23 B1).
- Part 8 played: 1202-1350_save4_F39_HP1450_A201_D231_G785_Y23 = macro 116 exactly. Given next: part 9 = [116..141]
  (x2-gold free kills, sell 17 keys, Super Mattock, F37 warehouse; ends HP3525 A218 D243 G31 Y6 R1 + Ball).
- Part 9 played: 1202-1404_save3_F37_HP3525_A218_D243_G31_Y6 = macro 142 (cosmetic: F38 (9,2) wall shows as 0x09 secret).
  Given next: part 10 = [142..158] (F47/F48/F45 life, wing up, F44 Sacred Shield, F48 Sergeants, F12 keys; ends HP3839 D348 G331 Y1).
- Part 10: user sold 4 keys (skipped F48 bat) -> reloaded F37 save, replayed in own order: 1202-1428_save4_F12_HP4139 =
  macro 159 with +300 HP (F47 Magician A retreated (2,8)->(1,8) when approached; killed later for 0 HP anyway).
  Given next: part 11 = [159..176] (F48 Holy Sword, Zeno F49, Dragon F35; expected HP8643 A288 D373 G4601 Y1 B1 R1).
- Part 11: 1202-1441_save6_F35_HP8643 = macro 176 (+300 HP); user killed F45 Magician A (3,7) instead of (5,5).
  Final part = [176..203] with kill 5,5 on F45 and kill 1,8 on F47 -> simulated ending HP5849 A398 D378.
- 2026-12-02: SECOND RUN FINISHED (ending reached, HP 5849 A398 D378 G161 as simulated; first run 4115).
  After the ending the game offers a new game with a RED background: starts on the early floors with the endgame stats,
  but monsters are much stronger (green slime hits hard, red slime killed the user) -> a New Game+ mode. Not modelled.
- NG+ experiment: slots 7 and 8 overwritten with copies of slot 6 (F50 before Zeno) with boosted stats:
  slot 7 HP 999999 A/D 9999, slot 8 HP 99999999 A/D 999999 (originals backed up: 1202-1314_save7, 1202-1239_save8).
- SAVE CHECKSUM (from TSW.exe load code, file 0x7dc87..): stats block v[0..170] (int32 at 6273). Load fails with
  "Donot use this save data." unless v[157] == -4, v[164] == sum(v[0..163]) and v[165] == sum(+v[even] - v[odd], i<164)
  (int32 wrap). Verified on real saves. Slots 7/8 rewritten with valid checksums for the NG+ experiment.
- NEW GAME+ decoded (TSW.exe): save field v[159] (int32 at 6273+4*159) is the round multiplier m-1. Normal game = 0.
  At the ending (code 0x5281d) the game sets v[159]=43 if it was 0 -> NG+ uses m = 44. Every monster's HP, ATK and DEF
  from the table at file 0x88d10 is multiplied by (v[159]+1) (fight code 0x7ecbe, 0x7ee34, 0x7f69f ...); many item/shop
  values also use (v[159]+1) (0x44af9.., 0x45...). The hero keeps the ending stats; keys reset to 0, inventory cleared
  except the Orb of Flying slot. NG+ slot-1 save = 1202-1511_save1_F3 (made from the boosted slot-8 save).
- NG+ feasibility (model in normal units = real/44; gold and prices unscaled, items x44 confirmed by user: red potion +2200,
  crystal +44 ATK, slime 1 gold). NG+ F3 map = normal map + 5Y,1B,3 blue potions on the floor (normal intro hands them out).
  solve2 (beam 100, THREATF=3-20) from the NG+ map: A9 D8 (= real 398/378) stalls at F10 for any start HP 132..532;
  A9 D10 and A10 D8 stall at F20; A10 D10 HP376 (= normal start 976 incl. the 3 potions) reaches F30 like a normal game,
  and ng_replay_polished replays identically (F11 HP784). => real NG+ start HP 16544 A440 D440 = our 2nd run x44
  (proven beatable, ending ~HP 257k). Real 398/378 lies between; ATK/DEF matter far more than HP.
- NG+ loops: user beat NG+ twice more with the boosted save (slots 4,5); v[159] stays 43 (x44 every loop, set only if 0).
  inv[5]=1 is NOT the Orb of Flying (user has no flying orb in NG+). HP 100M -> 50M = Sergeant halving squares.
- Altar trade for NG+: replacing the last 3 'altar life' (F32) uses of the 2nd-run route by def,atk,def ends at
  HP 2436 A406 D410 (all 4: GMM fails, 7353 >= 6943). Earlier life uses (F4 920/1340, F32 1580) are further candidates.
- TSW.exe texts: Zeno's last line at F50 "I'll be looking forward to fighting with you again" (-> NG+ loop). No other
  ending text found ("Thank you for playing!" is a plain form caption at 0x83a5b). Fairy scoring at area bosses (score
  files option1..5 = F10/20/25/40/49) gives text tiers ("below average" .. "GREAT!") and SPECIAL RANKS: FIGHTER,
  BRAVE MAN, HERO, SWORD EMPEROR, FIGHTER GOD (thresholds in code, not decoded yet).
- Readme: Orb of Flying is on F1 behind Skeleton B -> it is tile 0x26 at F1 (11,2); Orb of the Hero comes from the F3
  old man. sim.SPECIAL names 0x24-0x26 are therefore wrong (0x26 = Flying).
- Full second-run route rebuilt: routes/run2_full_F3_to_ending.txt = replaydiff of the played saves F3 -> F12 (2157 ..
  1201-2328, ALTAR=def,def,atk,def,atk, SPLIT=1) + ng3_polished (F12 -> F31) + newrun_F31_to_ending. Replays from
  saves/19_run2_start_F3.dat with no failure, ending HP 5552 A398 D378 (played: 5849 thanks to own improvements).
- guide/TSW_run2_walkthrough.pdf (16 pages) built by tools/make_guide.py from routes/run2_full_trace.txt -> HTML -> Edge
  headless --print-to-pdf. sim.SPECIAL fixed: 0x26 = Orb of Flying, 0x24 = Orb of the Hero.
- Better solution on YouTube: https://www.youtube.com/watch?v=pxF2GwxAI1U (HP 38161 ATK 440 DEF 582 before the last
  Zeno fight; 49 gold) and the NG+ round https://www.youtube.com/watch?v=XKY2Lgx1ygY (ends: Zeno attacks first, "Little
  did I expect to be beaten", then the loop). User may send that run's per-area stats later.
