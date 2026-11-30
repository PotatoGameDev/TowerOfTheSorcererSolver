# Tower of the Sorcerer — Walkthrough (Start → Ending)

As of 2026-11-30.

This guide covers the whole game, from the first floor to the ending. Every HP checkpoint below is a real save value from our playthrough on 2026-11-30, not an estimate.

- **Coordinates** are (row, col), counted from 1 at the top-left of the 11×11 floor.
- **Stats** are HP / ATK / DEF / Gold, with keys as Y (yellow), B (blue) and R (red).
- **Scope:** the whole game. Floors 31–50 are a verified route, while floors 1–30 are a map of what to collect, from our first, unsimulated playthrough.
- **Version:** the English Windows release, Tower of the Sorcerer Ver1.2. Chinese ports (Magic Tower 50) share the tricks but differ in details.

## Rules that decide the route

Fights are fully predictable, so the whole route can be computed: you hit first, and damage per hit is attacker ATK minus defender DEF. These are the rules that change the numbers.

| Mechanic | Exact rule | How to exploit it |
| --- | --- | --- |
| Magician toll | Stepping onto a square orthogonally next to a Magician costs 200 (A, red) or 100 (B). Standing still or fighting costs nothing extra. | Route around them, or kill the one that charges you most often. The Sacred Shield makes you immune. |
| Magician A retreat | Only seen on F47: when attacked, it steps straight back while the square behind is empty floor, and every approach costs another 200. At (9,1) that was 8 × 200 extra. | Attack it from the side where it is already backed against a wall or stairs. |
| Sergeant halving | Entering a square between two Magic Sergeants (left+right or up+down) halves HP. | Cross when HP is low, then heal. The Sacred Shield blocks it. |
| Lucky Gold | Doubles gold from every later kill; no effect on earlier kills. | Leave zero-damage kills for after you have it. |
| Orb of the Hero | Its forecast ignores item bonuses (Dragon Slayer, Cross). | Do the math yourself: the Dragon showed 9243, the real cost was 948. |
| Altar | Price 20 + 10·n·(n+1) for the (n+1)-th purchase. LIFE gives 100 × (purchase number); at F41+ altars, ATK +10 or DEF +20. | Late in the game LIFE beats ATK/DEF for a fixed boss fight. |
| Orb of Flying | Works only next to stairs. Flying down lands at the target's up-stairs, flying up at its down-stairs. | Fly via a neighbouring floor to choose your arrival side (F40 → F41 for the top entrance). |
| Score | The fairy after each area boss scores HP + ATK + DEF + key points. | Gold counts for nothing at the end, so spend it all. |

## Hidden triggers

The endgame is locked behind seven triggers that no map shows. All were confirmed in play.

| Unlock | Trigger | Notes |
| --- | --- | --- |
| Wing to fly down (F41) | Kill the red Magician A at (2,2), then touch the hidden wall at the mirror spot (2,10). A new Magician A appears there; kill it. | Hint: "The 41st floor is perfectly symmetrical…". Walls close and the wing appears at (5,6), reachable only via (4,6) between two Sergeants. Arrive from F40 to enter at the top. |
| Lucky Gold (floor 0) | Use the Wing to fly down on F1; the gold is at (6,6). | Get it before collecting zero-damage kills. |
| F48 gate (8,8) to the Holy Sword (+50) | Open blue door (4,2), step on the event square (1,1): a Magic Sergeant appears. Killing it opens the gate. | Killing the Sergeants, Magicians or the Dark Knight does nothing. Old-man hint: "There is never a gate without a Gate-Keeper". |
| F49 gate (9,6) | Kill the two Magician A at (10,5) and (10,7). | Behind the red door (11,3); the red key comes from the F42 Dark Knight (4,6). |
| F49 Zeno (8000/5000/1000) | He summons 8 clones. Kill only the 4 orthogonal ones; the rest form a dice-5 and Zeno drops to 800/500/100. | Killing the 4 diagonal clones too gives +800 gold for −408 HP. Drops the Dragon Slayer, crystals and potions. |
| Snow Crystal (F35 Dragon) | Dragon 1500/600/250, fought from (8,6). With the Dragon Slayer (ATK ×2) it cost 948 HP at ATK 288. | The Orb forecast (9243) ignores the Slayer. The crystal cools the F13 lava: Sacred Sword (5,6), +100 ATK, behind yellow door (10,6). |
| Gate of time and space | Kill the Great Magic Master (F25, 4500/560/310) for 5 red keys. Open F26's four red doors to the princess at (6,6), then F24's red door (8,6). The gate is in the wall: follow the corridor to F50. | Bumping into F50 Zeno plays the ending. His "cannot be hit" stats are just for show. |

## Floors 1–30: what to get

Floors 1–30 come from our first, learning playthrough, so they are a map of what matters rather than an optimized route. The run reached F31 with HP 1642 / ATK 80 / DEF 82 / 585 gold / 6 Y, which is where the verified route starts. Locations come from the untouched starting maps in our oldest save.

| Floors | What's there | Notes |
| --- | --- | --- |
| 1–3 | An orb on F1 (11,2) (the Orb of Flying, per the manual); old man on F3 (4,11) gives the Orb of the Hero, needed to save. | Kill the Skeleton B first (manual). |
| 2 | Prison: blue door (1,3); thief cell (11,11); 3 blue potions (10–11, 3–4); merchant (4,11); old man (7,11). | Freeing the thief later digs the F35 tunnel to the Dragon. |
| 4 | Altar (1,5). | Manual: first offering on DEF. |
| 5 | Iron Sword (11,11), +10 ATK, behind a hidden passage (press the wall). | Get it first, per the manual. |
| 6–7 | F6 merchant (4,8): blue key for 50, once. F7 merchant (1,6): five keys for 50. | Cheapest keys in the game. |
| 9 / 11 | Iron Shield F9 (7,9), +10 DEF; Silver Shield F11 (2,2), +20 DEF. | F9 also has a hidden passage. |
| 8 → 10 | Gate-Keeper on F8 holds the red key; Skeleton boss behind F10's red door, event (5,6). | Area 1 boss; a fairy scores you afterwards. |
| 12 | Altar (9,5), double F4's values. Hidden merchant (1,1) behind yellow doors (5,4),(4,1): red key for 800, once. Hidden wall (1,11): merchant selling yellow keys for 1000 each. | Red-key merchant is spent before F40 in this route. |
| 13 | Sacred Sword (5,6) in a lava field. | Endgame only: needs the Snow Crystal from the Dragon. |
| 14 | Top-left pocket (blue door + 3 Zombie Knights) hides a red key. | Needs the Cross. |
| 15 | Merchant (11,11): blue key for 200, once. Giant Octopus event (8,6). | The Octopus drops the Magic Mattock (one use, breaks 4 adjacent walls). |
| 16 | Hidden wall (11,11): the Magic Elixir man. | The Elixir heals by ATK + DEF, so use it late. |
| 17 | Silver Sword (2,2), +20 ATK. | |
| 18 | Blue-door room (6,6): 2 red potions, a red and a blue crystal, gold. | Hidden passage on this floor too. |
| 19 | Hidden wall (3,6): the Cross. | Doubles ATK vs. Zombies and Vampires; needed for undead. |
| 20 | Area 2 boss behind the red door, event (8,6). Blue doors (6,2),(6,10). | |
| 21–30 | F25 Great Magic Master (6,6): skip it until the endgame. F28 merchant (4,8) buys yellow keys for 100. F23: a field of ~45 event squares. | Manual: "For the time being, you just have to put up with him." |

Potions are worth more on higher floors: red / blue = 50 / 200 on F1–10, 100 / 400 on F11–20, 150 / 600 on F21–30, 200 / 800 on F31–40 and 250 / 1000 on F41–50. Crystals are +1 to +5 by the same tiers.

| Checkpoint (first run) | HP / ATK / DEF |
| --- | --- |
| F3 | 376 / 10 / 10 |
| F4, Iron Sword | 706 / 20 / 10 |
| F10, before the boss | 772 / 28 / 34 |
| F12 | 1468 / 32 / 46 |
| F17, Silver Sword | 1353 / 54 / 50 |
| F20 | 622 / 58 / 54 |
| F31, route start | 1642 / 80 / 82 |

Open question: the floor 1–30 order, the F23 event field and the F30 event (6,6) were never recorded in detail. Option A, re-simulating from a fresh new-game save, would fill that in.

## The route, phase by phase

The route as played runs in 13 phases, and every checkpoint is a real save. HP drops at three planned points: the F40 ambush, the F41 wing, and the Mattock gold run. Everything else trends up.

| # | Phase | Key actions | Checkpoint (HP / ATK / DEF / Gold) |
| --- | --- | --- | --- |
| 1 | F31–F39 build-up | F32 forced Golden Knight (he strikes first); F33 sword trap at (5,10) for the Knight Sword (+40); F31–F40 crystals (+4 each); F39 riddle for the Warp Staff; F32 altar LIFE before F40. | F39: 2954 / 174 / 150 |
| 2 | F40 boss ambush | Enter the boss room with the Warp Staff: the ambush costs 2790. | F40: 2564 / 186 / 162 |
| 3 | F42–F43 | Both F42 SlimeLords and the six key pickups; F43 blue door (4,1) and yellow door (8,1), the shield item at (4,9), and the blue potions. | F43: 4154 / 186 / 212 / 972 |
| 4 | Gold run + F46 | Eleven zero-damage kills on F31–F40 (+455 gold), F46 doors, then up to F47. | F47: 3954 / 186 / 212 / 1427 |
| 5 | F31 shop + F42/F46 sweep | F31 Knight, crystal and merchant (1000 gold for 4Y + 1B). F42 left column; F46 bottom row and the Magic Key at (8,3). Fly away and back to F46 to arrive at the bottom stairs, which skips one Magician toll. | F31: 1796 / 196 / 226 |
| 6 | F42 right side + F41 Magic Key | F42 bottom-right keys (two halvings), Magic Key on F41, then clear F41. | F41: 983 / 201 / 231 / 1535 |
| 7 | Wing to fly down | Mirror trick, then F40 → F41 arrival, (4,6) → wing (5,6) → (4,6). Halving twice at low HP costs about 500. | F41: 685 → 171 |
| 8 | Altar + Lucky Gold | F32 LIFE right after the halvings, wing down to the Lucky Gold, then the zero-damage Knights at double gold. | F39: 1471 / 201 / 231 / 1431 |
| 9 | Super Mattock | F46/F47 SlimeLords, F34 kills, F43 bat, sell 18 Y at F28 (100 each). F48 bat, F47 Super Mattock (4000), F37 warehouse (9 red potions, crystals, red key, Ball). | F28: 2150 / 218 / 248 / 731 |
| 10 | F45 + Sacred Shield | F45 corridor (2 × 300 toll), Magician A (8,10), life merchant (1000 gold for +2000), red door to the Wing to fly up. Use the wing on F43, then the Ball at F44 (9,6) and the Shield (+100 DEF, magic + halving immune). | F44: 4282 / 218 / 348 / 491 |
| 11 | Holy Sword | F48 cleanup, F12 key (1000), F48 (7,4), blue door (4,2), the event Sergeant, gate, Holy Sword (+50). | F48: 4386 / 273 / 348 / 571 |
| 12 | F49 + Zeno | F42 Dark Knight (164 with the Holy Sword) for the red key, F49 red door and Magicians, dice-5 Zeno, collect the loot. | F49: 5384 / 288 / 363 / 4411 |
| 13 | Dragon → Sacred Sword → Great Magic Master → ending | Dragon from (8,6); F33 key via blue door (11,4); F13 Snow Crystal + Sacred Sword. Then about 3400 gold of keyless kills (F41/43/45/46/47), F48 potions, 4 × F32 LIFE (9120 gold). Great Magic Master costs 9537, then F26 → F24 → F50. | Before the boss: 13652 / 398 / 373. After: 4115 |

## Doing it faster next time

Knowing the triggers up front would have saved roughly 3000–4000 HP-equivalent. Most of that came from mistakes and tests, not from the route itself. The figures are estimates from our saves, not a re-simulated route.

| Change | Estimated saving | Why |
| --- | --- | --- |
| Attack the F47 Magician A (9,1) only once it is backed against something | up to 1400 HP | Its retreat up column 1 cost 7 extra tolls of 200. |
| Skip the F48 gate tests: go straight to the blue door (4,2) and the event square (1,1) | 1000 gold (F12 key) + 44 HP | The F48 (7,4) Magician was only a guess at the gate-keeper. |
| Keep every zero-damage kill until after the Lucky Gold | about 520 gold | Four F36–F39 Knights were nearly paid at single gold. |
| Take the F48 Holy Sword before the F42 Dark Knight | about 1640 HP | Already done in this route: the Knight costs 1804 at ATK 218, 164 at ATK 273. |
| Grab the wing when HP is lowest, then heal at once | about 1000 HP vs. doing it at full HP | Halving takes half of what you have. |
| Kill the 4 diagonal Zeno clones too | +800 gold for −408 HP | Worth it only if the gold reaches another altar purchase. |
| Track one-time merchants (F31 4Y+1B, F45 life, F39 3B, F12 red key) | avoids dead plans | A planner that forgot the F31 purchase built a route on gold that wasn't there. |
| End with every coin at the altar on LIFE | — | The score ignores gold, and against a fixed boss LIFE beat ATK or DEF on every purchase. |

Open question: a route re-optimized from F31 with all of this built in has not been simulated yet. The tools in `tools/` (sim, solve3, polish) can do it from `saves/04_F31_verified_route_start.dat`.
