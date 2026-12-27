# Pokemon Emerald Seaglass — Character Mode

<!-- player-docs:start -->
## Start here

- **[Player guide](docs/PLAYER_GUIDE.md)**: install or update, turn each feature on, and where to find everything in the game
- **[Everything that changed](docs/changes/README.md)** from the original hack: [moves](docs/changes/MOVES.md) · [abilities](docs/changes/ABILITIES.md) · [Pokémon](docs/changes/POKEMON.md) · [evolutions](docs/changes/EVOLUTIONS.md) · [TMs, tutors and egg moves](docs/changes/TMS_AND_EGG_MOVES.md)
- **Current release:** `seaglass_cm.bps`; the patched ROM's sha1 is `c8496e2d6ae24d5b779b99e5d2eec3a8245e5081`. Build lines further down this page are a history of older releases.

<!-- player-docs:end -->

- **2026-12-26, second art round:** the end credits, the Frontier Pass and the cable car show your character too. Ash has Seaglass-style map and battle pictures from Ash Gray, Steven's hair is lighter, and Darach, Lt. Surge and Cynthia have the right hair in every picture.
- **2026-12-26, one look for every character:** the picture you see when you pick a character is now a Game Boy Color style drawing like Seaglass's own trainers, and the same picture appears on the trainer card, the Hall of Fame and the Elite Four battle intro.
- **2026-12-25, your character everywhere:** riding, surfing, diving, fishing, field moves and the battle back sprite now show your character too, all drawn in Seaglass's own style (artists in `CREDITS.md`). The patched ROM is now 32 MB.
- **2026-12-23, new and better character art:** every character you can pick now has a trainer picture and a walking sprite, and the weaker ones were redrawn or replaced (artists in `CREDITS.md`).

An optional add-on patch for **Pokemon Emerald Seaglass v3.0** (by Nemo622)
that adds **Character Mode**: pick one iconic Pokemon character and play
restricted to *their* canonical roster — you can only keep Pokemon from that
character's Bulbapedia-documented team (full evolution families included).
Off-roster wild Pokémon can't be caught at all; anything off-roster you are gifted or trade for is automatically sent
to your PC instead of your party.

This is a fan project distributed **only as a patch**. You must supply your own
legally-obtained Seaglass v3.0 ROM.

## ▶️ How to turn Character Mode on

> **Character Mode is opt-in. Nothing in the game changes until you do this.**

**There are two places you can do it. The bedroom one is available immediately.**

### A. The CHEAT DEVICE in your bedroom ← easiest

1. In your **bedroom** (upstairs in your own house, where you start), walk to
   the **cheat device on the desk** — third object along the top wall, between
   the settings notice and the wall clock.
2. **Stand below it facing UP and press A.** You will be asked
   **"Enter a Character Mode code?"**
   - **No** → the stock cheat device ("turned on the CHEAT DEVICE!"), unchanged.
   - **Yes** → the Character Mode keyboard.
3. **Type your character's code** and confirm.

### B. The clipboard in the Oldale Town Mart

1. Go to the **Oldale Town Mart** (the first Poké Mart in the game) and walk to
   the **clipboard on the left-hand wall** — Nemo622's built-in GIFT CODE
   terminal. ⚠️ **This one clipboard only** — no other mart, shop or Pokémon
   Center has it.
2. **Stand next to it facing LEFT and press A.** You will be asked
   **"Enter a Character Mode code?"**
   - **No** → the game's original gift-code screen (an Easy Chat word picker),
     unchanged. Typing a character name there does nothing.
   - **Yes** → the Character Mode keyboard.
3. **Type your character's code** and confirm.

Both routes run the same code and accept the same codes — use whichever is
closer.

⚠️ **The keyboard is headed "Enter Gift Code:"** — it looks identical to the
game's own gift-code screen. That is the right screen; the heading is reused.

**Your code** is the character's name with spaces and punctuation removed —
`Cynthia`, `LtSurge`, `Red`. Case does not matter.
📋 **Full list: [Character codes](#character-codes)** (114 selectable).

**You will know it worked:** a confirmation message naming your character —
with their portrait beside it — and their signature starter.

**To turn it back off:** enter the code **`CMDBGOFF`** at the cheat device or the clipboard.

## ▶️ Solo Mode (new, 2026-12-05)

Instead of a character, play with **one Pokémon**: at the same cheat device or clipboard, enter **`SOLO`** and its
national Pokédex number (**`SOLO25`** for Pikachu; digits are on the symbols page, SELECT twice), pick the form, and it
replaces your starter at Lv. 5 (the Pokémon you had go to the PC). Only its family can battle or gain EXP, every wild
catch succeeds, and gifts go to the PC. Not while Character Mode is on; one mode per save. Rules and details:
[`docs/SOLO_MODE.md`](docs/SOLO_MODE.md); every number and form: [`docs/SOLO_DEX.md`](docs/SOLO_DEX.md).

---

## Installing

1. Get a Seaglass v3.0 ROM (the file this patch was built against — see below).
2. Apply **`seaglass_cm.bps`** to it with any BPS patcher
   (e.g. [Floating IPS / Flips](https://www.romhacking.net/utilities/1040/),
   or the online [rom patcher](https://www.marcrobledo.com/RomPatcher.js/)).
3. Play the patched ROM in any GBA emulator.

**Version pin:** the patch applies to the exact Seaglass v3.0 ROM with
SHA-1 `b9f4d332d30fc88c379f9e037f9eae3b2755ead4`. Applying it to any other ROM
will fail or corrupt.

> **Updating from an earlier build of this patch?** Character Mode now records
> "mode is on" in a different save slot, because the old one sat in a block the
> game wipes whenever the in-game day rolls over — which quietly switched the
> mode off at midnight. Your save, party and boxes are untouched, but if you had
> Character Mode active you'll find it reads as off: just re-enter your
> character's code once at the mart clipboard and it stays on for good.

## What happens after you activate

Only your character's roster can enter your party.

### How enforcement works
- **Catching** an off-roster Pokemon is impossible: the ball bounces off with no shakes.
  On-roster Pokemon are caught every time.
- **Gift Pokemon** (story/NPC gifts): off-roster gifts go to the PC — *unless*
  it would be your very first Pokemon (e.g. you activated Character Mode from
  the bedroom device before ever getting a starter). In that one case the
  gift's species is swapped for your character's own signature Pokemon
  instead of being sent away, so you're never left with an empty party. Its
  nickname and starting move(s) may still reflect the original species until
  you rename it or level it up.
- **In-game trades** (DOTS/PLUSES/SEASOR/MEOWOW): if the offered Pokemon isn't
  in your character's roster, the trade is politely declined.
- **PC Box withdrawals**: closing the PC re-runs the same party check that
  runs at activation. If you withdraw an off-roster Pokemon and then exit the
  PC, it gets sent right back to your box on the spot — off-roster Pokemon
  can't be smuggled into your party this way.
- **Eggs** are exempt (they hatch normally). One known, deliberate corner
  case: if your party is down to an off-roster mon plus an unhatched egg,
  the PC-exit sweep can leave you holding *only* the egg — see
  `docs/EGG_ONLY_PARTY.md`. It's fully playable (the egg can battle and flee
  normally); the only real cost is a minor spoiler about the egg's species.
- **Switching characters (including turning Character Mode on for the first
  time) sweeps your current party**: anything you already own that isn't an
  egg and isn't on the *new* character's roster is moved to your PC on the
  spot, the moment you confirm the code. You will never be left with zero
  Pokemon — if everything in your party would otherwise be swept, one
  off-roster mon is left behind rather than emptying your party entirely.

## Quality-of-life rules (added 2026-10)

While Character Mode is on:
- **Every on-roster Pokémon is caught at 100%**, with any ball. **Off-roster wild Pokémon cannot be caught at all**
  (the ball is dodged or bounces off with no shakes). Gifts, eggs and trades keep their PC routing.
- **TMs are reusable.** Fixed in the game data.
- **Exp. Share, party-wide, for every new game.** Every new game starts with it switched on (flag `0x20`, which the
  battle engine reads to share with the whole party) and an Exp. Share (item 461) in Key Items, with Character Mode on
  or off. Existing saves get it when Character Mode is activated. Mr. Stone's gift later is a harmless second copy.
- **Move relearner, any level** (Character Mode on or off, 2026-10-24): the relearner offers every level-up move of the
  Pokémon, not only the ones up to its level, then its egg moves (24 at most).
- **Battle animations off for new games** (Character Mode on or off, 2026-10-28): set by the same new-game hook;
  Options turns them back on, and existing saves keep their own setting.
- **Instant HP bar** (every save, 2026-10-28; fixed 2026-11-14): the HP bar jumps straight to its new value in battle; a Pokémon with under 48 max HP no longer starts a battle with a nearly empty red bar.
- **Heal + PC anywhere** (every save, Character Mode on or off, 2026-11-11): START > **EXTRAS** (the last row) has
  *HEAL PARTY* (a free full heal, any time outside battle) and *PC* (the Pokémon storage system) once you have a
  Pokémon, next to *EXP RATE*.
- **EXP rate** (every save, Character Mode on or off, 2026-10-30): START > **EXTRAS** > *EXP RATE* sets battle
  EXP to x0.5, x1, x1.5, x2 or x3; the current rate is preselected and B keeps it. It multiplies what the game already
  pays (after the Lucky Egg and Exp. Share), and an existing save starts at x1.
- **HMs** are already badge-only in Seaglass, so any party Pokémon can use them.
- **Your sprite**: you walk, run, ride, surf, dive, fish and battle as your character (all 114 offered characters, including Seaglass's own Brendan and May). The trainer card, the Hall of Fame, the Elite Four battle intro, the Battle Dome cards and the Pokédex size page show your character too; a link partner's card does not change.

## Seeing your roster in-game

With Character Mode on, use the **CHEAT DEVICE in your bedroom** or the
**clipboard in the Oldale Town Mart** again. Instead of the code question you
get a short menu:

- **View roster**: a list of your character's Pokémon, one row per
  evolution family (the first stage is shown, and the whole family counts).
  The highlighted Pokémon's icon appears in a box beside the list. Scroll with
  Up/Down; A or B closes it.
- **Character code**: the code entry screen, as before.
- **Questionnaire** (clipboard) / **Gift code** (cheat device): the object's
  normal use.

With Character Mode off, both objects work exactly as they always did.

## Character codes

Codes are the character's name with spaces and punctuation removed.
Case is ignored. **114 selectable characters** across all nine
generations:

### Gen 1 — Kanto

| Code | Character |
|---|---|
| `Agatha` | Agatha |
| `Ash` | Ash |
| `Blaine` | Blaine |
| `Blue` | Blue |
| `Brock` | Brock |
| `Bruno` | Bruno |
| `Erika` | Erika |
| `Gary` | Gary |
| `Giovanni` | Giovanni |
| `James` | James |
| `Jessie` | Jessie |
| `Koga` | Koga |
| `Lance` | Lance |
| `Leaf` | Leaf |
| `Lorelei` | Lorelei |
| `LtSurge` | Lt. Surge |
| `Misty` | Misty |
| `Oak` | Oak |
| `Red` | Red |
| `Ritchie` | Ritchie |
| `Sabrina` | Sabrina |

### Gen 2 — Johto

| Code | Character |
|---|---|
| `Archer` | Archer |
| `Ariana` | Ariana |
| `Bugsy` | Bugsy |
| `Chuck` | Chuck |
| `Clair` | Clair |
| `Elm` | Elm |
| `Ethan` | Ethan |
| `Falkner` | Falkner |
| `Janine` | Janine |
| `Jasmine` | Jasmine |
| `Karen` | Karen |
| `Kris` | Kris |
| `Lyra` | Lyra |
| `Morty` | Morty |
| `Pryce` | Pryce |
| `Silver` | Silver |
| `Whitney` | Whitney |
| `Will` | Will |

### Gen 3 — Hoenn

| Code | Character |
|---|---|
| `Anabel` | Anabel |
| `Archie` | Archie |
| `Birch` | Birch |
| `Brandon` | Brandon |
| `Brawly` | Brawly |
| `Brendan` | Brendan |
| `Flannery` | Flannery |
| `Greta` | Greta |
| `Juan` | Juan |
| `Liza` | Liza |
| `Lucy` | Lucy |
| `Maxie` | Maxie |
| `May` | May |
| `Noland` | Noland |
| `Norman` | Norman |
| `Phoebe` | Phoebe |
| `Roxanne` | Roxanne |
| `Sidney` | Sidney |
| `Spenser` | Spenser |
| `Steven` | Steven |
| `Tate` | Tate |
| `Tucker` | Tucker |
| `Wallace` | Wallace |
| `Wally` | Wally |
| `Wattson` | Wattson |
| `Winona` | Winona |

### Gen 4 — Sinnoh

| Code | Character |
|---|---|
| `Aaron` | Aaron |
| `Barry` | Barry |
| `Bertha` | Bertha |
| `Byron` | Byron |
| `Candice` | Candice |
| `CrasherWak` | Crasher Wake |
| `Cynthia` | Cynthia |
| `Cyrus` | Cyrus |
| `Dahlia` | Dahlia |
| `Darach` | Darach |
| `Dawn` | Dawn |
| `Fantina` | Fantina |
| `Flint` | Flint |
| `Gardenia` | Gardenia |
| `Lucas` | Lucas |
| `Lucian` | Lucian |
| `Mars` | Mars |
| `Maylene` | Maylene |
| `Paul` | Paul |
| `Roark` | Roark |
| `Saturn` | Saturn |
| `Tobias` | Tobias |
| `Volkner` | Volkner |
| `Zoey` | Zoey |

### Gen 5 — Unova

| Code | Character |
|---|---|
| `Hilbert` | Hilbert |
| `N` | N |

### Gen 6 — Kalos

| Code | Character |
|---|---|
| `Calem` | Calem |
| `Ramos` | Ramos |
| `Serena` | Serena |
| `Shauna` | Shauna |
| `Sycamore` | Sycamore |
| `Valerie` | Valerie |

### Gen 7 — Alola

| Code | Character |
|---|---|
| `Elio` | Elio |
| `Gladion` | Gladion |
| `Guzma` | Guzma |
| `Hau` | Hau |
| `Kukui` | Kukui |
| `Lanaanime` | Lana (anime) |
| `Lusamine` | Lusamine |
| `Molayne` | Molayne |
| `Selene` | Selene |

### Gen 8 — Galar

| Code | Character |
|---|---|
| `Bede` | Bede |
| `Chloe` | Chloe |
| `Goh` | Goh |
| `Hop` | Hop |
| `Marnie` | Marnie |
| `Milo` | Milo |

### Gen 9 — Paldea

| Code | Character |
|---|---|
| `Penny` | Penny |
| `Rika` | Rika |

### Characters that are not offered in Seaglass

79 of the 193 characters in the table are **not selectable here** and their codes are refused.
Seaglass's dex is a curated subset -- all of Gen 1-3 plus a small set of
later cross-gen evolutions -- so those characters cannot field six fully
evolved Pokemon in this game, and picking them would mean catching almost
nothing for the whole run. They keep their slot internally so existing
saves still load correctly; they simply cannot be chosen.

## Notes & limitations

- **Sprites**: every selectable character has a 64x64 portrait that draws
  beside the confirmation message when you select them (since 2026-12-23) — see
  "How to turn Character Mode on" above.
- **Your character everywhere**: all 114 selectable characters look like themselves from the moment their code is
  accepted: walking, running, on both bikes, surfing, diving, fishing, using a field move, and in battle, where they
  stand with their back to you and throw the ball (Brendan and May use Seaglass's own sprites). The art is drawn in
  Seaglass's style. No NPC's sprite changes. In a link battle you see the normal back sprite. The debug off code
  restores the normal sprite at the next map change. The patched ROM is 32 MB, twice the size of the original.
- **Switching characters**: your current party is swept against the new
  character's roster at the moment you activate (see "How enforcement works"
  above) — it is not a one-time grandfather clause. Anything already sitting
  in your PC boxes is left alone either way; only the active party is checked.
- This modifies only free space and a handful of hooks; the base game plays
  identically with Character Mode off.

## Credits

Character Mode feature ported from the Pokemon ROWE implementation. Roster data
from Bulbapedia. Built on Nemo622's Pokemon Emerald Seaglass. Distributed as a
patch only — never as a ROM.

## Starter kit (2026-11-07)
Every new game (Character Mode on or off) starts with the Running Shoes, the Mach Bike (Rydel then offers the swap), the Shiny Charm and the Oval Charm. Build 2026-11-07: `build/seaglass_cm.gba` sha1 `021fc325462d590b1b6b78d615da4a3bccebac8c`, `build/seaglass_cm.bps` sha1 `f80a11dc3f51fabadb0e2ff7ad31d564fc2a701b` (round trip checked). The kit comes with a new game only; an existing save keeps what it has. On My Boy!, keep the old ROM and save, and load the new ROM under the same file name so the `.sav` carries over.

## Wild-intro roster hint (2026-11-08)
With Character Mode on, a wild Pokémon off your character's roster says so in its intro ("Wild X appeared! / It is not on your roster."), so you know before you throw a ball that it can't be caught. On-roster Pokémon still say "destined for <NAME>!". Build 2026-11-08: `build/seaglass_cm.gba` sha1 `44c8270e6afbfb7b7e90888a7a6c7ea2d5463c88`, `build/seaglass_cm.bps` sha1 `b804c0bf1a0f0c1a5d912de8a2dcd09873cec091` (round trip checked). Save-compatible: on My Boy!, keep the old ROM and save, and load the new ROM under the same file name so the `.sav` carries over.

### Fix: instant HP bar drew low-max-HP bars red (2026-11-14)
The 2026-10-28 instant HP bar drew any Pokémon with under 48 max HP (most early-game Pokémon) as a nearly empty red bar at the start of a battle, and after every hit. The bar is now drawn at its real value and is still instant. Build 2026-11-14: `build/seaglass_cm.gba` sha1 `b492c53fc192820299b98d5f7441947c5a6c5200`, `build/seaglass_cm.bps` sha1 `d568cb7fea133cab08c0850ec70e178d747344b1` (round trip checked; differs from the old patch in 5 bytes). Save-compatible: on My Boy!, keep the old ROM and save, and load the new ROM under the same file name so the `.sav` carries over.

### Roster change: the Pokémon Stadium games no longer count (2026-11-21)
A Pokémon that a character used only in *Pokémon Stadium* or *Pokémon Stadium 2* is no longer on that character's
roster. Anything they also have in a main-series game, the anime or the manga stays, and a whole evolution family stays
if any member does. 28 characters lose 171 families in all (Kanto and Johto gym leaders, the Elite Four, the rivals and
Team Rocket's executives). No character drops below the six-fully-evolved threshold here. The roster docs now show Eevee's evolutions as one "Eevee (any evolution)" entry; all of
them are still allowed in the game. Build 2026-11-21: `build/seaglass_cm.gba` sha1 `9fc19ae84093a35ac5b589df5cfb294564373240`, `build/seaglass_cm.bps` sha1 `424c4b7910f67bd7a19034de39efb7b826053b0c` (round trip checked; every checker, negative test, guard and live layer pass). The legendary flag table (one dedicated flag per species) is unchanged, so saves keep their caught-legendary state.

Moves (2026-11-23): every move uses its best official version: the highest power, accuracy, PP, effect chance and priority any Pokémon game gave it (spin-offs such as Let's Go, Legends and Champions included), and its latest type (533 values raised, e.g. Fire Punch effect chance 10 -> 30; Comet Punch power 18 -> 30; Hydro Pump accuracy 80 -> 85; Roar priority -6 -> 0). Hack-specific values were never lowered. Moves also lose the Protect / Magic Coat / Snatch / Mirror Move flags that any generation dropped (for example Roar and Whirlwind go through Protect, Taunt can't be bounced or copied), and Surf hits only the foes. Critical hits (2026-11-24): the 25 moves any game gave a high critical-hit ratio (Karate Chop, Razor Leaf, Slash, Crabhammer, Cross Chop, Leaf Blade, Night Slash, Stone Edge and the rest) get +2 critical-hit stages instead of +1. Build 2026-11-24: `build/seaglass_cm.gba` sha1 `e8e2f4f2e46fdf0aae0ff702af3e38870d171efc`, `build/seaglass_cm.bps` sha1 `3f4e534135c54e0b4cf52d1ed526ac75d98c7f72` (round trip checked; full suite green). Save-compatible: on My Boy!, keep the old ROM and save, and load the new ROM under the same file name so the `.sav` carries over.

Move and ability behaviour (2026-11-25): Double-Edge's recoil is 1/4; Astonish, Extrasensory, Needle Arm and Phantom Force do double damage to a Minimized target; sound moves no longer go through a Substitute; Static, Flame Body, Poison Point and Cute Charm trigger 1 time in 3; Aerilate, Pixilate and Refrigerate are 1.3x (Galvanize and Normalize share that code and are 1.3x too); Parental Bond's second hit does 50%; High Jump Kick and Jump Kick crash for 1 HP; Transistor is 1.5x; Brick Break breaks screens even on an immune target; Payback doubles on a switch-in; Gale Wings works at any HP; Intimidate is no longer blocked by Inner Focus, Scrappy, Own Tempo or Oblivious; Rest works under Leaf Guard in sun; Parting Shot always switches; Heal Bell cures Soundproof Pokémon; Protean and Libero change type before every move; Disguise costs no HP. Protect, Detect and Endure keep a 1/8 floor when chained. Build 2026-11-25: `build/seaglass_cm.gba` sha1 `eb005645446658459a8f1f338a9d90122aa441a6`, `build/seaglass_cm.bps` sha1 `b01ae7a5dfb6603b9e37fe79e494c6c6c9704e42` (round trip checked; full suite green: every checker, negative test, guard 26/26, verify_artifacts 197, run_tests all live layers). Save-compatible: keep the old save and give the new ROM the same file name.

Pokémon Legacy balance pass (2026-11-28): the Pokémon Legacy team's balance changes (pokemonlegacy.com) on top of the move values above. 217 move values raised (never lowered), 300 base stats (a species Seaglass redesigned keeps the higher of each stat) and 123 ability slots (an ability Seaglass designed stays), 10 level evolutions earlier and 6 new evolution routes, and learnsets on 410 species and the forms sharing them (2,428 moves added, 2,475 learned earlier, none removed). No list grows past Seaglass' own longest (29 moves), so 180 high-level adds are left out (listed in [`docs/changes/`](docs/changes/README.md)). Build 2026-11-28: `build/seaglass_cm.gba` sha1 `4b11b576cb76257a6730f64efc552bc8175ecb1a`, `build/seaglass_cm.bps` sha1 `901547c53594d99488a7e75ecbeeea52a02509e4` (round trip checked; every checker + run_tests pass; the `CM_NO_LEGACY=1` control rebuilds the 2026-11-25 release byte for byte). Save-compatible: on My Boy!, keep the old ROM and save, and load the new ROM under the same file name. Pokémon you already have keep their old stats until recalculated (level up, or deposit and withdraw).

Pokémon Legacy TM / tutor compatibility + egg moves (2026-11-29): the Legacy team's extra TM / HM / tutor compatibility and egg moves, add-only. Seaglass's teachable lists (what its TMs, HMs and tutors check) gain 235 moves on 155 species (195 already there; 260 rows are moves nothing in this hack teaches, not written). 875 egg moves added (10 species get a list for the first time); 134 left out at 19 moves (the game's egg-move buffer). The Move Relearner teaches them for free. Build 2026-11-29: `build/seaglass_cm.gba` sha1 `b1d054b6c47968b412cf0eaa71efebfac6cf5ed6`, `build/seaglass_cm.bps` sha1 `55703e5c56085c58a7b5747bb32070d5b3a000aa` (round trip checked; every checker + the live suite pass incl. the new `tools/tests/check_compat.py` (8/8 negative controls); the `CM_NO_COMPAT=1` control rebuilds the 2026-11-28 release byte for byte). Not seen live in game yet. Save-compatible, same steps as above.

Pokémon Legacy form / Mega stats (2026-11-29): Legacy's stat changes on the hack's alternate forms and Megas, same rule as the base species (Legacy's change on the hack's line; a form the hack redesigned keeps the higher of each stat): 6 stat values on 3 form slots (Castform Rainy, Castform Snowy, Castform Sunny). Build 2026-11-29: `build/seaglass_cm.gba` sha1 `89dd518cd8fc767079f90cf5c1a4af707f4beb64`, `build/seaglass_cm.bps` sha1 `d365b4e401d0d3b90fce0de2be9958e5b23a1710` (round trip checked; every checker + run_tests (28/28 driver steps) pass incl. `check_forms.py`; the `CM_NO_LEGACY_FORMS` control rebuilds the compat release byte for byte). Save-compatible, same steps as above.


Pokémon Legacy move effects (2026-12-03): the Legacy team's move-effect changes, applying the 2026-11-30 recommended verdicts (all except Dizzy Punch, Rock Slide and Egg Bomb; the hack's own custom moves stay) as 7 rows in `tools/character_mode/legacy_effects.json`, written by `tools/effectspatch.py` (same file as expansion-kit). Build 2026-12-03: `build/seaglass_cm.gba` sha1 `e60e657649ecb5702d7e2ce641e16fcbe6f12add`, `build/seaglass_cm.bps` sha1 `786abd8812b785cc7c5999aac3ed18a3ab8d197f` (round trip checked; every checker, checker guard 26/26 and run_tests (all automated layers) pass incl. `check_effects.py`; the `CM_NO_LEGACY_EFFECTS` control rebuilds the forms release). Charge-turn removal (Skull Bash, Sky Attack, Razor Wind) is data only, not watched in a live battle. Save-compatible, same steps as above.

Solo Mode (2026-12-05/06): a third way to play, entered at the clipboard as `SOLO<number>` (see the section near the top and `docs/SOLO_MODE.md`). Character Mode and every earlier feature are unchanged: the `CM_NO_SOLO` build is the move-effects release byte for byte. Build 2026-12-06: `build/seaglass_cm.gba` sha1 `868f0e7a939518a28df05d6666569bde16e501a0`, `build/seaglass_cm.bps` sha1 `a18a9ff3bf024869c7d8d1d3d3ecfc1070f37d84` (round trip checked; `tools/tests/run_tests.sh` all layers green incl. 14 Solo live cases, check_solo 13 checks + 10 tampers). Save-compatible: on My Boy!, keep the old ROM and save, and load the new ROM under the same file name so the `.sav` carries over.
