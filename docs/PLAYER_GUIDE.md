# Pokémon Emerald Seaglass with Character Mode: player guide

This patch adds Character Mode and Solo Mode to Pokémon Emerald Seaglass v3.0 (by Nemo622), plus quality-of-life and balance
changes that work in every save. You can play it as normal Seaglass and ignore both modes.

## Quick reference

| I want to... | Do this |
|---|---|
| Turn on Character Mode | Bedroom cheat device (or the clipboard on the left wall of the Oldale Town Mart) > Yes > type the character's code, for example `Cynthia` |
| Turn on Solo Mode | Same place > Yes > type `SOLO` and a National Pokédex number, for example `SOLO25` for Pikachu |
| Type numbers on the code screen | Press SELECT twice to reach the symbols page |
| See my roster | With Character Mode on, use the cheat device or clipboard again > View roster |
| Change character | Same menu > Character code > type another code |
| Turn Character Mode off | Same menu > Character code > `CMDBGOFF` |
| Heal anywhere | START > EXTRAS > HEAL PARTY |
| Open the PC anywhere | START > EXTRAS > PC |
| Change the EXP rate | START > EXTRAS > EXP RATE (x0.5, x1, x1.5, x2 or x3) |
| Relearn a move | The Move Tutor in his house in Fallarbor Town, free |
| Get egg moves | The same Move Tutor: egg moves are listed after the level-up moves |
| Find move tutors | See the list under "Getting the most out of it" |
| Evolve a trade Pokémon alone | Linking Cord from the evolution stall in Sootopolis City; Kadabra, Machoke, Graveler and Haunter also evolve by level |
| Buy evolution items | Market stall in Slateport City, Herbs and More Shop in Lavaridge Town, evolution stall in Sootopolis City |
| Use HMs | Have the HM and the right badge. No Pokémon needs to know the move |
| Turn battle animations back on | START > OPTION > Battle Scene |

## Install and update

You need your own copy of Seaglass v3.0. The patch works on exactly one file:

- Base ROM: Pokémon Emerald Seaglass **v3.0**, 16 MB (the patched ROM is 32 MB)
- SHA-1 `b9f4d332d30fc88c379f9e037f9eae3b2755ead4`, CRC32 `14465A33`
- Patch: `seaglass_cm.bps`

Apply the patch with any BPS patcher, such as Floating IPS (Flips) or the online RomPatcher.js, then open the result in a GBA
emulator.

**Updating a save you are already playing**

1. Save **inside the game** (START > Save). Savestates don't carry over to a new build.
2. Keep a copy of your old ROM and its `.sav` file.
3. Patch a clean base ROM again with the new patch. Never patch an already patched ROM.
4. Give the new ROM the **same file name** as the old one, in the same folder, so the emulator finds your `.sav`. On My Boy!
   you can instead copy the `.sav` and rename the copy to match the new ROM.
5. Open the ROM and choose Continue.

An existing save can start Character Mode or Solo Mode at any time. Only the starter kit (shoes, bike, charms) and the
"animations off" default need a new game.

## Three ways to play

### Character Mode
Play as a trainer from the games or the anime and use only the Pokémon that character really had.

1. In your bedroom, stand below the **cheat device** on the desk, face up and press A. The clipboard on the left wall of the
   Oldale Town Mart does the same thing: stand next to it and face left.
2. Answer Yes to "Enter a Character Mode code?".
3. Type the character's name without spaces or punctuation (`Red`, `LtSurge`). Capitals don't matter. The screen says "Enter
   Gift Code:", and that is the right one.
4. You get a message with the character's name and their signature Pokémon.

There are 114 characters. The codes are in the README, and `ROSTERS.md` shows who has what. When you switch it on, party
Pokémon that are not on the roster move to the PC.

### Solo Mode
Pick one Pokémon and go through the game with only its family.

1. At the same cheat device or clipboard, answer Yes and type `SOLO` plus the National Pokédex number.
2. Choose the form from the list. B cancels.
3. The Pokémon you had go to the PC, and your pick joins at Lv. 5.

Seaglass has 430 of the numbers. `docs/SOLO_DEX.md` lists them all.

- **Only your Pokémon's family fights.** Every evolution, pre-evolution and form counts as family. Other Pokémon can
  ride along in your party, but they can't be sent out and gain no EXP. If the family is defeated, you black out.
- **Every wild catch succeeds**, whatever the species, ball or HP.
- **Gifts go to the PC**, including Daycare eggs and Pokémon from in-game trades. You can withdraw them.
- **Double battles:** a trainer who uses two Pokémon at once is fought one at a time if you have only one family member able
  to fight. If two trainers spot you together, your family member fights both alone.
- If nobody from the family can fight, your whole party is used, so you can't get stuck. Safari Zone, link, Battle
  Frontier and tutorial battles also use the whole party.

Solo Mode and Character Mode can't be on together. Solo Mode **can't be changed or turned off** later in that save.

### Neither
Don't enter a code. You still get everything in the next section.

## Changes in every save

- START > EXTRAS: free full heal, PC, and EXP rate. Heal and PC appear once you have a Pokémon.
- New games start with the Running Shoes, Mach Bike, Shiny Charm, Oval Charm and Exp. Share. Rydel will swap the bike.
- The Exp. Share gives EXP to the whole party.
- TMs can be used again and again.
- The Move Tutor in Fallarbor Town is free, shows **every** level-up move whatever the Pokémon's level, and adds its egg moves.
- The Battle Frontier move tutors cost 0 BP.
- The HP bar moves instantly. New games start with battle animations off.
- **Stronger moves.** Every official move has the best power, accuracy, PP, effect chance and priority any Pokémon game gave
  it, and its newest type. Nothing the hack had already made better was lowered.
- **Pokémon Legacy balance pass.** Weak Pokémon got better stats and abilities, many level-up moves come earlier, many
  Pokémon have new level-up moves, TMs and egg moves, and some evolve sooner. Nothing was taken away.
- **Critical hits.** 25 classic high-critical moves (Slash, Karate Chop, Razor Leaf, Stone Edge, Leaf Blade...) now crit much
  more often.
- **Surf hits only the foes** in double battles, not your partner.

## Changes only with Character Mode on

- Pokémon on your roster are always caught, with any ball. Pokémon off the roster can't be caught at all.
- A wild Pokémon off your roster says "It is not on your roster." when it appears, so you don't waste a ball.
- About 1 wild encounter in 10 is a Pokémon from your roster, at a stage that fits the level. It says "destined for" your
  character.
- If your character has a legendary, it has a 1% chance to appear in wild encounters until you catch it.
- Gifts off your roster go to the PC. In-game trades for a Pokémon off your roster are declined.
- Taking an off-roster Pokémon out of the PC sends it back when you close the PC. The PC won't let you put away your last
  roster Pokémon that can fight.
- You look like your character in everything you do: walking, running, on both bikes, surfing, diving, fishing, using a field
  move, and in battle, where your character throws the ball.
- Your trainer card, the Frontier Pass, the cable car, the Hall of Fame, the end credits and the start of an Elite Four or Champion
  battle show your character too.

## Getting the most out of it

**Moves**
- Go to the Fallarbor Town Move Tutor as soon as you can reach the town. Because he teaches any level-up move at any level, a
  low-level Pokémon can learn its best late move straight away. Egg moves are at the end of the list.
- These tutors each teach one move, once: Rollout (Mauville City), Mimic (Lavaridge Town), Metronome (Fallarbor Town), Fury
  Cutter (Verdanturf Town), Swagger (Slateport City), Sleep Talk (Fortree City), Substitute (Lilycove City), Dynamic Punch
  (Mossdeep City), Double-Edge (Sootopolis City) and Explosion (Pacifidlog Town).
- The two Battle Frontier tutors teach moves like Ice Punch, Swords Dance, Body Slam and Thunder Wave, now for
  0 BP.
- 155 species can learn more TMs, HMs or tutor moves than before, so check your party again when you pick up a TM.

**Evolution**
- Slateport City, a market stall: Fire, Water, Thunder, Sun and Moon Stone.
- Lavaridge Town, Herbs and More Shop: Leaf, Ice, Dusk, Dawn and Shiny Stone.
- Pacifidlog Town, the apple seller: Sweet, Tart and Syrupy Apple.
- Sootopolis City, the evolution item stall: everything above plus the Linking Cord, Metal Coat, King's Rock, Dragon Scale, Upgrade, Protector,
  Electirizer, Magmarizer and more.
- Machoke and Graveler evolve at Lv. 38, Kadabra and Haunter at Lv. 42, so you don't have to wait for Sootopolis City.

**Building a team**
- With Character Mode on, any grass can give you roster Pokémon. If you are missing one, keep walking in an area whose levels
  suit you.
- Unsure what to save a ball for? The line at the start of the battle tells you.

## Good to know

- "Enter Gift Code:" on the Character Mode keyboard is normal. The game's own word-picker gift screen is a different one.
- 79 characters are not offered because Seaglass's Pokédex has too few of their Pokémon. Their codes are refused.
- Seaglass has no Gible, so Sycamore starts with another Pokémon.
- If your first Pokémon is an off-roster gift, it becomes your character's signature Pokémon. Its nickname or first moves may
  still belong to the old species.
- Eggs always join your party; an off-roster Pokémon goes to the PC after it hatches. If the only other party member is
  off-roster, closing the PC can leave you with just the egg.
- Pokémon you already own keep their old stats until the game recalculates them: level them up, or put them in the PC and take
  them out again.
- Double-check the National number for Solo Mode. A Pokémon Seaglass doesn't have gives the "invalid code" message.

## Full change lists

| What changed | Contents |
|---|---|
| [Moves](changes/MOVES.md) | 506 moves with new power, accuracy, PP, effect chance, priority or type; 25 that work differently; high-critical moves |
| [Abilities](changes/ABILITIES.md) | 18 abilities that work differently; 92 Pokémon with new abilities |
| [Pokémon](changes/POKEMON.md) | everything new per Pokémon, in one entry each (414 Pokémon) |
| [Evolutions](changes/EVOLUTIONS.md) | 6 new ways to evolve, 10 earlier evolution levels |
| [TMs, tutors and egg moves](changes/TMS_AND_EGG_MOVES.md) | 235 new TM / tutor pairings, 875 new egg moves |
