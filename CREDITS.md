# Credits

## Donor art

- **Pokemon Ash Gray** (FireRed hack) by **metapod23** — anime-character
  trainer sprites (Jessie & James duo, Ritchie, Tracey, Duplica, Todd,
  Giselle, A.J., Otoshi, Samurai, Damian, Gary, Orange Islands leaders
  Cissy/Danny/Rudy, Jessiebelle, anime-style Brock/Misty/Oak/Giovanni) and
  Ash player art (overworld sets + back sprite). Ripped from a locally-built
  copy (BPS patch applied to a source-built clean FireRed). Non-commercial,
  patch-only distribution, with credit — per ROM-hacking community norms.
- Character Pokemon rosters compiled from **Bulbapedia**
  (https://bulbapedia.bulbagarden.net), CC BY-NC-SA.

(When ROWE-tree donor art is eventually shipped here, carry over ROWE's
`CREDITS_CHARACTER_MODE.md` donor list: pret/pokefirered,
sinnoh-remakes/pokeemerald-platinum, PokemonHnS-Development/pokemonHnS,
DiegoWT's Gen5-style resource, StreakOfSprites' Ash sheet.)


## Overworld sprites now in the patch (added 2026-10-03)

Since 2026-10-03 the player's walk/run sprite follows the chosen character. The
98 sheets used come from `sprites/ow_player/` (ROWE's built player-grade sheets,
vendored by `tools/character_mode/import_ow_sheets.py`); their donors are the
ones credited in this file (Emerald Rogue with its full credits roll, Team
Aqua's Asset Repo, kalarie, and the ROWE project's own sheets from
pokefirered, pokeemerald-platinum, pokemonHnS, DiegoWT and StreakOfSprites).
Brendan and May use Seaglass's own player sprites, referenced, not copied.

## Emerald Rogue — trainer, back and overworld sprites (added 2026-07-25)

Staged in `sprites/donors/rogue/` — 294 sprites covering 160 Character Mode
characters (149 trainer front pics, 133 overworld sheets, 12 battle back pics),
filtered from a 531-file harvest down to characters actually on the roster.

- **Source**: https://github.com/Pokabbie/pokeemerald-rogue, branch `vanilla`,
  commit `79c1df5f8a2ebb423c7a48d29de0cf21ef5783e7`, fetched 2026-07-25.
- **Format**: converted from the repo's PNGs by `tools/png_to_gba.py` into
  `.4bpp` + `.gbapal` and LZ77 (BIOS type 0x10) streams of each. Every blob was
  round-tripped through the decompressor before staging.
- **Licensing**: the repository has **no LICENSE file**. Its in-game credits
  roll is the only attribution trail that exists, and it maps no artist to any
  individual file — so the **whole list travels with any subset of the art**.

**"Additional Sprites" — Emerald Rogue credits roll, reproduced in full:**

AveonTrainer · PurpleZaffre · UlithiumDragon · HighNoonMoon · xDracolich ·
ZacWeavile · Gnomowladny · Beliot419 · Brumirage · Kyledove · Kymotionian ·
cSc-A7X · 2and2makes5 · Pokegirl4ever · Fernandojl · Silver-Skie · Kid1513 ·
TyranitarDark · Getsuei-H · Milomilotic11 · Kyt666 · kdiamo11 · Chocosrawloid ·
SyleDude · Gallanty · Gizamimi-Pichu · princess-phoenix · LunarDusk6 ·
Larryturbo · Kidkatt · Zender1752 · SageDeoxys · Lasee0 · Ezerart · Wolfang62 ·
DarkusShadow · Anarlaurendil · Lasse00 · shaderr31 · CarmaNekko · EduarPokeN ·
TintjeMadelintje101

Plus the Emerald Rogue project itself (Pokabbie) for assembling and converting
the set.


## Team Aqua's Asset Repo, pokemonHnS, pokeemerald-platinum (added 2026-07-25)

Three more donor sets staged alongside `rogue/`, converted by
`tools/png_to_gba.py` and filtered to characters on the Character Mode roster.

### `sprites/donors/taar/` — 251 sprites, 92 characters
- **Source**: https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo, branch
  `main`, commit `36b619ecd1d2df95212b375c95803af78414f78a`, fetched 2026-07-25.
- **Licence** (repo README, verbatim): *"This is a collection of free to use
  assets that are intended to be used for Generation 3 Pokémon decomp hacking...
  All assets are both free to use and edit by default, but if any assets
  specifically mention not being free to edit, please respect the author's
  wishes... provided they are submitted alongside credit to their original
  creator."*
- **Attribution is per-author and mandatory.** The second path element of every
  upstream file IS the author — `Trainer Back Sprites/yoshord/…` is yoshord's
  work. `harvest_index.json` in the staged directory preserves each file's
  original path, so the author is always recoverable. Named contributors whose
  work is staged here include **yoshord** (Lance back, 64x384 six-frame — his
  README ships the matching `sAnimCmd_Lance_Back[]`), **ShinyDragonHunter**
  (Blue/Gary back, 64x320), **spilledpizza** (Prof. Rowan overworld, Cynthia
  mugshot), **Phantomony** (Archie mugshot), **mudskip** (Phoebe back),
  **Kalarie** (anime front pics), **Ringloom** (HGSS Lyra), **kwenio**, **Lhea**,
  **KyuZee**, **hyo**, **Solo993**.
- Aggregate folders re-credit upstream creators per subfolder — read the
  author's own README before shipping any single sprite.

### `sprites/donors/hns/` — 41 sprites, 30 characters
- **Source**: https://github.com/PokemonHnS-Development/pokemonHnS, branch
  `main`, commit `751823abaf677020bcd72c45fe3e7cb2b8a576e4`.
- HGSS-style 64x64 front pics; covers **Lance, Blue, Misty, Brock**, Red, Karen,
  Clair, Giovanni, Sabrina and the Johto/Kanto leaders and Elite Four.
- **Licence**: no LICENSE file. README, verbatim: *"it's also completely open
  source, and is intended to be a base for a new generation of Johto rom
  hacks"* / *"If you'd like to improve, expand upon, or make your own version of
  HnS, feel free to take advantage of the open source!"*
- **Sprite credit** (flat, no per-file attribution available):
  **Cesare_CBass, AveonTrainer, PurpleZaffre, BatimaTheBat**.

### `sprites/donors/platinum/` — 49 sprites, 36 characters
- **Source**: https://github.com/sinnoh-remakes/pokeemerald-platinum, branch
  `master`, commit `09091ed1d8c07c3353608ac91603ac59ab41fc70`.
- Covers **Cynthia**, **Cyrus**, Dawn, Lucas, Barry, Bertha, Lucian, Volkner,
  Candice, Maylene, Fantina, Roark, Byron, Crasher Wake, Mars/Jupiter/Saturn.
- **⚠️ Weakest attribution of the three.** No LICENSE, no asset licence, and no
  per-sprite attribution at all; the README is the inherited RHH one
  (*"If you use pokeemerald-expansion, please credit RHH (Rom Hacking
  Hideout)."*). It is a fan remake, so some art may be third-party redistributed
  without individual credit. **Prefer the TAAR version of a character where one
  exists with a named author**, and treat this set as the fallback for the
  Sinnoh cast.


## Pokesho, kalarie, LouLilie — anime and rival art (added 2026-07-25)

### `sprites/donors/pokesho/` (27 front pics) and `sprites/donors/pokesho_field/` (19 frames)
- **Source**: ポケしょ / Pokesho, by ポケモア (Pokemore) — http://www.pokesho.com
  **Both galleries are retired from the live site**; retrieved from the Wayback
  Machine capture of **2018-08-15** (bulk archives `img_zip/icon_battle.zip` and
  `img_zip/f_chara.zip`), 2026-07-25.
- **Licence, verbatim from the archived gallery**:
  「GBA風トレーナードット絵を展示しています。**フリー素材になります**。」
  ("GBA-style trainer pixel art is exhibited here. **These are free
  materials.**") and 「すべて64×64サイズ。透明色合わせて最大16色です。
  **素材としての使用も可能です**。」 Site FAQ: 「素材もらってもいいですか！？」→
  「**どうぞどうぞ！！**」 ("May I take the materials!? — **Please, go right
  ahead!!**")
- **Credit as**: 「ポケしょ / Pokesho（ポケモア）」
- **Ethical note kept deliberately**: the permission above was granted while the
  galleries were published, and the author has since retired them, stating he
  removes work he considers lower quality. This art is used on archived
  permission. If he ever asks for it to be withdrawn, honour that.
- `pokesho_field/` is **reference-only** — 16x22 single front-facing frames, not
  tile-aligned and not injectable without someone drawing the side and back
  frames. Staged because it is the only existing GBA-style art for **Paul,
  Zoey, Nando** and a **solo James**. See that directory's README.txt.

### `sprites/donors/kalarie/` — 69 anime overworld sheets
- **Source**: kalarie, PokéCommunity thread 407124 ("Fire Red Overworld Sprite
  Resource"), anime section. 144x32 (one 160x32) nine-frame FireRed NPC sheets.
- **Licence, verbatim**: *"You're free to use any of these sprites in your hack,
  that's the whole purpose of this resource. Be sure to give proper credit
  though."*
- **Credit**: **Kalarie** (all anime sprites); **Pokesho** (various first frames
  — kalarie animated Pokesho's front frames into full sheets, and says so).
- **Technical caveat**: these do not all fit FireRed's default palettes and need
  Navenatox's Dynamic Overworld Palettes patch.
- **Identification caveat**: the sprites are unlabelled at source. Only
  **Misty, Brock, Jessie and James** are confidently matched to roster
  characters; the other 65 are staged honestly as `anime_npc_*` rather than
  guessed at. `CONTACT_SHEET_front_frames.png` is included for a human ID pass.

### `sprites/donors/loulilie/` — 4 sprites
- **Source**: LouLilie, DeviantArt — "FRLG Rival Green as Player" and "FRLG
  Player Blue LGPE Design".
- **Licence, verbatim**: *"Feel free to use in your projects with credit!"*
- **Credit**: **LouLilie**
- Provides a second **Blue/Gary back pic** (64x320, 16 colours) extracted from a
  pixel-perfect 2x sheet, alongside the TAAR/ShinyDragonHunter one. One
  documented judgement call: the five aligned frames span 68px, so the window
  chosen keeps four frames pixel-complete and clips only the tip of a thrown
  Poké Ball leaving frame 4 — which is how FRLG back pics behave anyway.

---

## MrDollSteak's thread — Lillie (added 2026-07-29)

One front pic, staged as `sprites/donors/dollsteak/`.

- **Source**: MrDollSteak's "The DS-Style 64x64 Trainer Sprite Resource",
  PokeCommunity thread 308798. The sprite was contributed to that thread by
  **Shinya-kun & Mika-kun**.
- **Licence, verbatim** (thread OP, MrDollSteak): *"you **ARE** allowed to use
  these for your hack, this is the entire point of the resource! Just make sure
  you credit this thread if you do use any of the sprites."*
- **Credit**: **Shinya-kun & Mika-kun** (the sprite) and **MrDollSteak** (the
  resource thread the grant comes from).
- ⚠️ **The grant is the thread OWNER's, not the contributor's.** The thread's
  stated purpose is a shared free-to-use resource and the sprite was posted into
  it, so the grant reasonably reads as covering it — but that inference is ours.
  Same judgement class as the Pokesho set above. **If either artist asks for
  withdrawal, honour it.**
- The PNG was indexed by this project from the forum CDN's re-encoded truecolour
  copy (the contributor's own indexed attachment is HTTP 403 and absent from the
  Wayback Machine). The conversion is lossless, not a quantisation — the source
  holds exactly 16 distinct fully-opaque colours, and the converter asserts that
  rather than guessing. `lillie_rgba_source.png` is the unmodified download,
  kept so the conversion stays auditable.

### Also 2026-07-29 — five sprites that were already credited here

**Ghetsis, Kiawe, Lana** and **Mallow** (Emerald Rogue) and **Thorton** (Team
Aqua's Asset Repo, artist **BrandonXL**) were staged the same day. They are from
the same upstream commits as the sets already credited above — the 2026-07-25
staging pass simply missed them — so no new credit is owed, and the existing
Emerald Rogue and TAAR sections cover them. Noted so the additions are not
mistaken for new sourcing.

⚠️ Before this pass **no character whose display name ended in "(anime)" had a
portrait in any repo**: `slug("Kiawe (anime)")` is `kiawe_anime`, which can never
match the staged `kiawe_front`. All four sat in the sprite manifest's `missing`
list looking like an art gap when it was a matcher gap. Fixed in
`emit_sprite_table.py`.

## Wolfang62 — professor portraits (added 2026-10-02)

**Artist: Wolfang62** — https://www.deviantart.com/wolfang62

### `sprites/donors/wolfang62/` — 9 sprites

From Wolfang62's **"All Professors"** sheet (DeviantArt, 2021-07-16,
https://www.deviantart.com/wolfang62/art/All-Professors-885889095). Each
professor was cut out of the sheet and placed, unscaled, on a 64×64 portrait
canvas: Oak, Elm, Birch, Rowan, Juniper, Sycamore, Kukui, Magnolia, Sonia.
Magnolia and Sonia had one or two near-identical shades merged to fit the GBA's
15-colour limit; everything else is pixel-identical to the original. Used with
the artist's permission. Thank you, Wolfang62.

## Emerald Enhanced — Aether family and Lucy (added 2026-10-02)

**Enhanced Projects** — https://github.com/Enhanced-Projects/Emerald-Enhanced
(commit `8feeffde06a160c3f7a0e94689c0fd2ed13214f7`)

### `sprites/donors/emerald_enhanced/` — 11 sprites

Front pics of Lusamine, Gladion, Lillie and Lucy; back pics of Gladion, Lillie
and Lucy; overworld sheets of Lusamine, Gladion, Lillie and Lucy. Byte-identical
to Emerald Enhanced's own files. Used with the permission of Enhanced Projects,
whose README asks for it ("We rarely decline such requests, we just need to know
who is using what").

## Generated overworld sheets (2026-10-10, `sprites/ow_player/gen_*`)

Made in the Character Hacks workspace (`game_plans/ow_generated/`) for characters with no
player-grade sheet. Most are base edits (recoloured and reshaped) of Gen 3 sheets already shipped
here; Red, Leaf, Brendan, May and Gary come from the official player graphics. Outside art used:
- **Alain**: "Pokemon Trainer Alain in Gen. 3 Style" by RichardPT (DeviantArt), sprite credited
  to Derlo (Pokemon Stone Dragon 2).
- **Tobias** and **Sawyer**: downscaled from vitorluiscolnago's "TOBIAS" and "SAWYER" sheets (DeviantArt).
- **Lysandre**: PizzaSun's "Lysandre Gen IV Pokemon Sprite Sheet" (DeviantArt; base Zender1752) at its original 1x size in a 32x32 sheet; only the palette was reduced to 15 colours (2026-10-21).
- **Ritchie, Paul, Zoey, Nando**: the standing-south frame is Pokesho's field frame.
Pokemon Showdown trainer sprites, Zender1752 and ShiningStar5022 fan sprites were references only.

<!-- sprite round 2026-12-22 -->
## Sprite round 2026-12-22 (added 2026-12-23)

Trainer pictures and walking sprites added or replaced in this round. Where the source is Pokémon Showdown, its trainer index asks
for credit to the artist and for no edits without permission; reducing a picture to 64x64 and 15 colours is an edit, done on the
project owner's decision and listed for the permission requests. A character this hack does not offer may be listed too.

### Trainer pictures (`cm2026`)

- **Brumirage**: Adaman, Akari, Cogita, Irida, Lian, Magnolia, Rei, Rose, Sonia, Volo, Zisu. https://play.pokemonshowdown.com/sprites/trainers/ (11 files). Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **Game Freak**: Anabel, Archie, Brandon, Greta, Maxie, Noland, Spenser, Tate, Tucker. https://github.com/pret/pokeemerald/blob/master/graphics/trainers/front_pics/ (9 files). Terms: official Emerald sprite
- **kyledove**: Beni, Elm, Kamado, Laventon, Rowan, Sada, Sycamore, Turo. https://play.pokemonshowdown.com/sprites/trainers/ (8 files). Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **Character Mode project**: Cerise, Chloe, Goh, Nando, Tobias, Trip, Zoey. Terms: ours
- **the artist credited elsewhere in this file for the earlier picture**: Drew, James, Jessie, Lysandre. Terms: as stated there
- **Game Freak (official sprite)**: Colress, Dahlia, Ingo. https://play.pokemonshowdown.com/sprites/trainers/ (3 files). Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **Game Freak**: Birch, May. https://github.com/pret/pokeemerald. Terms: none stated
- **Game Freak (no fan artist named in the Showdown index)**: Juniper, Liza. https://play.pokemonshowdown.com/sprites/trainers/ (2 files). Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **RichardPT (page credits Derlo, Pokemon Stone Dragon 2)**: Alain. https://www.deviantart.com/richardpt/art/Pokemon-Trainer-Alain-in-Gen-3-Style-897523780. Terms: none stated; credit
- **not named in the Showdown index**: Ash. https://play.pokemonshowdown.com/sprites/trainers/ash.png. Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **Gnomowladny**: Guzma. https://play.pokemonshowdown.com/sprites/trainers/guzma.png. Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **kwenio**: Kris. https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo (Trainer Front Sprites/kwenio/kris.png). Terms: TAAR: free to use and edit
- **myrmidon-mage (height edit by us)**: Paul. https://www.deviantart.com/myrmidon-mage/art/Pokemon---Paul-DPP-sprite-167643201. Terms: free to use with credit
- **Beliot419**: Plumeria. https://play.pokemonshowdown.com/sprites/trainers/plumeria.png. Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **Beliot419 (height edit by us)**: Samson Oak. https://play.pokemonshowdown.com/sprites/trainers/samsonoak.png. Terms: Showdown trainer index: "Credit must be given to the appropriate artist if used elsewhere. DO NOT EDIT without permission." Permission not asked yet.
- **darkgaara736**: Sawyer. https://www.deviantart.com/darkgaara736/art/Shota-Sawyer-627513566. Terms: none stated; credit

### Walking sprites

- **Zender1752**: Adaman, Akari, Chloe, Goh, Leon, Lusamine, Nemona, Rei, Rose, Sada, Siebold, Sycamore, Turo, Volo, Wikstrom. https://www.deviantart.com/zender1752/art/ (15 files). Terms: no licence stated on the page; credit Zender1752
- **Game Freak**: Dahlia, Darach, Hilbert, Ingo, Juniper, Karen, Thorton, Will. local files: Pokemon Black 2/ (2 files). Terms: official game art
- **R.O.W.E. team**: Kiawe (anime), Lana (anime), Lillie (anime). R.O.W.E. 2.1 sheet, ROWE2-Character-Mode/sprites/ow_player. Terms: credited already in ROWE2
- **Character Mode project**: Nando (base: current sheet, stray pixels removed), Samson Oak (base: current sheet, stray pixels removed). Terms: ours
- **ShiningStar5022, from sheets by Silentninja, Previous (TSR) and Furs the Fox**: Mallow (anime), Plumeria. game_plans/ow_generated/refs_dl/audit_2026-10-10/_shiningstar5022_sm_sheet.png. Terms: "Credit all if used"
<!-- /sprite round 2026-12-22 -->

<!-- player art 2026-12-25 -->
## Player sprites for everything you do, drawn like Seaglass (2026-12-25)

`sprites/ow_player/` was redrawn to match Seaglass's own player sprites: the walking and running sheets are the sheets credited in this file, cut down to Seaglass's colours, outlines and size, and the frames for riding, surfing, diving, fishing and using a field move put that character's head and colours on Seaglass's own player frames. The method and per-character settings are in the workspace (`game_plans/art_gaps_2026-12-25/gbc_style/`).

## Battle back sprites (2026-12-25)

`sprites/back/` holds five poses per character (64x64). Each was reduced from a larger drawing to Seaglass's size, outline and colour count. The base of every one is recorded in `sprites/back/manifest.json`. Used under the project owner's ruling (use, credit, ask afterwards).

- **this project: head, hair and clothes drawn for Character Mode with Claude, on mid117's (https://www.deviantart.com/mid117, "Give Credit If Used.") throwing body**: Lorelei, Jessie, Will, Archer, Ariana, Wallace, Sidney, Wattson, Flannery, Winona, Archie, Bertha, Flint, Gardenia, Crasher Wake, Fantina, Byron, Candice, Cyrus, Mars, Saturn, Valerie, Kukui, Guzma, Lusamine, Milo, Chloe, Rika, Elm, Birch, Sycamore, Tobias, Brandon, Spenser, Dahlia, Darach.
- **this project: head, hair and clothes drawn for Character Mode with Claude, on Game Freak's Generation 4 / 5 throwing body**: Giovanni, Ritchie, James, Clair, Roxanne, Brawly, Norman, Tate, Liza, Juan, Maxie, Aaron, Lucian, Roark, Maylene, Paul, Zoey, Ramos, Shauna, Elio, Selene, Hau, Molayne, Lana (anime), Hop, Bede, Marnie, Goh, Penny, Greta, Tucker.
- **mid117 (https://www.deviantart.com/mid117, "Give Credit If Used.")**: Bruno, Agatha, Koga, Brock, Misty, Lt. Surge, Erika, Sabrina, Blaine, Karen, Janine, Falkner, Bugsy, Whitney, Morty, Chuck, Jasmine, Pryce, Cynthia, N, Anabel.
- **the R.O.W.E. Character Mode set (https://github.com/jbfish00/ROWE-Character-Mode, donors in its CREDITS_CHARACTER_MODE.md)**: Blue, Kris, Phoebe, Barry, Calem, Serena, Gladion, Lucy, Noland.
- **Game Freak / Nintendo / Creatures (GBA back sprites, via the R.O.W.E. Character Mode set)**: Red, Leaf, Steven, Wally, Hilbert.
- **Game Freak (HeartGold / SoulSilver), ripped by MufasaKong for The Spriters Resource ("No credits needed.")**: Lance, Ethan, Lyra, Silver.
- **the game's own back sprite, used as it is**: Brendan, May.
- **Game Freak / Nintendo / Creatures**: Lucas, Dawn.
- **robloxmaster376 (https://www.deviantart.com/robloxmaster376/art/857571918, "No credit needed")**: Ash.
- **RadicalRaptr (https://www.deviantart.com/radicalraptr/art/355210125, no terms stated)**: Gary.
- **art-56 (https://www.deviantart.com/art-56/art/267529646, no terms stated)**: Volkner.
- **Boonzeet (https://www.deviantart.com/boonzeet/art/864246197, posted as PUBLIC)**: Oak.
<!-- /player art 2026-12-25 -->

<!-- front pictures 2026-12-26 -->
## Front pictures in Game Boy Color style (2026-12-26)

`sprites/front/` holds one 64x64 picture per character, shown when you pick, on the trainer card, in the Hall of Fame and before the
Elite Four. Seaglass draws its trainers like Game Boy Color sprites, so these are GBC-style pictures too: most come from this project's Prism
Character Mode set, the rest were reduced from larger portraits to a handful of flat colours with black line work. 98 are ours to
credit, 16 are Seaglass's own. `sprites/front/manifest.json` names the source of each. Used under the project owner's ruling (use, credit, ask
afterwards).

- **the R.O.W.E. Character Mode front pictures (https://github.com/jbfish00/ROWE-Character-Mode: Game Freak's own art and fan art by pokeemerald-rogue / Pokabbie, Pokesho, Emerald Enhanced, Wolfang62 and others, named in its CREDITS_CHARACTER_MODE.md)**: Gary, Ritchie, Lucas, Dawn, Bertha, Flint, Lucian, Roark, Gardenia, Crasher Wake, Fantina, Byron, Candice, Volkner, Cyrus, Mars, Saturn, Paul, Hilbert, N, Calem, Serena, Shauna, Elio, Selene, Hau, Gladion, Lusamine, Hop, Bede, Marnie, Penny, Brandon, Greta, Lucy, Noland, Spenser, Dahlia.
- **Rangi42 and the Polished Crystal contributors (https://github.com/Rangi42/polishedcrystal, `gfx/trainers/`)**: Red, Leaf, Blue, Lorelei, Bruno, Agatha, Koga, Brock, Misty, Lt. Surge, Erika, Sabrina, Blaine, Giovanni, Will, Karen, Janine, Falkner, Bugsy, Whitney, Morty, Chuck, Jasmine, Pryce, Clair, Archer, Ariana, Cynthia, Maylene, Valerie, Kukui, Oak, Elm, Anabel.
- **the game's own trainer picture, used as it is**: Brendan, May, Wallace, Sidney, Phoebe, Roxanne, Brawly, Wattson, Flannery, Norman, Winona, Juan, Wally, Maxie, Archie.
- **the artist credited in this file for the character's earlier 64x64 portrait**: Jessie, Aaron, Barry, Ramos, Molayne, Lana (anime), Milo, Rika, Darach.
- **Game Freak / the project's contributors (https://github.com/Rangi42/polishedcrystal)**: Lance, Lyra, Silver.
- **Game Freak, from https://play.pokemonshowdown.com/sprites/trainers/ (no fan artist named there)**: Ash, Tate, Liza.
- **made by us (Character Mode project)**: Zoey, Goh, Chloe.
- **Game Freak / the project's contributors (https://github.com/pret/pokecrystal)**: Ethan, Kris.
- **Game Freak / the project's contributors (https://github.com/PiaCarrot/pokeorange)**: James.
- **Gnomowladny (https://play.pokemonshowdown.com/sprites/trainers/guzma.png)**: Guzma.
- **Game Freak (https://github.com/pret/pokeemerald)**: Birch.
- **kyledove (https://play.pokemonshowdown.com/sprites/trainers/; the site asks for credit and no edits without permission, to be asked)**: Sycamore.
- **Character Mode project**: Tobias.
- **Game Freak (https://github.com/pret/pokeemerald/blob/master/graphics/trainers/front_pics/)**: Tucker.
<!-- /front pictures 2026-12-26 -->

- **2026-12-26: Steven's hair** is a light silver-blue on every one of his pictures (front, back, map). The drawings are the ones credited above (Nemo622's own front picture, Game Freak's back picture); only the hair shades were changed by this project.
