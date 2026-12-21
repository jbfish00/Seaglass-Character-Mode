# Solo Mode (2026-12-05)

A third way to play beside Character Mode and the plain game. Pick **one Pokémon by its national Pokédex number**,
get it at **Lv. 5**, and only that Pokémon's family may battle. Rulings: `Character Hacks/game_plans/SOLO_MODE_PLAN.md`
section 0. Every number and form: [`SOLO_DEX.md`](SOLO_DEX.md) (generated; 430 numbers, 499 entries).

## How to play

At **either code terminal** (the cheat device in your bedroom, or the clipboard in the Oldale Town Mart; both run the
same entry script), answer Yes to "Enter a Character Mode code?" and type **`SOLO`** followed by the number, e.g.
**`SOLO25`** for Pikachu (case does not matter; the digits are on the symbols page: press SELECT twice from the letter
page). A list of that number's entries opens (a list even for one; forms such as Raichu / Raichu-Alola); A picks one,
B cancels. Then:

- "Solo Mode is on!", and **the Pokémon you have go to the PC** (the chosen Pokémon replaces the starter, ruling 5;
  from the bedroom, before Birch's starter, there is nothing to send). You can withdraw them later.
- The chosen Pokémon joins the empty party at Lv. 5 (the usual "received" message and nickname prompt).

The code is refused while Character Mode is on, and once Solo Mode is chosen (one mode per save). A number Seaglass does
not have (its dex is curated: 430 numbers, e.g. no Gen 4 species) gets the game's own "invalid code" answer.

## Rules in play

- **Only the family battles.** The family is every evolution and pre-evolution and every form. Each battle is given a
  party of just the family's non-egg members, in party order. Other Pokémon you carry can't be sent out or switched in
  and gain no EXP. If the family is defeated you black out. After the battle every Pokémon is back in its own slot, and
  a Pokémon that levelled up evolves in its own slot.
- **Every wild catch is guaranteed**, any species, any ball, any HP. A catch joins the party (the PC when it is full).
- **Gifts go straight to the PC** (withdraw them later). The first Pokémon, into an empty party, still goes to the party.
  This includes **Daycare eggs** and the Pokémon you receive in an **in-game trade** (2026-12-11, ruling 2026-12-08); a
  party left with only one Pokémon keeps it.
- **Double battles:** a one-trainer double with fewer than two family members able to fight is fought as a single
  against the same team. When **two trainers spot you at once**, the family still fights alone, **one against two**
  (2026-12-11, ruling 2026-12-08: the Unbound / Radical Red rule for every GBA hack).
- Link and recorded battles, the Safari Zone, the Battle Frontier facilities, Trainer Hill, the secret bases, Wally's
  and the e-Reader battles keep the whole party. If no family member in the party can fight, a battle uses the whole
  party rather than starting with nothing to send out.
- Battle-only forms (Castform's three weather forms here) can't be picked. Seaglass has no Megas. They still count as family.
- Character Mode is off in a Solo save: no roster, roster screen, wild-intro roster line or roster encounters.
  Everything that applies to every save still does (EXP rate, Extras, free tutors, HMs).

- **Blacking out** in a Solo battle (seen live 2026-12-20, `run_solo_live.sh` white / white_off / white_ctl): when the
  family faints the battle ends as a loss. The other party members are never sent out, everyone is back in their own
  slot and the party is healed. With Solo off the same party sends out the next Pokémon instead.

- **Evolving after a Solo battle** (seen live 2026-12-20, `run_solo_live.sh` evo / evo_off / evo_ctl): a Caterpie in party
  slot 1, one EXP point short of Lv7, wins a wild battle as the only family member (it is slot 0 of the battle's party).
  After the battle the real slot 1 evolves into Metapod and the lead (slot 0) is untouched: `CM_SoloFinishBattle` moves the
  level-up bits from battle slots to real slots. The `CM_SOLO_OLD_EVO` build leaves the bits on battle slots, so the
  game checks slot 0 instead and Caterpie stays Caterpie (the control fails). With Solo off, slot 1 is Metapod exactly
  when it reached Lv7. The test re-encodes the party mon with `mon_decrypt.lua`'s `M.edit` (decrypt, edit, checksum,
  re-encrypt).

Not seen live: a real two-trainer encounter on the map (the 1-vs-2 layer forces the flag on a wild battle), a hack-specific multi battle.

## Code

| piece | where |
|---|---|
| state | var **0x40E0** = the chosen species (0 = off); 0x40E1 / 0x40E3 hold the battle copy's pointer for one battle (0x40E1 also carries the picked number's index from the code to the list). **Not 0x40E6-0x40EB / 0x40F1**: the base ROM's native function at 0x0821486C (called from 0x08212FB8, table 0x08A450BC) zeroes those seven counters, which erased the first draft's VAR_SOLO five frames after a pick (found by the live pick layer; the map-walk audit only sees script users). CM owns 0x40E4 / 0x40E5 |
| tables | `tools/character_mode/emit_solo_tables.py` (a donor tool) with `emit_species_db.py` -> `data/solo_tables.json`, `data/species_db.json`: national numbers by species NAME (the species table's `+58` field is this hack's own regional dex), families from the evolution data (`+152`), battle-only forms from the flags word (`+136`) and constant names |
| code | `src/solo_mode.c`, its own unit at 0x08F44000; tables from 0x08F46000; the pre-script at 0x08F4A000 (injector section "Solo Mode") |
| CM shim | untouched: Solo retargets the hook WORDS that point at it and calls the shim's function from its own |
| code entry | the entry script's `callnative CM_MatchCode` operand -> `CM_SoloMatch` (CM's matcher, then `SOLO<n>`), and its `goto <tail>` operand -> the Solo pre-script (VAR_RESULT 3 pick / 4 refused, else CM's tail). Word edits only: `naming_open.ss` pins the entry blob's bytes |
| battle start | the 9 `CB2_InitBattle` pool words -> `CM_CB2_InitBattle`: the original, then the family copy |
| battle end | `HandleEndTurn_FinishBattle`'s `FreeResetData_ReturnToOvOrDoEvolutions` pool word (0x08086414, the only literal) -> `CM_SoloFinishBattle` |
| catch | the catch-odds veneer's word -> `CM_SoloCatchOddsStub` (r9 = r3 = 255 and the replaced `cmp r3,#254` re-run, else CM's stub) |
| gifts | the catch / gift trampoline's word -> `CM_SoloGiveGate`; the 49 native-give `callnative` operands -> `CM_SoloGiveNative` |
| Daycare egg | `gSpecials[0xBB]` (table 0x0826DD68; EggHatch is 0xC5, the reference's -10 rule) GiveEggFromDaycare 0x080F5121 (a thunk to `_GiveEggFromDaycare(sb1 + 0x2700)`) -> `CM_SoloGiveEgg`: the original, then the new last slot to the PC |
| in-game trades | each of CM's 4 trade wrappers ends `special 0x100; special 0x101; waitstate; goto <resume>`: that goto's word -> a Solo stub `callnative CM_SoloTradeToPC; goto <resume>`, which boxes party slot `gSpecialVar_0x8005` (0x020055E2, the traded slot) |
| 1-vs-2 | `CM_CB2_InitBattle` no longer keeps the whole party for a two-trainer battle with one family member; the engine's SetBattlePartyIds gives player battler 2 the copy's empty slot 1 (absent) |

Controls: `CM_NO_SOLO=1` builds `build/seaglass_cm_nosolo.gba`, the previous release byte for byte (`e60e6576`). Solo is
the newest tier: every older tier's control (`CM_NO_LEGACY_EFFECTS`, `CM_NO_LEGACY_FORMS`, `CM_NO_COMPAT`, `CM_NO_LEGACY`,
`CM_NO_BEHAVIOUR`, `CM_NO_MOVEBEST`) drops it too, so each still equals its own previous release. Live-layer controls
(never shipped, own ROM / report names): `CM_SOLO_OLD_GIFTS=1` -> `seaglass_cm_oldgifts.gba` (the egg / trade wrappers do
nothing extra), `CM_SOLO_OLD_TWO=1` -> `seaglass_cm_oldtwo.gba` (two trainers keep the whole party).

## Verified

- Static: `tools/tests/check_solo.py`, 14 checks and 12 tampers, plus `solo_off_view(shipping ROM)` equal to the
  `CM_NO_SOLO` build byte for byte. `verify_artifacts.py`, `check_legacy`, `check_compat`, `check_forms`,
  `check_effects` and `check_behaviour` read the shipping ROM through that view (each negative-tested: a stray byte
  fails them all).
- Live (`tools/tests/run_solo_live.sh`, run by `run_tests.sh` Layer 15; every layer also runs on the `CM_NO_SOLO`
  build, where it fails; breakpoints on Solo's own functions prove which path ran):
  - `SOLO25` typed at the real code screen (letters, SELECT x2, digits) -> the list -> Pikachu Lv. 5 alone in the
    party, the earlier Pokémon in the PC (saves `tools/savestates/solo_active.ss`, the gift layer's start);
    `SOLO25` with Character Mode on is refused (nothing changes, the list never runs); `SOLO387` (Turtwig, not in
    Seaglass) gets the game's answer and never reaches the list
  - battle: party [Torchic, Pikachu] with Pikachu chosen: the wild battle's party is Pikachu alone, Pikachu is sent
    out, and after running the party is [Torchic, Pikachu] again (control, Solo off: Torchic is sent out)
  - catch: Character Mode off, a full-HP wild Zigzagoon on a seed that breaks out: odds 255, caught on the first throw
  - gifts: a native give through a real give site's word sends the Hoppip to the PC (Solo off: it joins the party)
  - Daycare egg (2026-12-11): both Daycare slots filled, the clipboard runs `special 0xBB`: the egg goes to the PC (Solo
    off: it joins the party; the `CM_SOLO_OLD_GIFTS` build fails)
  - in-game trade (2026-12-11): party [Pikachu, Pikachu], `setvar 0x8005, 1` + the function the wrappers' stub calls:
    slot 1 goes to the PC; a lone Pokémon is never moved; the `CM_SOLO_OLD_GIFTS` build fails
  - 1-vs-2 (2026-12-11): the battle layer with BATTLE_TYPE_TWO_OPPONENTS set while Solo decides: Pikachu alone is still
    fielded; the `CM_SOLO_OLD_TWO` build keeps the whole party and fails
