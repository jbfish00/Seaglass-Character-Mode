# Seaglass: move, ability and stat changes

> **Generated 2026-11-27** from the repo manifests by `make_change_docs.py`. Sections 1-4 are in the shipped release (section 4 = the Pokémon Legacy balance pass, Seaglass-Character-Mode, build 4b11b576).
>
> Status: round 2 pushed (4f69a52, build eb005645).

The change sets here apply with Character Mode on or off (they change the game's move data). Source manifest: `Seaglass-Character-Mode/tools/character_mode/move_changes.json`.

## 1. Move values

Every move the hack changed is raised to the best value any generation gave it (accuracy, PP, power, effect chance, priority, type). **447 moves changed**: 78 power, 390 pp, 19 accuracy, 33 effect %, 7 priority, 6 type edits. Cells read old → new.

| Move | Power | PP | Accuracy | Effect % | Priority | Type |
|---|---|---|---|---|---|---|
| Comet Punch | 18 → 30 |  |  |  |  |  |
| Fire Punch |  | 15 → 16 |  | 10 → 30 |  |  |
| Ice Punch |  | 15 → 16 |  | 10 → 30 |  |  |
| Thunder Punch |  | 15 → 16 |  | 10 → 30 |  |  |
| Guillotine |  | 5 → 8 |  |  |  |  |
| Swords Dance |  | 20 → 30 |  |  |  |  |
| Whirlwind |  |  |  |  | -6 → 0 |  |
| Fly |  | 15 → 16 |  |  |  |  |
| Slam | 75 → 80 |  |  |  |  |  |
| Mega Kick |  | 5 → 8 |  |  |  |  |
| Jump Kick |  | 10 → 25 |  |  |  |  |
| Horn Drill |  | 5 → 8 |  |  |  |  |
| Tackle | 40 → 50 |  |  |  |  |  |
| Body Slam |  | 15 → 16 |  |  |  |  |
| Thrash |  | 10 → 20 |  |  |  |  |
| Double-Edge |  | 15 → 16 |  |  |  |  |
| Poison Sting | 15 → 30 |  |  | 30 → 50 |  |  |
| Roar |  |  |  |  | -6 → 0 |  |
| Sing |  | 15 → 16 |  |  |  |  |
| Acid |  |  |  | 10 → 33 |  |  |
| Ember |  |  |  | 10 → 30 |  |  |
| Flamethrower | 90 → 95 | 15 → 16 |  | 10 → 20 |  |  |
| Hydro Pump | 110 → 120 | 5 → 8 | 80 → 85 |  |  |  |
| Surf | 90 → 95 | 15 → 16 |  |  |  |  |
| Ice Beam | 90 → 95 | 10 → 12 |  | 10 → 20 |  |  |
| Blizzard | 110 → 120 | 5 → 8 | 70 → 90 | 10 → 30 |  |  |
| Bubble Beam |  |  |  | 10 → 33 |  |  |
| Aurora Beam |  |  |  | 10 → 33 |  |  |
| Hyper Beam |  | 5 → 8 |  |  |  |  |
| Submission |  | 20 → 25 |  |  |  |  |
| Counter |  |  |  |  | -5 → -1 |  |
| Absorb | 30 → 40 |  |  |  |  |  |
| Mega Drain | 50 → 75 |  |  |  |  |  |
| Leech Seed |  | 10 → 12 |  |  |  |  |
| Growth |  | 20 → 40 |  |  |  | Normal → Grass |
| Solar Beam | 120 → 200 | 10 → 12 |  |  |  |  |
| Poison Powder |  |  | 75 → 80 |  |  |  |
| Stun Spore |  |  | 75 → 80 |  |  |  |
| Sleep Powder |  | 15 → 20 | 75 → 80 |  |  |  |
| Petal Dance |  | 10 → 20 |  |  |  |  |
| Fire Spin |  | 15 → 16 |  |  |  |  |
| Thunder Shock |  |  |  | 10 → 30 |  |  |
| Thunderbolt | 90 → 95 | 15 → 16 |  | 10 → 20 |  |  |
| Thunder Wave |  |  | 90 → 100 |  |  |  |
| Thunder | 110 → 120 | 10 → 12 | 70 → 75 |  |  |  |
| Earthquake |  | 10 → 12 |  |  |  |  |
| Fissure |  | 5 → 8 |  |  |  |  |
| Dig | 80 → 100 | 10 → 12 |  |  |  |  |
| Toxic |  | 10 → 12 |  |  |  |  |
| Psychic |  | 10 → 12 |  | 10 → 33 |  |  |
| Hypnosis |  |  | 60 → 70 |  |  |  |
| Teleport |  |  |  |  | -6 → 0 |  |
| Night Shade |  | 15 → 16 |  |  |  |  |
| Double Team |  | 15 → 16 |  |  |  |  |
| Recover |  | 5 → 20 |  |  |  |  |
| Minimize |  | 10 → 20 |  |  |  |  |
| Confuse Ray |  | 10 → 12 |  |  |  |  |
| Barrier |  | 20 → 30 |  |  |  |  |
| Self-Destruct |  | 5 → 8 |  |  |  |  |
| Sludge |  |  |  | 30 → 40 |  |  |
| Fire Blast | 110 → 120 | 5 → 8 |  | 10 → 30 |  |  |
| Waterfall |  | 15 → 16 |  |  |  |  |
| Skull Bash | 130 → 150 | 10 → 15 |  |  |  |  |
| Spike Cannon |  |  |  |  |  | Steel → Normal |
| Constrict |  |  |  | 10 → 33 |  |  |
| Soft-Boiled |  | 5 → 10 |  |  |  |  |
| High Jump Kick |  | 10 → 20 |  |  |  |  |
| Barrage |  |  |  |  |  | Grass → Normal |
| Leech Life |  | 10 → 15 |  |  |  |  |
| Sky Attack | 140 → 200 | 5 → 8 |  |  |  |  |
| Transform |  | 10 → 12 |  |  |  |  |
| Bubble | 30 → 40 |  |  |  |  |  |
| Dizzy Punch | 60 → 70 |  |  |  |  |  |
| Acid Armor |  | 20 → 40 |  |  |  |  |
| Crabhammer |  | 10 → 12 | 90 → 95 |  |  |  |
| Explosion |  | 5 → 8 |  |  |  |  |
| Bonemerang | 50 → 55 |  |  |  |  |  |
| Rest |  | 5 → 10 |  |  |  |  |
| Rock Slide |  | 10 → 12 |  |  |  |  |
| Tri Attack |  | 10 → 12 |  | 20 → 30 |  |  |
| Super Fang |  | 10 → 12 |  |  |  |  |
| Slash | 70 → 80 |  |  |  |  |  |
| Substitute |  | 10 → 12 |  |  |  |  |
| Struggle |  | 1 → 10 |  |  |  |  |
| Nightmare |  |  | 100 → 101 |  |  |  |
| Flame Wheel |  |  |  | 10 → 30 |  |  |
| Snore |  | 15 → 16 |  |  |  |  |
| Curse |  | 10 → 12 |  |  |  |  |
| Flail |  | 15 → 16 |  |  |  |  |
| Reversal |  | 15 → 16 |  |  |  |  |
| Spite |  | 10 → 12 |  |  |  |  |
| Powder Snow |  |  |  | 10 → 30 |  |  |
| Scary Face |  | 10 → 12 |  |  |  |  |
| Sweet Kiss |  | 10 → 12 |  |  |  |  |
| Belly Drum |  | 10 → 12 |  |  |  |  |
| Sludge Bomb |  | 10 → 12 |  |  |  |  |
| Mud-Slap | 20 → 30 | 10 → 20 |  |  |  |  |
| Octazooka | 60 → 65 | 10 → 15 |  |  |  |  |
| Zap Cannon |  | 5 → 8 |  |  |  |  |
| Destiny Bond |  | 5 → 8 |  |  |  |  |
| Perish Song |  | 5 → 8 |  |  |  |  |
| Icy Wind | 55 → 60 | 15 → 20 |  |  |  |  |
| Detect |  | 5 → 8 |  |  |  |  |
| Bone Rush | 25 → 30 | 10 → 12 |  |  |  |  |
| Lock-On |  | 5 → 8 |  |  |  |  |
| Outrage |  | 10 → 15 |  |  |  |  |
| Giga Drain |  | 10 → 12 |  |  |  |  |
| Endure |  | 10 → 12 |  |  |  |  |
| Rollout | 30 → 60 |  |  |  |  |  |
| Swagger |  | 15 → 16 | 85 → 90 |  |  |  |
| Milk Drink |  | 5 → 10 |  |  |  |  |
| Mean Look |  | 5 → 8 |  |  |  |  |
| Attract |  | 15 → 16 |  |  |  |  |
| Sleep Talk |  | 10 → 12 |  |  |  |  |
| Heal Bell |  | 5 → 8 |  |  |  |  |
| Dynamic Punch |  | 5 → 8 |  |  |  |  |
| Megahorn |  | 10 → 12 |  |  |  |  |
| Encore |  | 5 → 8 |  |  |  |  |
| Iron Tail |  | 15 → 16 |  |  |  |  |
| Morning Sun |  | 5 → 8 |  |  |  |  |
| Synthesis |  | 5 → 8 |  |  |  |  |
| Moonlight |  | 5 → 8 |  |  |  |  |
| Cross Chop |  | 5 → 8 |  |  |  |  |
| Twister |  | 20 → 25 |  |  |  |  |
| Rain Dance |  | 5 → 8 |  |  |  |  |
| Sunny Day |  | 5 → 8 |  |  |  |  |
| Crunch |  | 15 → 16 |  |  |  |  |
| Mirror Coat |  |  |  |  | -5 → -1 |  |
| Psych Up |  | 10 → 12 |  |  |  |  |
| Extreme Speed |  | 5 → 8 |  |  |  |  |
| Ancient Power |  | 5 → 15 |  |  |  |  |
| Shadow Ball |  | 15 → 16 |  |  |  |  |
| Future Sight |  | 10 → 15 |  |  |  |  |
| Rock Smash |  | 15 → 20 |  |  |  |  |
| Whirlpool |  | 15 → 16 |  |  |  |  |
| Beat Up |  | 10 → 12 |  |  |  |  |
| Fake Out |  | 10 → 12 |  |  |  |  |
| Uproar |  | 10 → 12 |  |  |  |  |
| Spit Up |  | 10 → 12 |  |  |  |  |
| Swallow |  | 10 → 12 |  |  |  |  |
| Heat Wave | 95 → 100 | 10 → 12 |  |  |  |  |
| Torment |  | 15 → 16 |  |  |  |  |
| Flatter |  | 15 → 16 |  |  |  |  |
| Will-O-Wisp |  | 15 → 16 |  |  |  |  |
| Memento |  | 10 → 12 | 100 → 101 |  |  |  |
| Facade | 70 → 75 |  |  |  |  |  |
| Follow Me |  |  |  |  | 2 → 3 |  |
| Trick |  | 10 → 12 |  |  |  |  |
| Role Play |  | 10 → 12 |  |  |  |  |
| Superpower |  | 5 → 8 |  |  |  |  |
| Recycle |  | 10 → 12 |  |  |  |  |
| Brick Break |  | 15 → 16 |  |  |  |  |
| Yawn |  | 10 → 12 |  |  |  |  |
| Endeavor |  | 5 → 8 |  |  |  |  |
| Eruption |  | 5 → 8 |  |  |  |  |
| Skill Swap |  | 10 → 12 |  |  |  |  |
| Imprison |  | 10 → 12 |  |  |  |  |
| Dive |  | 10 → 12 |  |  |  |  |
| Feather Dance |  | 15 → 16 |  |  |  |  |
| Blaze Kick |  | 10 → 12 |  |  |  |  |
| Ice Ball | 30 → 40 |  |  |  |  |  |
| Slack Off |  | 5 → 10 |  |  |  |  |
| Hyper Voice |  | 10 → 12 |  |  |  |  |
| Poison Fang |  | 15 → 16 |  |  |  |  |
| Crush Claw |  | 10 → 12 |  |  |  |  |
| Blast Burn |  | 5 → 8 |  |  |  |  |
| Hydro Cannon |  | 5 → 8 |  |  |  |  |
| Meteor Mash | 90 → 100 | 10 → 12 |  |  |  |  |
| Astonish |  | 15 → 25 |  |  |  |  |
| Weather Ball |  | 10 → 12 |  |  |  |  |
| Overheat | 130 → 140 | 5 → 8 |  |  |  |  |
| Rock Tomb |  | 15 → 16 |  |  |  |  |
| Silver Wind |  | 10 → 15 |  |  |  |  |
| Water Spout |  | 5 → 8 |  |  |  |  |
| Extrasensory |  | 20 → 30 |  |  |  |  |
| Sand Tomb |  | 15 → 16 |  |  |  |  |
| Sheer Cold |  | 5 → 8 |  |  |  |  |
| Muddy Water | 85 → 95 | 10 → 12 |  |  |  |  |
| Iron Defense |  | 15 → 20 |  |  |  |  |
| Block |  | 5 → 8 |  |  |  |  |
| Dragon Claw |  | 15 → 16 |  |  |  |  |
| Frenzy Plant |  | 5 → 8 |  |  |  |  |
| Bounce |  | 5 → 8 |  |  |  |  |
| Mud Shot |  | 15 → 16 |  |  |  |  |
| Covet |  | 25 → 40 |  |  |  | Fairy → Normal |
| Volt Tackle |  | 15 → 16 |  | 10 → 30 |  |  |
| Leaf Blade |  | 15 → 16 |  |  |  |  |
| Rock Blast |  | 10 → 12 |  |  |  |  |
| Water Pulse |  |  | 100 → 101 |  |  |  |
| Roost |  | 5 → 10 |  |  |  |  |
| Gravity |  | 5 → 8 |  |  |  |  |
| Hammer Arm |  | 10 → 12 |  |  |  |  |
| Gyro Ball |  | 5 → 8 |  |  |  |  |
| Healing Wish |  | 10 → 12 |  |  |  |  |
| Feint | 30 → 50 | 10 → 12 |  |  |  |  |
| Tailwind |  | 15 → 30 |  |  |  |  |
| Metal Burst |  | 10 → 12 |  |  |  |  |
| Close Combat |  | 5 → 8 |  |  |  |  |
| Payback |  | 10 → 12 |  |  |  |  |
| Assurance |  | 10 → 12 |  |  |  |  |
| Fling |  | 10 → 12 |  |  |  |  |
| Power Trick |  | 10 → 12 |  |  |  |  |
| Gastro Acid |  | 10 → 12 |  |  |  |  |
| Power Swap |  | 10 → 12 |  |  |  |  |
| Guard Swap |  | 10 → 12 |  |  |  |  |
| Last Resort |  | 5 → 8 |  |  |  |  |
| Worry Seed |  | 10 → 12 |  |  |  |  |
| Sucker Punch | 70 → 80 | 5 → 8 |  |  |  |  |
| Magnet Rise |  | 10 → 12 |  |  |  |  |
| Flare Blitz |  | 15 → 16 |  | 10 → 20 |  |  |
| Aura Sphere | 80 → 90 |  |  |  |  |  |
| Dark Pulse |  | 15 → 16 | 100 → 101 |  |  |  |
| Night Slash |  | 15 → 20 |  |  |  |  |
| Aqua Tail |  | 10 → 12 |  |  |  |  |
| Seed Bomb |  | 15 → 16 |  |  |  |  |
| Air Slash |  | 15 → 20 |  |  |  |  |
| X-Scissor |  | 15 → 16 |  |  |  |  |
| Bug Buzz |  | 10 → 12 |  | 10 → 20 |  |  |
| Dragon Pulse | 85 → 90 | 10 → 12 | 100 → 101 |  |  |  |
| Dragon Rush | 90 → 100 | 10 → 12 |  |  |  |  |
| Drain Punch |  | 10 → 12 |  |  |  |  |
| Focus Blast |  | 5 → 8 |  |  |  |  |
| Energy Ball |  | 10 → 12 |  | 10 → 20 |  |  |
| Brave Bird |  | 15 → 16 |  |  |  |  |
| Earth Power |  | 10 → 12 |  | 10 → 20 |  |  |
| Switcheroo |  | 10 → 12 |  |  |  |  |
| Giga Impact |  | 5 → 8 |  |  |  |  |
| Avalanche |  | 10 → 12 |  |  |  |  |
| Shadow Claw |  | 15 → 16 |  |  |  |  |
| Thunder Fang |  | 15 → 16 |  | 10 → 20 |  |  |
| Ice Fang |  | 15 → 16 |  | 10 → 20 |  |  |
| Fire Fang |  | 15 → 16 |  | 10 → 20 |  |  |
| Mud Bomb |  | 10 → 15 |  |  |  |  |
| Zen Headbutt |  | 15 → 16 |  |  |  |  |
| Flash Cannon |  | 10 → 12 |  | 10 → 20 |  |  |
| Defog |  | 15 → 16 |  |  |  |  |
| Trick Room |  | 5 → 8 |  |  |  |  |
| Draco Meteor | 130 → 140 | 5 → 8 |  |  |  |  |
| Discharge |  | 15 → 16 |  |  |  |  |
| Lava Plume |  | 15 → 16 |  |  |  |  |
| Leaf Storm | 130 → 140 | 5 → 8 |  |  |  |  |
| Power Whip |  | 10 → 12 |  |  |  |  |
| Rock Wrecker |  | 5 → 8 |  |  |  |  |
| Cross Poison |  |  |  | 10 → 20 |  |  |
| Gunk Shot |  | 5 → 8 |  |  |  |  |
| Iron Head |  | 15 → 16 |  |  |  |  |
| Magnet Bomb | 60 → 95 |  |  |  |  |  |
| Stone Edge |  | 5 → 8 |  |  |  |  |
| Charge Beam |  | 10 → 15 |  |  |  |  |
| Wood Hammer |  | 15 → 16 |  |  |  |  |
| Head Smash |  | 5 → 8 |  |  |  |  |
| Double Hit | 40 → 50 | 10 → 12 |  |  |  |  |
| Magma Storm | 100 → 120 |  |  |  |  |  |
| Dark Void |  |  | 50 → 90 |  |  |  |
| Ominous Wind |  | 5 → 15 |  |  |  |  |
| Wide Guard |  | 10 → 12 |  |  |  |  |
| Guard Split |  | 10 → 12 |  |  |  |  |
| Power Split |  | 10 → 12 |  |  |  |  |
| Wonder Room |  | 10 → 12 |  |  |  |  |
| Psyshock |  | 10 → 12 |  |  |  |  |
| Venoshock |  | 10 → 15 |  |  |  |  |
| Rage Powder |  |  |  |  | 2 → 3 |  |
| Magic Room |  | 10 → 12 |  |  |  |  |
| Smack Down |  | 15 → 16 |  |  |  |  |
| Storm Throw | 60 → 65 | 10 → 12 |  |  |  |  |
| Sludge Wave |  | 10 → 12 |  |  |  |  |
| Heavy Slam |  | 10 → 12 |  |  |  |  |
| Synchronoise |  | 10 → 15 |  |  |  |  |
| Electro Ball |  | 10 → 12 |  |  |  |  |
| Foul Play |  | 15 → 16 |  |  |  |  |
| Simple Beam |  | 15 → 16 |  |  |  |  |
| Entrainment |  | 15 → 16 |  |  |  |  |
| After You |  | 15 → 16 |  |  |  |  |
| Round |  | 15 → 16 |  |  |  |  |
| Clear Smog |  | 15 → 16 |  |  |  |  |
| Stored Power |  | 10 → 12 |  |  |  |  |
| Quick Guard |  | 15 → 16 |  |  |  |  |
| Ally Switch |  | 15 → 16 |  |  |  |  |
| Scald |  | 15 → 16 |  |  |  |  |
| Shell Smash |  | 15 → 16 |  |  |  |  |
| Heal Pulse |  | 10 → 12 |  |  |  |  |
| Hex |  | 10 → 15 |  |  |  |  |
| Shift Gear |  | 10 → 12 |  |  |  |  |
| Circle Throw |  | 10 → 12 |  |  |  |  |
| Quash |  | 15 → 16 |  |  |  |  |
| Acrobatics |  | 15 → 16 |  |  |  |  |
| Reflect Type |  | 15 → 16 |  |  |  |  |
| Final Gambit |  | 5 → 8 |  |  |  |  |
| Inferno |  | 5 → 8 |  |  |  |  |
| Frost Breath | 60 → 65 | 10 → 12 |  |  |  |  |
| Dragon Tail |  | 10 → 12 |  |  |  |  |
| Electroweb |  | 15 → 16 |  |  |  |  |
| Wild Charge |  | 15 → 16 |  |  |  |  |
| Drill Run |  | 10 → 12 |  |  |  |  |
| Dual Chop | 40 → 45 |  |  |  |  |  |
| Horn Leech |  | 10 → 12 |  |  |  |  |
| Sacred Sword |  | 15 → 20 |  |  |  |  |
| Razor Shell |  | 10 → 12 |  |  |  |  |
| Heat Crash |  | 10 → 12 |  |  |  |  |
| Cotton Guard |  | 10 → 12 |  |  |  |  |
| Night Daze | 85 → 90 | 10 → 12 |  |  |  |  |
| Tail Slap |  | 10 → 12 |  |  |  |  |
| Hurricane | 110 → 120 | 10 → 12 | 70 → 75 |  |  |  |
| Gear Grind | 50 → 60 |  | 85 → 90 |  |  |  |
| Fiery Dance |  | 10 → 12 |  |  |  |  |
| Snarl | 55 → 60 | 15 → 16 | 95 → 100 |  |  |  |
| Icicle Crash |  | 10 → 12 |  |  |  |  |
| Flying Press | 80 → 100 | 10 → 12 |  |  |  |  |
| Belch |  | 10 → 12 |  |  |  |  |
| Phantom Force |  | 10 → 12 |  |  |  |  |
| Petal Blizzard |  | 15 → 16 |  |  |  |  |
| Draining Kiss |  | 10 → 15 |  |  |  |  |
| Grassy Terrain |  | 10 → 12 |  |  |  |  |
| Misty Terrain |  | 10 → 12 |  |  |  |  |
| Play Rough |  | 10 → 12 |  | 10 → 20 |  |  |
| Moonblast |  | 15 → 16 |  |  |  |  |
| Boomburst |  | 10 → 12 |  |  |  |  |
| Fairy Lock |  | 10 → 12 |  |  |  |  |
| Mystical Fire |  | 10 → 12 |  |  |  |  |
| Eerie Impulse |  | 15 → 16 |  |  |  |  |
| Electric Terrain |  | 10 → 12 |  |  |  |  |
| Dazzling Gleam |  | 10 → 12 |  |  |  |  |
| Light of Ruin |  | 5 → 8 |  |  |  |  |
| Shore Up |  | 5 → 10 |  |  |  |  |
| First Impression | 90 → 100 | 10 → 12 |  |  |  |  |
| Spirit Shackle | 80 → 90 | 10 → 12 |  |  |  |  |
| Darkest Lariat |  | 10 → 12 |  |  |  |  |
| Sparkling Aria |  | 10 → 12 |  |  |  |  |
| Ice Hammer |  | 10 → 12 |  |  |  |  |
| High Horsepower | 90 → 95 | 10 → 12 |  |  |  |  |
| Solar Blade |  | 10 → 12 |  |  |  |  |
| Throat Chop |  | 15 → 16 |  |  |  |  |
| Pollen Puff |  | 15 → 16 |  |  |  |  |
| Anchor Shot | 80 → 90 |  |  |  |  |  |
| Psychic Terrain |  | 10 → 12 |  |  |  |  |
| Lunge |  | 15 → 16 |  |  |  |  |
| Fire Lash | 80 → 90 | 15 → 16 |  |  |  |  |
| Power Trip |  | 10 → 12 |  |  |  |  |
| Burn Up |  | 5 → 8 |  |  |  |  |
| Speed Swap |  | 10 → 12 |  |  |  |  |
| Smart Strike |  | 10 → 12 |  |  |  |  |
| Revelation Dance | 90 → 100 |  |  |  |  |  |
| Trop Kick | 70 → 85 | 15 → 16 |  |  |  |  |
| Instruct |  | 15 → 16 |  |  |  |  |
| Beak Blast | 100 → 120 |  |  |  |  |  |
| Clanging Scales |  | 5 → 8 |  |  |  |  |
| Dragon Hammer | 90 → 100 |  |  |  |  |  |
| Stomping Tantrum |  | 10 → 12 |  |  |  |  |
| Liquidation |  | 10 → 12 |  |  |  |  |
| Zing Zap |  | 10 → 12 |  |  |  |  |
| Snipe Shot | 80 → 85 | 15 → 16 |  |  |  |  |
| Jaw Lock |  | 10 → 12 |  |  |  |  |
| Stuff Cheeks |  | 10 → 12 |  |  |  |  |
| No Retreat |  | 5 → 8 |  |  |  |  |
| Dragon Darts |  | 10 → 12 |  |  |  |  |
| Teatime |  | 10 → 12 |  |  |  |  |
| Octolock |  | 15 → 16 |  |  |  |  |
| Court Change |  | 10 → 12 |  |  |  |  |
| Clangorous Soul |  | 5 → 8 |  |  |  |  |
| Body Press |  | 10 → 12 |  |  |  |  |
| Decorate |  | 15 → 16 |  |  |  |  |
| Drum Beating |  | 10 → 12 |  |  |  |  |
| Snap Trap |  | 15 → 16 |  |  |  | Grass → Steel |
| Pyro Ball |  | 5 → 8 |  |  |  |  |
| Aura Wheel |  | 10 → 12 |  |  |  |  |
| Breaking Swipe |  | 15 → 16 |  |  |  |  |
| Overdrive |  | 10 → 12 |  |  |  |  |
| Apple Acid | 80 → 90 | 10 → 12 |  |  |  |  |
| Grav Apple | 80 → 90 | 10 → 12 |  |  |  |  |
| Spirit Break |  | 15 → 16 |  |  |  |  |
| Life Dew |  | 10 → 12 |  |  |  |  |
| Meteor Assault | 150 → 170 | 5 → 8 |  |  |  |  |
| Steel Beam |  | 5 → 8 |  |  |  |  |
| Expanding Force |  | 10 → 12 |  |  |  |  |
| Steel Roller |  | 5 → 8 |  |  |  |  |
| Meteor Beam |  | 10 → 12 |  |  |  |  |
| Shell Side Arm |  | 10 → 12 |  |  |  |  |
| Misty Explosion |  | 5 → 8 |  |  |  |  |
| Grassy Glide | 55 → 70 |  |  |  |  |  |
| Terrain Pulse |  | 10 → 12 |  |  |  |  |
| Skitter Smack |  | 10 → 12 |  |  |  |  |
| Burning Jealousy |  | 5 → 8 |  |  |  |  |
| Lash Out |  | 5 → 8 |  |  |  |  |
| Poltergeist |  | 5 → 8 |  |  |  |  |
| Coaching |  | 10 → 12 |  |  |  |  |
| Triple Axel | 20 → 40 | 10 → 12 |  |  |  |  |
| Dual Wingbeat | 40 → 45 | 10 → 12 |  |  |  |  |
| Scorching Sands |  | 10 → 12 |  |  |  |  |
| Wicked Blow | 75 → 80 |  |  |  |  |  |
| Thunderous Kick | 80 → 90 |  |  |  |  | Electric → Fighting |
| Glacial Lance | 120 → 130 |  |  |  |  |  |
| Eerie Spell |  | 5 → 8 |  |  |  |  |
| Dire Claw | 70 → 80 | 15 → 16 |  |  |  |  |
| Psyshield Bash | 70 → 90 | 10 → 12 |  |  |  |  |
| Stone Axe |  | 15 → 16 |  |  |  |  |
| Raging Fury | 100 → 120 | 10 → 12 |  |  |  |  |
| Wave Crash |  | 10 → 12 |  |  |  |  |
| Mountain Gale | 100 → 120 | 5 → 12 |  |  |  |  |
| Headlong Rush |  | 5 → 8 |  |  |  |  |
| Barb Barrage |  | 10 → 15 |  |  |  |  |
| Shelter |  | 10 → 12 |  |  |  |  |
| Triple Arrows |  | 10 → 15 |  |  |  |  |
| Infernal Parade |  | 15 → 16 |  |  |  |  |
| Ceaseless Edge |  | 15 → 16 |  |  |  |  |
| Wildbolt Storm |  |  |  | 20 → 30 |  |  |
| Sandsear Storm |  |  |  | 20 → 30 |  |  |
| Take Heart |  | 10 → 15 |  |  |  |  |
| Axe Kick |  | 10 → 12 |  |  |  |  |
| Last Respects |  | 10 → 12 |  |  |  |  |
| Lumina Crash |  | 10 → 12 |  |  |  |  |
| Jet Punch |  | 15 → 16 |  |  |  |  |
| Spicy Extract |  | 15 → 16 |  |  |  |  |
| Population Bomb |  | 10 → 12 |  |  |  |  |
| Ice Spinner |  | 15 → 16 |  |  |  |  |
| Glaive Rush |  | 5 → 8 |  |  |  |  |
| Salt Cure |  | 15 → 16 |  |  |  |  |
| Triple Dive | 30 → 35 |  |  |  |  |  |
| Mortal Spin |  | 15 → 16 |  |  |  |  |
| Kowtow Cleave |  | 10 → 12 |  |  |  |  |
| Flower Trick |  | 10 → 12 |  |  |  |  |
| Torch Song |  | 10 → 12 |  |  |  |  |
| Aqua Step |  | 10 → 12 |  |  |  |  |
| Raging Bull |  | 10 → 12 |  |  |  |  |
| Make It Rain |  | 5 → 8 |  |  |  |  |
| Shed Tail |  | 10 → 12 |  |  |  |  |
| Chilly Reception |  | 10 → 12 |  |  |  |  |
| Tidy Up |  | 10 → 12 |  |  |  |  |
| Hyper Drill | 100 → 120 |  |  |  |  |  |
| Twin Beam |  | 10 → 12 |  |  |  |  |
| Rage Fist |  | 10 → 12 |  |  |  |  |
| Armor Cannon |  | 5 → 8 |  |  |  |  |
| Bitter Blade |  | 10 → 12 |  |  |  |  |
| Double Shock |  | 5 → 8 |  |  |  |  |
| Gigaton Hammer |  | 5 → 8 |  |  |  |  |
| Comeuppance |  | 10 → 12 |  |  |  |  |
| Matcha Gotcha | 75 → 80 | 15 → 16 |  |  |  |  |
| Syrup Bomb |  | 10 → 12 |  |  |  |  |
| Electro Shot |  | 10 → 12 |  |  |  |  |
| Fickle Beam |  | 5 → 8 |  |  |  |  |
| Thunderclap | 50 → 70 |  |  |  |  |  |
| Hard Press |  | 10 → 12 |  |  |  |  |
| Dragon Cheer |  | 15 → 16 |  |  |  |  |
| Alluring Voice |  | 10 → 12 |  |  |  |  |
| Temper Flare |  | 10 → 12 |  |  |  |  |
| Supercell Slam |  | 15 → 16 |  |  |  |  |
| Psychic Noise |  | 10 → 12 |  |  |  |  |
| Upper Hand |  | 15 → 16 |  |  |  |  |

## 2. Critical hits and move properties

**High critical-hit ratio (+2 stages):** 25 moves: Karate Chop, Razor Wind, Razor Leaf, Sky Attack, Crabhammer, Slash, Aeroblast, Cross Chop, Blaze Kick, Air Cutter, Poison Tail, Leaf Blade, Night Slash, Shadow Claw, Psycho Cut, Cross Poison, Stone Edge, Attack Order, Spacial Rend, Drill Run, Snipe Shot, Esper Wing, Triple Arrows, Aqua Cutter, Ivy Cudgel.

**Properties:**

- **Magic Coat / Magic Bounce no longer reflect it** (16): Defog, Disable, Embargo, Encore, Foresight, Heal Block, Miracle Eye, Odor Sleuth, Roar, Spikes, Spite, Stealth Rock, Taunt, Torment, Toxic Spikes, Whirlwind
- **Mirror Move / Copycat can no longer copy it** (13): Counter, Dragon Cheer, Feint, Geomancy, Hold Hands, Mimic, Mirror Move, Nature Power, Protect, Snatch, Swords Dance, Taunt, Teeter Dance
- **Protect / Detect no longer block it** (7): Dragon Cheer, Geomancy, Mirror Move, Nature Power, Protect, Snatch, Swords Dance
- **Snatch no longer steals it** (9): Aqua Ring, Healing Wish, Imprison, Lucky Chant, Lunar Dance, Magnet Rise, Power Trick, Recycle, Wish
- **now hits all adjacent foes (doubles)** (1): Surf

## 3. Behaviour changes (moves and abilities)

**committed behaviour_cards.json at HEAD**

| Card | Kind | What it does |
|---|---|---|
| Double-Edge (Gen I) | move | Recoil. Gen I-II: 1/4 of damage dealt (Gen I: none when it breaks a Substitute). Gen III onward: 1/3. Lowest recoil is Gen I-II. (Power 100 in Gen I-III, 120 after, is a separate row.) |
| Astonish (Gen III) | move | Gen III only: double damage against a target that used Minimize. Removed from Gen IV. |
| Extrasensory (Gen III) | move | Gen III only: double damage against a target that used Minimize. Removed from Gen IV. |
| Needle Arm (Gen III) | move | Gen III only: double damage against a target that used Minimize. Removed from Gen IV. |
| Phantom Force (Gen VI) | move | Gen VI only: double damage and never misses against a target that used Minimize. Removed from Gen VII. |
| Substitute (Gen II-V) | move | Gen I: a Substitute blocks sleep, paralysis and Leech Seed less reliably, and a 255+ damage hit always breaks it. Gen II-V: blocks all status and stat drops from others. Gen VI onward: sound moves and Infiltrator go through it, a drawback for the user. |
| Cute Charm (Gen III) | ability | Contact infatuation chance: 1/3 in Gen III, 30% from Gen IV. Gen III-IV only if the holder lost HP. Gen III's 33% is the highest. |
| Flame Body (Gen III) | ability | Contact burn chance: 1/3 in Gen III, 30% from Gen IV. Gen III-IV only if the holder lost HP. Gen III's 33% is the highest. |
| Poison Point (Gen III) | ability | Contact poison chance: 1/3 in Gen III, 30% from Gen IV. Gen III-IV only if the holder lost HP. Gen III's 33% is the highest. |
| Static (Gen III) | ability | Contact paralysis chance: 1/3 in Gen III, 30% from Gen IV. Gen III-IV: only triggers if the holder lost HP. Gen III's 33% is the highest. |
| Aerilate / Pixilate / Refrigerate (Gen VI) | ability | Normal moves become Flying with 1.3x power in Gen VI, 1.2x from Gen VII. Normal moves become Fairy with 1.3x power in Gen VI, 1.2x from Gen VII. Normal moves become Ice with 1.3x power in Gen VI, 1.2x from Gen VII. |
| Protect / Detect / Endure (Gen IV) | move | Chance when used repeatedly. Gen II: halves each time. Gen III: halves for three uses, then erratic. Gen IV-V: halves each time, floor 1/8. Gen VI onward: drops to 1/3 each time. Gen II and IV-V keep the best odds. Chance when used repeatedly. Gen II: halves each time. Gen III: halves for three uses, then erratic. Gen IV-V: halves each time, floor 1/8. Gen VI onward: drops to 1/3 each time. Gen IV-V keeps the best odds. |
| Parental Bond (Gen VI) | ability | Second hit does 50% damage in Gen VI, 25% from Gen VII. |
| High Jump Kick / Jump Kick (Gen I) | move | Crash damage on a miss. Gen I: 1 HP. Gen II: 1/8 of the damage it would have done. Gen III-IV: half the damage it would have done. Gen V onward: half the user's max HP. Smallest crash is Gen I. |
| Transistor (Gen VIII) | ability | Electric moves 1.5x in Gen VIII, 1.3x in Gen IX. |
| Brick Break (Gen III) | move | Gen III-IV: breaks screens even if the target is immune (e.g. a Ghost). Gen V onward: only if it actually hits. Gen III is slightly better for the user. |
| Payback (Gen IV) | move | Gen IV: power also doubles if the target switches out that turn (or the opponent uses an item). Gen V onward: switching out no longer counts. Gen IV is better. |
| Gale Wings (Gen VI) | ability | Gen VI: Flying moves always get +1 priority. Gen VII onward: only at full HP. Gen VI is far stronger. |
| Intimidate (Gen VII) | ability | Gen III-VII: lowers foes' Attack by 1. Gen VIII onward: Inner Focus, Oblivious, Own Tempo and Scrappy block it (worse for the holder). Strongest for the holder: Gen VII. |
| Leaf Guard (Gen IV) | ability | Gen IV: in sun blocks status, but the holder can still use Rest. Gen V onward: Rest fails in sun. Gen IV is better for the holder. |
| Parting Shot (Gen VI) | move | Gen VII onward: the user doesn't switch out if neither stat could be lowered. Gen VI always switches. |
| Heal Bell / Soundproof (Gen V) | mixed | Soundproof Pokemon are not cured in Gen III-IV and VI-VII; cured in Gen V. Gen VIII onward: Soundproof party members are skipped but the user is always cured. Gen II and V cure everyone. Whether the holder is cured by an ally's Heal Bell: no in Gen III-IV and VI-VII, yes in Gen V, and Gen VIII onward cured only if it used the move itself. Gen V helps the holder most. |
| Protean / Libero (Gen VI-VIII) | ability | Gen VI-VIII: changes type before every move. Gen IX: only once per switch-in. Gen VI-VIII is far stronger. Gen VIII: changes type before every move. Gen IX: only once per switch-in. |
| Disguise (Gen VII) | ability | Gen VIII onward: breaking the disguise also costs Mimikyu 1/8 HP. Gen VII doesn't. |
| Disable (Gen IV) | move | Gen IV: lasts 4-7 turns at random. Gen V onward: always 4 turns. (round 3, 2026-12-11) |
| Encore (Gen IV) | move | Gen IV: lasts 4-8 turns at random. Gen V onward: 3 turns (4 if the target hasn't moved yet). (round 3) |
| Taunt (Gen IV) | move | Gen IV: lasts 3-5 turns at random. Gen V onward: 3 turns (4 if the target hasn't moved yet). (round 3) |
| Flail / Reversal (Gen IV) | move | Gen IV: power bands in 64ths of max HP (200 at 1/64 or less, 150 to 5/64, 100 to 12/64, 80 to 21/64, 40 to 42/64, else 20). Gen V onward: 48ths, slightly different cut-offs. (round 3) |

**Not done yet in this engine:** round 3: Explosion / Self-Destruct Defense halving, Moonlight / Morning Sun / Synthesis Gen II, Thrash, Swallow, Arena Trap / Magnet Pull / Shadow Tag (Gen III), Anger Point, Magic Guard, Moody, Battle Bond, Snow -> Hail outside Snow Warning, Dauntless / Intrepid (Seaglass, Lazarus), Protect 5th+ use (Spirits, Dreamstone). (EXPANSION_BINARIES.md bottom)

## 4. Pokémon Legacy balance pass (in the release)

Everything below is the Pokémon Legacy balance pass (`game_plans/legacy_balance_2026-11-26/`), applied on top of the best-version values above (Seaglass-Character-Mode, build 4b11b576). Rows the engine could not hold are listed as left out.

### Pokémon Legacy move values (153 moves)

`from` is the value in the release plus the best-version tier above; Legacy values below the hack's are not applied.

| Move | Power | PP | Accuracy | Priority | Type |
|---|---|---|---|---|---|
| Double Slap | 15 → 20 | 10 → 35 | 85 → 100 |  | Normal → Fairy |
| Comet Punch |  | 15 → 25 | 90 → 100 |  |  |
| Mega Punch | 80 → 90 |  | 85 → 95 |  |  |
| Pay Day | 40 → 60 |  |  |  |  |
| Razor Wind |  | 10 → 15 |  |  | Normal → Flying |
| Cut | 50 → 60 |  | 95 → 100 |  | Normal → Bug |
| Fly |  |  | 95 → 100 |  |  |
| Bind | 15 → 35 |  | 85 → 100 |  |  |
| Slam |  | 20 → 25 |  |  |  |
| Mega Kick |  | 8 → 10 | 75 → 85 |  |  |
| Rolling Kick | 60 → 70 | 15 → 25 | 85 → 100 |  |  |
| Fury Attack | 15 → 20 | 20 → 35 | 85 → 100 |  |  |
| Wrap | 15 → 30 |  | 90 → 100 |  |  |
| Take Down | 90 → 95 |  | 85 → 100 |  |  |
| Poison Sting | 30 → 35 |  |  |  |  |
| Twineedle | 25 → 40 |  |  |  |  |
| Pin Missile |  | 20 → 30 |  |  |  |
| Supersonic |  |  | 55 → 70 |  |  |
| Sonic Boom |  |  | 90 → 100 |  |  |
| Acid | 40 → 65 |  |  |  |  |
| Hydro Pump |  | 8 → 10 |  |  |  |
| Ice Beam |  | 12 → 15 |  |  |  |
| Submission | 80 → 90 |  | 80 → 100 |  |  |
| Mega Drain |  | 15 → 25 |  |  |  |
| Poison Powder |  |  | 80 → 90 |  |  |
| Dragon Rage |  | 10 → 20 |  |  |  |
| Thunder |  |  | 75 → 85 |  |  |
| Rock Throw |  | 15 → 25 | 90 → 95 |  |  |
| Dig |  | 12 → 20 |  |  |  |
| Psychic |  | 12 → 15 |  |  |  |
| Rage | 20 → 60 |  |  |  |  |
| Egg Bomb | 100 → 110 | 10 → 15 | 75 → 100 |  | Normal → Grass |
| Lick | 30 → 40 |  |  |  |  |
| Smog | 30 → 40 |  | 70 → 100 |  |  |
| Sludge | 65 → 90 |  |  |  |  |
| Bone Club |  | 20 → 25 | 85 → 100 |  |  |
| Clamp | 35 → 50 | 15 → 20 | 85 → 100 |  |  |
| Spike Cannon | 20 → 30 |  |  |  | Normal → Steel |
| Constrict | 10 → 40 |  |  |  |  |
| Kinesis |  |  | 80 → 100 |  |  |
| Leech Life |  | 15 → 25 |  |  |  |
| Sky Attack |  | 8 → 10 |  |  |  |
| Transform |  |  |  | 0 → 1 |  |
| Dizzy Punch |  | 10 → 20 |  |  |  |
| Crabhammer | 100 → 110 |  | 95 → 100 |  |  |
| Fury Swipes | 18 → 20 | 15 → 20 | 80 → 100 |  |  |
| Bonemerang |  | 10 → 20 |  |  |  |
| Rock Slide | 75 → 80 | 12 → 15 | 90 → 95 |  |  |
| Tri Attack | 80 → 85 | 12 → 15 |  |  |  |
| Triple Kick | 15 → 30 | 10 → 15 | 95 → 100 |  |  |
| Flame Wheel | 60 → 65 |  |  |  |  |
| Snore | 50 → 60 | 16 → 20 |  |  |  |
| Aeroblast |  | 5 → 10 |  |  |  |
| Mach Punch | 40 → 50 |  |  |  |  |
| Feint Attack | 60 → 70 |  |  |  |  |
| Sludge Bomb | 90 → 95 | 12 → 15 |  |  |  |
| Octazooka | 65 → 70 |  |  |  |  |
| Zap Cannon |  | 8 → 10 | 50 → 70 |  |  |
| Icy Wind | 60 → 65 |  |  |  |  |
| Bone Rush |  | 12 → 20 |  |  |  |
| Giga Drain |  | 12 → 15 |  |  |  |
| Steel Wing | 70 → 75 |  | 90 → 100 |  |  |
| Present |  | 15 → 25 | 90 → 100 |  |  |
| Sacred Fire |  | 5 → 10 |  |  |  |
| Dynamic Punch |  | 8 → 10 | 50 → 70 |  |  |
| Dragon Breath | 60 → 70 |  |  |  |  |
| Iron Tail |  |  | 75 → 90 |  |  |
| Metal Claw | 50 → 70 |  | 95 → 100 |  |  |
| Vital Throw |  | 10 → 20 |  |  |  |
| Cross Chop |  | 8 → 10 | 80 → 90 |  |  |
| Twister | 40 → 70 |  |  |  |  |
| Rain Dance |  | 8 → 10 |  |  |  |
| Sunny Day |  | 8 → 10 |  |  |  |
| Extreme Speed |  | 8 → 15 |  |  |  |
| Rock Smash | 40 → 60 |  |  |  |  |
| Whirlpool |  |  | 85 → 100 |  |  |
| Uproar |  | 12 → 25 |  |  |  |
| Heat Wave |  |  | 90 → 100 |  |  |
| Smelling Salts | 70 → 75 | 10 → 15 |  |  |  |
| Dive | 80 → 90 | 12 → 15 |  |  |  |
| Arm Thrust | 15 → 18 |  |  |  |  |
| Luster Purge |  | 5 → 15 |  |  |  |
| Mist Ball |  | 5 → 15 |  |  |  |
| Blaze Kick |  | 12 → 15 | 95 → 100 |  |  |
| Needle Arm | 60 → 80 | 15 → 20 |  |  |  |
| Hyper Voice | 90 → 100 |  |  |  |  |
| Poison Fang | 50 → 60 |  |  |  |  |
| Crush Claw | 75 → 80 | 12 → 15 |  |  |  |
| Meteor Mash |  |  | 90 → 95 |  |  |
| Astonish | 30 → 50 |  |  |  |  |
| Weather Ball |  | 12 → 30 |  |  |  |
| Air Cutter | 60 → 65 |  |  |  |  |
| Rock Tomb |  | 16 → 25 |  |  |  |
| Grass Whistle |  |  | 55 → 75 |  |  |
| Signal Beam | 75 → 85 |  |  |  |  |
| Shadow Punch | 60 → 80 |  |  |  |  |
| Sky Uppercut | 85 → 90 |  |  |  |  |
| Muddy Water |  | 12 → 15 |  |  |  |
| Dragon Claw | 80 → 90 |  |  |  |  |
| Bounce |  | 8 → 15 | 85 → 90 |  |  |
| Mud Shot |  | 16 → 20 |  |  |  |
| Poison Tail | 50 → 80 |  |  |  |  |
| Covet |  |  |  |  | Normal → Fairy |
| Rock Blast |  | 12 → 15 |  |  |  |
| Doom Desire | 140 → 150 |  |  |  |  |
| Hammer Arm |  |  | 90 → 100 |  |  |
| Gyro Ball |  | 8 → 10 |  |  |  |
| Payback | 50 → 60 |  |  |  |  |
| Night Slash | 70 → 75 |  |  |  |  |
| Aqua Tail |  | 12 → 15 | 90 → 95 |  |  |
| X-Scissor | 80 → 85 |  |  |  |  |
| Dragon Pulse |  | 12 → 15 |  |  |  |
| Focus Blast |  | 8 → 10 |  |  |  |
| Energy Ball |  | 12 → 15 |  |  |  |
| Mud Bomb | 65 → 70 |  | 85 → 90 |  |  |
| Psycho Cut | 70 → 75 |  |  |  |  |
| Zen Headbutt | 80 → 85 |  | 90 → 95 |  |  |
| Mirror Shot | 65 → 70 | 10 → 15 |  |  |  |
| Flash Cannon | 80 → 90 | 12 → 15 |  |  |  |
| Rock Climb | 90 → 100 |  | 85 → 90 |  |  |
| Cross Poison | 70 → 80 |  |  |  |  |
| Gunk Shot |  | 8 → 10 | 80 → 85 |  |  |
| Stone Edge |  | 8 → 10 | 80 → 85 |  |  |
| Attack Order | 90 → 100 |  |  |  |  |
| Head Smash |  |  | 80 → 85 |  |  |
| Double Hit |  | 12 → 20 |  |  |  |
| Psyshock |  | 12 → 15 |  |  |  |
| Smack Down |  | 16 → 20 |  |  |  |
| Storm Throw |  | 12 → 15 |  |  |  |
| Round | 60 → 65 | 16 → 20 |  |  |  |
| Sky Drop | 60 → 70 |  |  |  |  |
| Retaliate |  | 5 → 10 |  |  |  |
| Inferno |  |  | 50 → 60 |  |  |
| Frost Breath |  | 12 → 15 | 90 → 100 |  |  |
| Drill Run |  | 12 → 15 | 95 → 100 |  |  |
| Horn Leech |  | 12 → 15 |  |  |  |
| Razor Shell | 75 → 80 | 12 → 15 | 95 → 100 |  |  |
| Steamroller | 65 → 80 |  |  |  |  |
| Night Daze |  | 12 → 15 |  |  |  |
| Tail Slap |  | 12 → 15 | 85 → 100 |  |  |
| Head Charge | 120 → 130 |  |  |  |  |
| Gear Grind |  |  | 90 → 95 |  |  |
| Relic Song | 75 → 85 |  |  |  |  |
| Icicle Crash |  |  | 90 → 95 |  |  |
| Fusion Flare |  | 5 → 10 |  |  |  |
| Fusion Bolt |  | 5 → 10 |  |  |  |
| Flying Press |  | 12 → 15 |  |  |  |
| Phantom Force |  | 12 → 15 |  |  |  |
| Disarming Voice | 40 → 60 | 15 → 20 |  |  |  |
| Play Rough |  | 12 → 15 |  |  |  |
| Mystical Fire | 75 → 80 | 12 → 15 |  |  |  |
| Dazzling Gleam |  | 12 → 15 |  |  |  |
| Infestation | 20 → 30 |  |  |  |  |

**Move effects NOT applied (18; Legacy candidates left for a later tier):**

- Vise Grip: stat:Attack-1 20% (emerald L.)
- Razor Wind: one turn + 100% trapping (bind-style), keep power/crit/targeting (user note)
- Razor Wind: status:Capture 100% (xy L.)
- Razor Wind: one-turn (emerald L.)
- Razor Wind: status:Trapped 100% (emerald L.)
- Razor Wind: one-turn (yellow L.)
- Slam: flinch 10% (yellow L.)
- Egg Bomb: category Special (Grass, X&Y L.) where the engine has the split
- Skull Bash: one-turn (yellow L.)
- Sky Attack: one turn (no charge), no retype, keep 200/90 and current flinch/crit (user note)
- Sky Attack: one-turn (emerald L.)
- Sky Attack: one-turn (crystal L.)
- Sky Attack: one-turn (yellow L.)
- Dizzy Punch: status:Confusion 10% (yellow L.)
- Rock Slide: flinch 10% (yellow L.)
- Crunch: defence drop matches Dark's category in this game (user note)
- Hyper Voice: status:Confusion 30% (emerald L.)
- Power Gem: stat:Special Defense-1 20% (xy L.)

**Skipped (2):** Night Shade (power 1 is a placeholder (fixed/variable damage); Legacy yellow power 60 not applied); Beat Up (power 1 is a placeholder (fixed/variable damage); Legacy crystal power 20 not applied)

### base stat changes (150 species)

Species Legacy changed get Legacy's per-stat delta on the hack's own line; a hack-customised line keeps the higher of each stat (user ruling 2026-11-26).

<details><summary>Show the stat table</summary>

| Species | Changes |
|---|---|
| Butterfree | HP 60 → 70, Def 50 → 60, SpD 80 → 90 |
| Beedrill | Atk 95 → 100, Spe 80 → 85 |
| Pidgeotto | SpA 50 → 55 |
| Pidgeot | SpA 70 → 80, SpD 75 → 80 |
| Raticate | Atk 81 → 86, Spe 97 → 102 |
| Fearow | Atk 90 → 95, Spe 100 → 105, SpA 51 → 61 |
| Ekans | HP 35 → 40, Atk 60 → 65, Spe 55 → 60 |
| Arbok | Spe 80 → 90 |
| Sandslash | Spe 65 → 75 |
| Vulpix | HP 38 → 48, Def 40 → 45, Spe 65 → 75, SpD 60 → 70 |
| Ninetales | HP 73 → 78, Def 75 → 80, SpD 96 → 100 |
| Jigglypuff | Def 25 → 30, SpA 45 → 55, SpD 25 → 30 |
| Wigglytuff | Atk 60 → 70, Def 50 → 60, SpA 85 → 90, SpD 55 → 60 |
| Oddish | HP 45 → 50 |
| Gloom | HP 60 → 70, Def 70 → 75 |
| Vileplume | HP 75 → 90, Def 85 → 95 |
| Paras | HP 35 → 55, Def 55 → 60, SpD 55 → 60 |
| Parasect | HP 70 → 85, Atk 95 → 100, Def 85 → 90, SpD 85 → 90 |
| Venomoth | Atk 65 → 75, SpA 90 → 95 |
| Diglett | Atk 55 → 70 |
| Dugtrio | Atk 100 → 120 |
| Meowth | Atk 50 → 55 |
| Persian | Atk 75 → 85, Spe 115 → 120 |
| Mankey | HP 40 → 45, Spe 70 → 75 |
| Primeape | HP 65 → 70, Spe 95 → 100 |
| Victreebel | Atk 105 → 120, Spe 70 → 75, SpA 100 → 115, SpD 70 → 60 |
| Golem | SpD 65 → 75 |
| Ponyta | Spe 90 → 100 |
| Rapidash | Spe 115 → 125 |
| Farfetch’d | HP 57 → 67, SpD 68 → 72 |
| Seel | Atk 45 → 55, SpD 65 → 70 |
| Dewgong | Atk 75 → 80, Spe 65 → 70, SpD 90 → 95 |
| Grimer | HP 80 → 90, SpD 50 → 75 |
| Muk | HP 105 → 115 |
| Onix | HP 35 → 45 |
| Drowzee | HP 60 → 70, Spe 42 → 34 |
| Hypno | HP 90 → 100 |
| Kingler | Atk 130 → 140 |
| Electrode | Spe 150 → 160 |
| Exeggutor | SpD 75 → 85 |
| Hitmonlee | Atk 120 → 125, Spe 87 → 97 |
| Hitmonchan | Atk 105 → 115, Def 79 → 84 |
| Lickitung | Atk 55 → 65, Def 75 → 80, SpD 75 → 80 |
| Weezing | HP 65 → 75 |
| Rhyhorn | HP 80 → 90, SpD 30 → 40 |
| Seaking | Spe 48 → 78 |
| Jynx | Spe 90 → 100, SpD 95 → 100 |
| Flareon | HP 75 → 95 |
| Omanyte | SpA 80 → 90, SpD 55 → 65 |
| Omastar | SpA 105 → 115, SpD 70 → 80 |
| Furret | Atk 81 → 86, Def 69 → 74 |
| Noctowl | HP 100 → 110, Spe 65 → 70 |
| Ledian | HP 55 → 75, Spe 85 → 95, SpA 35 → 60, SpD 100 → 110 |
| Ariados | SpA 60 → 70 |
| Chinchou | Spe 57 → 67, SpA 61 → 66 |
| Lanturn | Spe 62 → 67, SpA 81 → 86 |
| Igglybuff | Def 20 → 25 |
| Togetic | HP 65 → 75 |
| Natu | Spe 70 → 75 |
| Xatu | Spe 95 → 105 |
| Bellossom | HP 75 → 90, SpD 100 → 110 |
| Sudowoodo | HP 70 → 80, SpD 65 → 85 |
| Politoed | SpA 95 → 100 |
| Aipom | Atk 70 → 75 |
| Sunflora | Atk 55 → 75, SpA 115 → 135 |
| Wooper | SpA 25 → 35, SpD 25 → 35 |
| Quagsire | SpA 65 → 75, SpD 65 → 75 |
| Murkrow | Atk 85 → 90, Spe 91 → 96 |
| Girafarig | SpA 90 → 100 |
| Dunsparce | HP 100 → 110, SpA 65 → 70, SpD 65 → 70 |
| Granbull | HP 95 → 100, Atk 120 → 130 |
| Qwilfish | Spe 75 → 85, SpA 55 → 65, SpD 65 → 75 |
| Ursaring | Atk 130 → 140, Def 75 → 80, SpA 75 → 55, SpD 75 → 80 |
| Slugma | Atk 40 → 70, Def 45 → 60, SpD 45 → 60 |
| Magcargo | Atk 50 → 80, Def 120 → 130, Spe 15 → 30 |
| Corsola | HP 65 → 95, Atk 55 → 65, Def 95 → 105, SpA 65 → 75, SpD 95 → 105 |
| Remoraid | HP 35 → 45, Atk 55 → 60 |
| Octillery | SpA 100 → 115 |
| Delibird | Def 45 → 55, Spe 75 → 80, SpA 80 → 85, SpD 45 → 55 |
| Stantler | Atk 85 → 105 |
| Hitmontop | Def 95 → 100, Spe 70 → 80 |
| Smoochum | Spe 65 → 70, SpD 65 → 70 |
| Treecko | SpA 45 → 65 |
| Grovyle | SpA 65 → 85 |
| Sceptile | Spe 115 → 120, SpA 85 → 110 |
| Blaziken | Spe 80 → 85 |
| Mightyena | Def 70 → 75, Spe 74 → 80 |
| Linoone | Atk 75 → 80 |
| Beautifly | Atk 50 → 80 |
| Dustox | SpD 90 → 100 |
| Ludicolo | SpA 90 → 100 |
| Shiftry | Atk 100 → 110, SpA 90 → 95 |
| Swellow | SpA 60 → 75 |
| Kirlia | HP 38 → 43, Atk 35 → 40, Def 35 → 40, SpA 65 → 75, SpD 55 → 65 |
| Shedinja | SpA 30 → 75 |
| Loudred | Atk 66 → 71 |
| Exploud | HP 104 → 114, Atk 81 → 91, Def 63 → 73 |
| Makuhita | HP 72 → 82, Def 30 → 40, SpD 30 → 40 |
| Nosepass | HP 30 → 45, Atk 45 → 40, Def 135 → 125, SpA 45 → 70, SpD 90 → 105 |
| Skitty | Spe 50 → 60, SpA 35 → 50, SpD 35 → 40 |
| Delcatty | Atk 55 → 70, Def 70 → 75, Spe 90 → 95, SpA 75 → 80 |
| Sableye | HP 60 → 70, Def 75 → 95, SpD 65 → 95 |
| Mawile | Atk 85 → 95, Def 85 → 95 |
| Plusle | Atk 40 → 70, Spe 50 → 105, SpA 50 → 95 |
| Minun | HP 60 → 70, Def 55 → 80, SpD 55 → 95 |
| Volbeat | SpA 47 → 97 |
| Illumise | HP 75 → 80, SpD 85 → 90 |
| Gulpin | HP 70 → 85 |
| Swalot | HP 110 → 115 |
| Carvanha | Spe 65 → 75 |
| Sharpedo | Spe 105 → 115 |
| Wailmer | Spe 60 → 55, SpA 70 → 85 |
| Wailord | Atk 85 → 90, Def 45 → 50, SpA 95 → 115, SpD 45 → 50 |
| Numel | HP 60 → 70 |
| Camerupt | HP 85 → 90, Atk 95 → 105, SpA 100 → 110 |
| Torkoal | SpA 85 → 95 |
| Spoink | Def 35 → 40, Spe 60 → 65 |
| Grumpig | Def 60 → 70, Spe 75 → 85 |
| Vibrava | HP 50 → 60, Atk 75 → 80, Def 55 → 60, SpA 50 → 70, SpD 55 → 60 |
| Flygon | SpA 75 → 90 |
| Cacnea | HP 50 → 60, Atk 85 → 70, Def 40 → 55, Spe 35 → 25, SpD 40 → 45 |
| Cacturne | HP 70 → 100, Def 70 → 90, SpD 70 → 80 |
| Swablu | HP 50 → 60 |
| Altaria | Def 85 → 90 |
| Seviper | HP 73 → 93 |
| Lunatone | HP 90 → 110, SpA 105 → 115 |
| Solrock | Spe 70 → 90 |
| Barboach | SpA 46 → 56 |
| Whiscash | SpA 76 → 91 |
| Corphish | HP 43 → 53, SpA 50 → 60 |
| Crawdaunt | HP 63 → 73, SpA 90 → 100 |
| Armaldo | SpD 80 → 90 |
| Castform | Spe 80 → 95, SpA 80 → 90 |
| Kecleon | Spe 30 → 40, SpA 60 → 70 |
| Banette | SpA 53 → 93 |
| Tropius | HP 109 → 120 |
| Snorunt | HP 50 → 60, Atk 50 → 60, Def 50 → 60, Spe 50 → 60, SpA 50 → 60, SpD 50 → 60 |
| Glalie | Atk 80 → 85, Spe 80 → 85, SpA 80 → 85 |
| Relicanth | Atk 90 → 110, Spe 35 → 55 |
| Luvdisc | HP 53 → 58, Def 55 → 75, SpD 70 → 85 |
| Ambipom | Atk 100 → 105 |
| Mismagius | Spe 95 → 110, SpA 105 → 110, SpD 105 → 110 |
| Honchkrow | Spe 71 → 91 |
| Chingling | SpA 65 → 70 |
| Bonsly | SpD 45 → 55 |
| Mantyke | HP 55 → 65 |
| Lickilicky | Atk 85 → 95, Spe 50 → 45 |
| Probopass | HP 60 → 70, SpA 80 → 105 |
| Dusknoir | HP 60 → 65, Atk 100 → 110 |
| Froslass | Atk 75 → 85, Def 70 → 75, SpD 71 → 75 |

</details>

Not built yet: 92 Mega / form stat rows.

### species ability changes (123 slots)

<details><summary>Show the ability table</summary>

| Species | Slot | Old → new |
|---|---|---|
| Caterpie | 2 | (none) → Run Away |
| Caterpie | 3 | Run Away → Rattled |
| Butterfree | 2 | (none) → Tinted Lens |
| Butterfree | 3 | Tinted Lens → Overcoat |
| Weedle | 2 | (none) → Run Away |
| Weedle | 3 | Run Away → Rattled |
| Beedrill | 2 | (none) → Sniper |
| Beedrill | 3 | Sniper → Technician |
| Spearow | 3 | Sniper → Anger Point |
| Fearow | 3 | Sniper → Anger Point |
| Vulpix | 2 | (none) → Drought |
| Vulpix | 3 | Drought → Solar Power |
| Ninetales | 2 | (none) → Drought |
| Ninetales | 3 | Drought → Solar Power |
| Jigglypuff | 2 | Competitive → Friend Guard |
| Wigglytuff | 2 | Competitive → Magic Bounce |
| Zubat | 2 | (none) → Infiltrator |
| Zubat | 3 | Infiltrator → Unnerve |
| Golbat | 2 | (none) → Infiltrator |
| Golbat | 3 | Infiltrator → Unnerve |
| Meowth | 3 | Unnerve → Super Luck |
| Persian | 3 | Unnerve → Super Luck |
| Golduck | 1 | Damp → Magic Guard |
| Poliwrath | 2 | Damp → Iron Fist |
| Ponyta | 3 | Flame Body → Reckless |
| Rapidash | 1 | Run Away → Quick Feet |
| Rapidash | 3 | Flame Body → Reckless |
| Farfetch’d | 3 | Defiant → Sniper |
| Dodrio | 1 | Run Away → Quick Feet |
| Seel | 3 | Ice Body → Simple |
| Dewgong | 3 | Ice Body → Simple |
| Krabby | 2 | Shell Armor → Weak Armor |
| Krabby | 3 | Sheer Force → Tough Claws |
| Kingler | 2 | Shell Armor → Weak Armor |
| Kingler | 3 | Sheer Force → Tough Claws |
| Hitmonchan | 1 | Keen Eye → Quick Feet |
| Lickitung | 2 | Oblivious → Sticky Hold |
| Goldeen | 3 | Lightning Rod → Water Veil |
| Seaking | 3 | Lightning Rod → Water Veil |
| Electabuzz | 2 | (none) → Vital Spirit |
| Electabuzz | 3 | Vital Spirit → Illuminate |
| Magmar | 2 | (none) → Vital Spirit |
| Magmar | 3 | Vital Spirit → Solar Power |
| Vaporeon | 3 | Hydration → Storm Drain |
| Kabuto | 3 | Weak Armor → Sand Rush |
| Kabutops | 3 | Weak Armor → Sand Rush |
| Sentret | 2 | Keen Eye → Limber |
| Furret | 2 | Keen Eye → Limber |
| Ledian | 1 | Swarm → Simple |
| Ariados | 1 | Swarm → Poison Touch |
| Crobat | 2 | (none) → Infiltrator |
| Crobat | 3 | Infiltrator → Unnerve |
| Igglybuff | 2 | Competitive → Friend Guard |
| Bellossom | 3 | Healer → Flower Veil |
| Politoed | 2 | Damp → Drizzle |
| Politoed | 3 | Drizzle → Swift Swim |
| Girafarig | 2 | Early Bird → Scrappy |
| Pineco | 2 | (none) → Aftermath |
| Forretress | 2 | (none) → Aftermath |
| Qwilfish | 3 | Intimidate → Swift Swim |
| Ursaring | 3 | Unnerve → Defiant |
| Corsola | 2 | Natural Cure → Regenerator |
| Corsola | 3 | Regenerator → Natural Cure |
| Remoraid | 2 | Sniper → Analytic |
| Remoraid | 3 | Moody → Sniper |
| Octillery | 2 | Sniper → Analytic |
| Octillery | 3 | Moody → Sniper |
| Delibird | 3 | Insomnia → Moody |
| Elekid | 2 | (none) → Vital Spirit |
| Elekid | 3 | Vital Spirit → Illuminate |
| Magby | 2 | (none) → Vital Spirit |
| Magby | 3 | Vital Spirit → Solar Power |
| Raikou | 1 | Pressure → Volt Absorb |
| Raikou | 2 | (none) → Volt Absorb |
| Entei | 1 | Pressure → Flash Fire |
| Entei | 2 | (none) → Flash Fire |
| Suicune | 1 | Pressure → Water Absorb |
| Suicune | 2 | (none) → Water Absorb |
| Lugia | 3 | Multiscale → Pressure |
| Ho-Oh | 3 | Regenerator → Pressure |
| Beautifly | 3 | Rivalry → Defiant |
| Shiftry | 3 | Pickpocket → Infiltrator |
| Whismur | 2 | (none) → Rattled |
| Whismur | 3 | Rattled → Anticipation |
| Loudred | 2 | (none) → Scrappy |
| Loudred | 3 | Scrappy → Mold Breaker |
| Exploud | 2 | (none) → Scrappy |
| Exploud | 3 | Scrappy → Mold Breaker |
| Carvanha | 2 | (none) → Anger Point |
| Sharpedo | 2 | (none) → Strong Jaw |
| Wailmer | 2 | Oblivious → Rain Dish |
| Wailord | 2 | Oblivious → Rain Dish |
| Camerupt | 1 | Magma Armor → Flame Body |
| Camerupt | 3 | Anger Point → Sheer Force |
| Cacnea | 2 | (none) → Rough Skin |
| Cacturne | 2 | (none) → Rough Skin |
| Zangoose | 3 | Toxic Boost → Hyper Cutter |
| Whiscash | 1 | Oblivious → Gluttony |
| Lileep | 2 | (none) → Rain Dish |
| Cradily | 2 | (none) → Rain Dish |
| Anorith | 2 | (none) → Hyper Cutter |
| Armaldo | 2 | (none) → Hyper Cutter |
| Shuppet | 2 | Frisk → Prankster |
| Banette | 2 | Frisk → Prankster |
| Huntail | 3 | Water Veil → Guts |
| Gorebyss | 3 | Hydration → Marvel Scale |
| Regirock | 3 | Sturdy → Solid Rock |
| Regice | 3 | Ice Body → Heatproof |
| Registeel | 3 | Light Metal → Battle Armor |
| Lickilicky | 2 | Oblivious → Unaware |
| Electivire | 2 | (none) → Vital Spirit |
| Electivire | 3 | Vital Spirit → Sheer Force |
| Magmortar | 2 | (none) → Vital Spirit |
| Magmortar | 3 | Vital Spirit → Mega Launcher |
| Leafeon | 3 | Chlorophyll → Sniper |
| Glaceon | 3 | Ice Body → Heatproof |
| Gliscor | 2 | Sand Veil → Sand Rush |
| Gallade | 1 | Steadfast → Justified |
| Gallade | 3 | Justified → Steadfast |
| Probopass | 3 | Sand Force → Levitate |
| Dusknoir | 1 | Pressure → Cursed Body |
| Dusknoir | 2 | (none) → Cursed Body |
| Froslass | 1 | Snow Cloak → Frisk |

</details>

73 slots where the hack already holds something other than Legacy's old ability keep the hack's (user ruling).

### learnset changes (2248 moves added, 2475 moves learned earlier)

<details><summary>Show the learnset changes</summary>

| Species | Added | Earlier |
|---|---|---|
| Bulbasaur | Acid L13, Sludge L25, Body Slam L34, Energy Ball L40, Sludge Bomb L43, Solar Beam L56 | Sleep Powder L13→L11, Poison Powder L13→L11, Sweet Scent L21→L16, Seed Bomb L37→L30 |
| Ivysaur | Acid L10, Sludge L25, Seed Bomb L30, Body Slam L34, Energy Ball L40, Sludge Bomb L43 | Sleep Powder L13→L11, Poison Powder L13→L11, Sweet Scent L23→L16, Growth L28→L27 |
| Venusaur | Acid L10, Sludge L25, Seed Bomb L30, Body Slam L34, Energy Ball L40, Sludge Bomb L43 | Sleep Powder L13→L11, Poison Powder L13→L11, Sweet Scent L23→L16, Growth L28→L27, Worry Seed L39→L36, Synthesis L45→L39, Solarbeam L53→L46 |
| Charmander | Leer L13, Rage L13, Fire Punch L19, Flame Wheel L19, Bite L23, Dragon Claw L38, Body Slam L42, Slam L50, Fire Blast L52 | Fire Spin L43→L15, Fire Fang L25→L22, Slash L34→L29 |
| Charmeleon | Leer L13, Rage L13, Fire Punch L19, Flame Wheel L19, Bite L23, Dragon Claw L38, Body Slam L42, Slam L48, Fire Blast L52 | Fire Spin L50→L15, Fire Fang L28→L22, Slash L39→L29, Flamethrower L43→L31, Inferno L54→L49 |
| Charizard | Tailwind L1, Rage L13, Fire Punch L19, Flame Wheel L19, Bite L23, Body Slam L42, Slam L48 | Fire Spin L56→L15, Fire Fang L28→L22, Slash L41→L29, Flamethrower L47→L31, Inferno L62→L49 |
| Squirtle | Bubblebeam L21, Soak L26, Body Slam L27, Waterfall L33, Ice Beam L45 | Bubble L13→L5, Withdraw L10→L9, Bite L16→L15, Rapid Spin L19→L17, Protect L22→L20, Water Pulse L25→L22, Skull Bash L31→L30, Iron Defense L34→L33 |
| Wartortle | Bubblebeam L21, Soak L26, Body Slam L27, Waterfall L33, Ice Beam L45 | Withdraw L10→L9, Bubble L13→L12, Bite L17→L15, Rapid Spin L21→L17, Protect L25→L20, Water Pulse L29→L22, Skull Bash L37→L30, Rain Dance L45→L33, Iron Defense L41→L33, Hydro Pump L49→L47 |
| Blastoise | Dragon Pulse L1, Bubblebeam L21, Soak L26, Body Slam L27, Waterfall L33, Ice Beam L45, Hydro Cannon L55 | Bubble L13→L12, Bite L17→L15, Rapid Spin L21→L17, Protect L25→L20, Water Pulse L29→L22, Skull Bash L40→L30, Rain Dance L54→L33, Iron Defense L47→L33, Hydro Pump L60→L47 |
| Metapod | Tackle L1, String Shot L1 |  |
| Butterfree | Tackle L1, Harden L1, String Shot L1, Leech Life L10, Giga Drain L27, Captivate L30, Signal Beam L37, Synchronoise L42 | Supersonic L23→L17, Whirlwind L29→L21, Psychic L37→L32, Air Slash L43→L32 |
| Kakuna | Poison Sting L1, String Shot L1 |  |
| Beedrill | String Shot L1, Harden L1, Poison Sting L1, Leech Life L10, Acid L21, Sludge L25, Spike Cannon L25, Swords Dance L30, Drill Run L37 | Pin Missile L32→L10, Rage L14→L10, Focus Energy L20→L12, Toxic Spikes L29→L21, Fell Stinger L44→L23, U-turn L38→L30, Poison Jab L35→L32 |
| Pidgey | Mud-Slap L24, Agility L28, Take Down L29, Sky Attack L42, Hyper Voice L49, Brave Bird L53 | Sand Attack L5→L4, Gust L9→L6, Quick Attack L13→L10, Whirlwind L17→L13, Twister L21→L16, Wing Attack L25→L19, Feather Dance L29→L22, Air Slash L49→L31, Roost L37→L34, Mirror Move L45→L39 |
| Pidgeotto | Mud-Slap L24, Agility L28, Take Down L29, Sky Attack L42, Hyper Voice L49, Brave Bird L53 | Quick Attack L13→L10, Whirlwind L17→L13, Twister L22→L16, Wing Attack L27→L18, Feather Dance L32→L22, Air Slash L57→L31, Roost L42→L34, Mirror Move L52→L39, Tailwind L47→L46 |
| Pidgeot | Feint L1, Mud-Slap L24, Agility L28, Take Down L29, Extremespeed L36, Sky Attack L40, Hyper Voice L49, Brave Bird L53 | Whirlwind L17→L13, Twister L22→L16, Wing Attack L27→L18, Feather Dance L32→L22, Air Slash L62→L31, Roost L44→L34, Mirror Move L56→L39, Tailwind L50→L46 |
| Rattata | Dig L23, Take Down L26 | Bite L10→L9, Assurance L19→L18 |
| Raticate | Ice Fang L1, Fire Fang L1, Thunder Fang L1, Dig L23, Take Down L26 | Bite L10→L9, Assurance L19→L18, Crunch L24→L23, Super Fang L34→L28, Endeavor L44→L41 |
| Spearow | Swift L18, Take Down L21, Sharpen L26, Whirlwind L28, Drill Run L36, Brave Bird L43, Thrash L47 | Focus Energy L29→L7, Fury Attack L11→L10, Drill Peck L36→L24 |
| Fearow | Swift L18, Take Down L21, Sharpen L26, Whirlwind L28, Agility L40, Brave Bird L43, Thrash L47 | Focus Energy L32→L1, Fury Attack L11→L10, Drill Peck L41→L24 |
| Ekans | Poison Fang L18, Substitute L22, Sludge L27, Crunch L28, Poison Jab L33, Sludge Bomb L36, Foul Play L48 | Bite L9→L6, Glare L12→L10, Acid L20→L13, Screech L17→L15, Gastro Acid L36→L20, Haze L41→L22, Acid Spray L28→L24, Mud Bomb L33→L30, Coil L44→L42, Gunk Shot L49→L45 |
| Arbok | Poison Fang L18, Substitute L22, Sludge L27, Poison Jab L33, Sludge Bomb L36 | Glare L12→L10, Acid L20→L13, Screech L17→L15, Gastro Acid L44→L20, Haze L51→L22, Acid Spray L32→L24, Stockpile L27→L26, Swallow L27→L26, Spit Up L27→L26, Mud Bomb L39→L30, Belch L48→L39, Coil L56→L42, Gunk Shot L63→L45 |
| Pikachu | Headbutt L18, Thunderpunch L20, Iron Tail L44, Volt Tackle L50 | Growl L5→L4, Quick Attack L10→L6, Thunder Wave L18→L10, Spark L26→L13, Double Team L23→L16, Discharge L34→L27, Agility L45→L30, Light Screen L53→L40, Thunder L58→L48 |
| Raichu | Growl L1, Thunder Wave L1, Nasty Plot L1, Spark L13, Double Team L15, Headbutt L18, Thunderpunch L20, Slam L20, Electro Ball L21, Nuzzle L23, Discharge L27, Agility L30, Feint L33, Light Screen L40, Thunder L41, Iron Tail L44, Volt Tackle L53 |  |
| Sandshrew | Mud-Slap L9, Metal Claw L16, Cut L28, Drill Run L30, Sandstorm L32, X-Scissor L38, Spike Cannon L46 | Fury Swipes L20→L1, Sand Attack L3→L1, Poison Sting L5→L3, Sand Tomb L23→L5, Magnitude L14→L12, Dig L30→L14, Earthquake L46→L33 |
| Sandslash | Mud-Slap L9, Metal Claw L16, Spike Cannon L24, Cut L28, Drill Run L30, Sandstorm L32, X-Scissor L38 | Fury Swipes L20→L1, Sand Tomb L24→L5, Magnitude L14→L12, Dig L33→L14, Earthquake L53→L30, Swords Dance L43→L42 |
| Nidoran♀ | Dig L26, Headbutt L30, Sludge Bomb L32 | Tail Whip L7→L4, Poison Sting L13→L6, Bite L21→L8, Double Kick L9→L8, Fury Swipes L19→L14, Helping Hand L25→L19, Poison Fang L45→L22, Toxic Spikes L31→L30, Flatter L33→L32 |
| Nidorina | Headbutt L21, Dig L24, Sludge L32, Sludge Bomb L32, Earthquake L40 | Tail Whip L7→L1, Poison Sting L13→L6, Bite L23→L8, Double Kick L9→L8, Fury Swipes L20→L14, Helping Hand L28→L19, Poison Fang L58→L22, Toxic Spikes L35→L30, Flatter L38→L32, Crunch L43→L41, Captivate L50→L44 |
| Nidoqueen | Dig L1, Growl L1, Fury Swipes L1, Headbutt L8, Bite L17, Helping Hand L19, Poison Fang L22, Magnitude L23, Toxic Spikes L30, Sludge L32, Sludge Bomb L32, Flatter L32, Earthquake L40, Crunch L41, Captivate L44 |  |
| Nidoran♂ | Poison Tail L22, Dig L26 | Focus Energy L7→L4, Poison Sting L13→L6, Double Kick L9→L8, Fury Attack L19→L14, Horn Attack L21→L17, Helping Hand L25→L19, Toxic Spikes L31→L30, Flatter L33→L32, Horn Drill L45→L41 |
| Nidorino | Bite L21, Poison Tail L22, Dig L24, Sludge L32, Sludge Bomb L37, Earthquake L40 | Focus Energy L7→L1, Double Kick L9→L8, Poison Sting L13→L11, Fury Attack L20→L14, Horn Attack L23→L17, Helping Hand L28→L19, Toxic Spikes L35→L30, Flatter L38→L32, Horn Drill L58→L38, Poison Jab L43→L38, Captivate L50→L44 |
| Nidoking | Dig L1, Fury Attack L1, Leer L1, Horn Attack L17, Helping Hand L19, Poison Tail L22, Magnitude L26, Toxic Spikes L30, Sludge L32, Flatter L32, Earthquake L36, Sludge Bomb L36, Poison Jab L38, Horn Drill L41, Captivate L44 |  |
| Clefairy | Dazzling Gleam L30, Light Screen L43 | Defense Curl L13→L12, Follow Me L16→L14, Minimize L25→L19, Stored Power L28→L27, Metronome L31→L30, Body Slam L40→L35, Gravity L49→L42 |
| Clefable | Dazzling Gleam L30, Light Screen L41 | Defense Curl L13→L12, Follow Me L16→L14, Minimize L25→L19, Stored Power L28→L27, Cosmic Power L34→L33, Body Slam L40→L35, Moonlight L43→L37, Gravity L49→L42, Meteor Mash L50→L45, Healing Wish L55→L53, After You L58→L55 |
| Vulpix | Flame Wheel L19, Reflect L25, Shadow Ball L36, Night Shade L37, Sunny Day L40, Nasty Plot L51 | Tail Whip L4→L1, Roar L7→L4, Baby-Doll Eyes L9→L6, Quick Attack L10→L7, Fire Spin L15→L11, Feint Attack L23→L17, Flame Burst L28→L19, Hex L26→L25, Safeguard L34→L27, Flamethrower L36→L30, Captivate L47→L37, Fire Blast L42→L40, Inferno L50→L47 |
| Ninetales | Mystical Fire L1, Flame Wheel L19, Reflect L25, Shadow Ball L36, Night Shade L37, Sunny Day L40 | Tail Whip L4→L1, Roar L7→L1, Baby-Doll Eyes L9→L1, Fire Spin L15→L11, Will-O-Wisp L20→L17, Feint Attack L23→L17, Flame Burst L28→L19, Hex L26→L25, Imprison L39→L26, Flamethrower L36→L29, Captivate L47→L37, Fire Blast L42→L40, Inferno L50→L47 |
| Jigglypuff | Charm L7, Fake Tears L17, Lovely Kiss L22, Encore L33, Play Rough L33, Dazzling Gleam L41, Perish Song L48, Moonblast L51 | Pound L5→L1, Play Nice L9→L5, Double Slap L17→L8, Disable L14→L10, Rollout L20→L12, Round L22→L15, Rest L30→L24, Body Slam L32→L25, Hyper Voice L41→L36, Double-Edge L45→L41 |
| Wigglytuff | Boomburst L1, Charm L7, Fake Tears L17, Lovely Kiss L22, Encore L33, Dazzling Gleam L41, Perish Song L48, Moonblast L51 | Pound L5→L1, Play Nice L9→L1, Rollout L20→L12, Round L22→L15, Rest L30→L24, Body Slam L32→L25, Hyper Voice L41→L36, Double-Edge L45→L39 |
| Zubat | Gust L4, Acid L27, Sludge L27, Sludge Bomb L36, Cross Poison L38 | Swift L23→L19, Mean Look L29→L27, Haze L35→L34 |
| Golbat | Gust L1, Acid L27, Sludge L27, Acrobatics L31, Sludge Bomb L36, Cross Poison L38 | Swift L24→L19, Poison Fang L27→L25, Mean Look L32→L27, Haze L40→L34, Air Slash L48→L41, Quick Guard L51→L43 |
| Oddish | Tackle L1, Leech Seed L8, Sludge L23, Sludge Bomb L36 | Sweet Scent L5→L4, Poisonpowder L13→L5, Acid L9→L8, Stun Spore L14→L12, Mega Drain L19→L13, Sleep Powder L15→L13, Lucky Chant L23→L20, Grassy Terrain L47→L26, Natural Gift L39→L28 |
| Gloom | Tackle L1, Leech Seed L8, Sludge L23, Sludge Bomb L36, Solarbeam L50, Moonblast L51 | Poison Powder L13→L11, Stun Spore L14→L12, Mega Drain L19→L13, Sleep Powder L15→L13, Lucky Chant L24→L20, Grassy Terrain L54→L26, Moonlight L29→L28, Natural Gift L44→L28, Giga Drain L34→L31, Petal Dance L59→L35, Toxic L39→L35 |
| Vileplume | Tackle L1, Absorb L1, Acid L1, Sweet Scent L1, Leech Seed L8, Sleep Powder L13, Lucky Chant L20, Sludge L23, Grassy Terrain L26, Moonlight L28, Natural Gift L28, Giga Drain L31, Toxic L35, Moonblast L51 | Petal Blizzard L49→L1, Sludge Bomb L42→L36, Petal Dance L59→L40, Solarbeam L69→L50 |
| Paras | Mega Drain L13, Twineedle L29, Seed Bomb L34, Swords Dance L37, Moonlight L46 | Absorb L11→L3, Leech Life L30→L8, Growth L33→L15, Slash L25→L21, Giga Drain L38→L26, Aromatherapy L43→L31, Rage Powder L49→L40, X-Scissor L54→L43 |
| Parasect | Mega Drain L13, Infestation L24, Twineedle L29, Seed Bomb L34, Swords Dance L37, Moonlight L46 | Growth L34→L15, Slash L25→L21, Giga Drain L38→L26, Aromatherapy L43→L31, Rage Powder L49→L40, X-Scissor L54→L43 |
| Venonat | Infestation L23, Skill Swap L33, Endeavor L38, Sludge Bomb L42, Bug Buzz L48 | Supersonic L5→L4, Confusion L11→L7, Poison Powder L13→L9, Leech Life L35→L12, Poison Fang L41→L16, Stun Spore L23→L18, Sleep Powder L29→L26, Zen Headbutt L37→L30, Psychic L47→L41 |
| Venomoth | Tailwind L1, Acid L25, Skill Swap L33, Sludge Bomb L42, Sludge L46 | Confusion L11→L7, Poison Powder L13→L9, Leech Life L37→L12, Poison Fang L47→L16, Stun Spore L23→L18, Sleep Powder L29→L26, Zen Headbutt L41→L30, Psychic L55→L41 |
| Diglett | Rototiller L1, Pursuit L12, Rock Tomb L18, Rock Slide L33, Screech L35, Sandstorm L35, Night Slash L43 | Growl L4→L3, Astonish L7→L5, Mud-Slap L10→L7, Magnitude L14→L10, Bulldoze L18→L15, Slash L35→L21, Dig L31→L24 |
| Dugtrio | Pursuit L12, Rock Tomb L18, Rock Slide L33, Screech L35, Sandstorm L35 | Astonish L7→L5, Mud-Slap L10→L7, Magnitude L14→L10, Bulldoze L18→L15, Slash L41→L21, Dig L35→L24, Earthquake L47→L39, Fissure L53→L48 |
| Meowth | Swift L20, Take Down L28, Power Gem L32, Snatch L36, Double-Edge L38, Swagger L40, Knock Off L43, Hyper Beam L45, Trump Card L48 | Bite L6→L1, Fake Out L9→L7, Fury Swipes L14→L8, Pay Day L30→L12, Captivate L46→L15, Feint Attack L22→L17, Taunt L25→L22, Slash L33→L24, Assurance L41→L26, Feint L50→L29, Night Slash L49→L34 |
| Persian | Pay Day L12, Swift L20, Take Down L28, Snatch L36, Double-Edge L38, Swagger L40, Knock Off L43, Trump Card L48 | Fury Swipes L14→L8, Captivate L56→L15, Feint Attack L22→L17, Taunt L25→L22, Assurance L49→L26, Feint L65→L29, Night Slash L61→L34 |
| Psyduck | Bubblebeam L17, Signal Beam L29, Scald L34, Psychic L37, Power Gem L42 | Tail Whip L4→L1, Water Gun L7→L4, Confusion L10→L7, Disable L19→L10, Fury Swipes L13→L10, Water Pulse L16→L13, Screech L22→L18, Zen Headbutt L25→L21, Aqua Tail L28→L24, Psych Up L34→L26, Amnesia L37→L29 |
| Golduck | Bubblebeam L17, Signal Beam L29, Calm Mind L31, Scald L34 | Amnesia L37→L1, Confusion L10→L7, Fury Swipes L13→L10, Water Pulse L16→L13, Screech L22→L18, Zen Headbutt L25→L21, Aqua Tail L28→L24, Psych Up L34→L26, Psychic L49→L37, Hydro Pump L45→L43 |
| Mankey | Low Sweep L16, Submission L24, Work Up L26, Mega Punch L30 | Seismic Toss L15→L11, Assurance L26→L14, Screech L40→L19, Final Gambit L50→L48 |
| Primeape | Shadow Punch L1, Low Sweep L16, Covet L21, Submission L24, Work Up L26, Mega Punch L30 | Seismic Toss L15→L11, Assurance L26→L14, Screech L44→L19, Outrage L53→L52 |
| Growlithe | Growl L1, Snarl L24, Extreme Speed L49 | Ember L6→L1, Leer L8→L6, Odor Sleuth L10→L8, Helping Hand L12→L10, Flame Wheel L17→L13, Take Down L23→L16, Retaliate L32→L31 |
| Arcanine | Growl L1, Snarl L24 | Agility L30→L1, Ember L6→L1, Leer L8→L6, Helping Hand L12→L10, Flame Wheel L17→L13, Take Down L23→L16, Retaliate L32→L31 |
| Poliwag | Mind Reader L1, Mist L4, Helping Hand L27, Muddy Water L31, Amnesia L36, Double-Edge L49 | Doubleslap L15→L1, Water Gun L5→L1, Hypnosis L8→L1, Bubble L11→L10, Mud Shot L28→L15, Bubble Beam L25→L18, Wake-Up Slap L35→L34, Mud Bomb L41→L39 |
| Poliwhirl | Mist L1, Mind Reader L1, Karate Chop L25, Helping Hand L27, Ice Punch L30, Muddy Water L31, Amnesia L36, Double-Edge L49 | Doubleslap L15→L10, Bubble L11→L10, Mud Shot L32→L15, Bubble Beam L27→L18, Wake-Up Slap L43→L34, Mud Bomb L53→L39, Hydro Pump L48→L42 |
| Poliwrath | Mist L1, Karate Chop L1, Ice Punch L1, Bubble L1, Hammer Arm L1, Dive L1, Detect L1, Comet Punch L12, Mach Punch L15, Rain Dance L20, Body Slam L24, Muddy Water L31, Bulk Up L36, Hydro Pump L42, Belly Drum L43, Amnesia L48 | Mind Reader L43→L1 |
| Machop | Assurance L21, Mega Punch L30, Take Down L33, Counter L37, Double-Edge L54 | Submission L33→L28 |
| Machoke | Assurance L21, Mega Punch L30, Body Slam L33, Counter L37, Double-Edge L54 | Submission L37→L28, Cross Chop L47→L40, Bulk Up L43→L40, Scary Face L53→L43, Dynamic Punch L57→L49 |
| Machamp | Bullet Punch L1, Assurance L21, Mega Punch L30, Take Down L33, Counter L37, Double-Edge L54 | Submission L37→L28, Cross Chop L47→L40, Bulk Up L43→L40, Scary Face L53→L43, Dynamic Punch L57→L49 |
| Bellsprout | Headbutt L27, Leaf Tornado L27, Body Slam L30, Sludge Bomb L32, Cross Poison L38, Leaf Blade L40, Leaf Storm L53 | Sweet Scent L32→L1, Growth L7→L5, Wrap L11→L8, Acid L23→L12, Poisonpowder L15→L13, Stun Spore L17→L16, Razor Leaf L25→L20, Sludge L29→L25, Gastro Acid L35→L32, Wring Out L50→L45 |
| Weepinbell | Headbutt L27, Leaf Tornado L27, Body Slam L30, Sludge Bomb L32, Cross Poison L38, Leaf Blade L40, Slam L45, Leaf Storm L53 | Poisonpowder L15→L1, Sweet Scent L35→L1, Acid L24→L12, Stun Spore L17→L16, Razor Leaf L26→L20, Sludge L32→L25, Gastro Acid L39→L32, Wring Out L58→L45 |
| Victreebel | Growth L1, Wrap L1, Acid L1, Poisonpowder L13, Stun Spore L16, Headbutt L27, Body Slam L30, Gastro Acid L32, Knock Off L35, Cross Poison L38, Slam L45, Wring Out L45 | Sludge Bomb L39→L32, Leaf Blade L44→L40 |
| Tentacool | Bubble L1, Whirlpool L9, Water Gun L13, Sludge L25, Sludge Bomb L34 | Supersonic L4→L1, Constrict L7→L3, Acid L10→L6, Water Pulse L16→L13, Wrap L19→L15, Acid Spray L22→L18, Bubble Beam L25→L19, Barrier L28→L26, Poison Jab L31→L29, Brine L34→L33, Screech L37→L36, Sludge Wave L43→L40 |
| Tentacruel | Bubble L1, Whirlpool L9, Water Gun L13, Sludge L20, Sludge Bomb L34 | Water Pulse L16→L13, Wrap L19→L15, Acid Spray L22→L18, Bubble Beam L25→L19, Barrier L28→L26, Poison Jab L32→L29, Brine L36→L33, Screech L40→L36, Sludge Wave L48→L40, Hex L44→L43, Hydro Pump L52→L47 |
| Geodude | Rapid Spin L1, Mud-Slap L6, Dig L21, Steamroller L36, Rock Slide L40 | Mud Sport L4→L1, Rock Throw L16→L9, Smack Down L18→L16, Self-Destruct L24→L21 |
| Graveler | Rapid Spin L1, Mud-Slap L6, Dig L21, Harden L26, Steamroller L36, Rock Slide L40 | Rock Throw L16→L9, Smack Down L18→L16, Self-Destruct L24→L21, Stealth Rock L30→L29, Stone Edge L54→L49 |
| Golem | Rapid Spin L1, Mud-Slap L6, Dig L21, Harden L26, Rollout L26, Rock Slide L40 | Rock Throw L16→L9, Smack Down L18→L16, Self-Destruct L24→L21, Stealth Rock L30→L29, Stone Edge L54→L49 |
| Ponyta | Double Kick L14, Sunny Day L25, Blaze Kick L29, Flamethrower L33, High Jump Kick L42, Double-Edge L49 | Fire Spin L25→L1, Ember L9→L6, Stomp L17→L9, Flame Charge L21→L12, Take Down L29→L22, Bounce L45→L32, Agility L37→L34 |
| Rapidash | Tackle L1, Double Kick L14, Sunny Day L25, Blaze Kick L29, Flamethrower L33, Hi Jump Kick L40, Double-Edge L49 | Fire Spin L25→L1, Stomp L17→L9, Flame Charge L21→L12, Take Down L29→L22, Bounce L45→L32, Agility L37→L34 |
| Slowpoke | Psybeam L25, Waterfall L28, Brine L35, Withdraw L36, Aqua Tail L51 | Water Gun L9→L5, Confusion L14→L11, Disable L19→L15, Headbutt L23→L18, Water Pulse L28→L22, Heal Pulse L58→L27, Zen Headbutt L32→L31, Amnesia L41→L39, Psychic L45→L44, Rain Dance L49→L48, Psych Up L54→L53 |
| Slowbro | Psybeam L25, Waterfall L28, Brine L35, Aqua Tail L51 | Water Gun L9→L5, Confusion L14→L11, Disable L19→L15, Headbutt L23→L18, Water Pulse L28→L22, Zen Headbutt L32→L31, Amnesia L43→L40, Psychic L49→L45, Rain Dance L55→L48, Psych Up L62→L53 |
| Magnemite | Swift L24, Reflect L27, Tri Attack L30, Thunderbolt L33, Electric Terrain L42, Thunder L50 | Sonic Boom L17→L8, Spark L19→L17, Screech L35→L19, Electro Ball L29→L22, Magnet Rise L43→L28, Discharge L37→L36, Gyro Ball L47→L45 |
| Magneton | Swift L24, Reflect L27, Thunderbolt L33, Thunder L50, Refresh L57 | Spark L19→L17, Screech L39→L19, Electro Ball L29→L22, Magnet Rise L53→L28, Discharge L43→L37, Gyro Ball L59→L45 |
| Farfetch'd | Sharpen L9, Wing Attack L18, Baton Pass L28, Drill Peck L31, Body Slam L43 | Knock Off L13→L10, False Swipe L19→L15, Air Cutter L24→L17, Swords Dance L26→L22, Night Slash L33→L25, Acrobatics L37→L31, Feint L43→L33, Air Slash L49→L41 |
| Doduo | Double Kick L11, Low Kick L23, Bounce L24, Acupressure L27, Agility L33, Tri Attack L39, Double-Edge L50, Mega Kick L52 | Uproar L29→L1, Drill Peck L43→L34, Endeavor L47→L37 |
| Dodrio | Double Kick L11, Low Kick L23, Bounce L24, Acupressure L27, Agility L33, Double-Edge L50 | Uproar L29→L1, Blaze Kick L34→L1, Thrash L56→L1, Drill Peck L47→L34, Endeavor L52→L37, Jump Kick L43→L40 |
| Seel | Whirlpool L1, Powder Snow L1, Water Gun L5, Bubblebeam L25, Work Up L27, Avalanche L44, Blizzard L50 | Growl L3→L1, Water Sport L7→L3, Aqua Jet L31→L7, Icy Wind L11→L10, Encore L13→L12, Aqua Ring L23→L15, Aurora Beam L27→L16, Brine L33→L20, Take Down L37→L24, Dive L41→L30, Ice Beam L47→L32, Safeguard L51→L38, Aqua Tail L43→L41, Hail L53→L46 |
| Dewgong | Water Gun L1, Powder Snow L1, Drill Run L1, Whirlpool L1, Water Sport L1, Bubblebeam L25 | Aqua Jet L31→L7, Encore L13→L12, Aqua Ring L23→L15, Brine L33→L20, Aurora Beam L27→L22, Take Down L39→L24, Dive L45→L30, Ice Beam L55→L32, Safeguard L61→L38, Aqua Tail L49→L41, Hail L65→L46 |
| Grimer | Acid L16, Fling L17, Sludge Wave L22, Toxic L24, Mud Shot L26, Payback L27, Poison Jab L30, Body Slam L37, Pain Split L38, Punishment L45 | Mud-Slap L7→L6, Disable L12→L8, Sludge L15→L11, Minimize L21→L12, Mud Bomb L18→L14, Screech L37→L19, Acid Armor L43→L24, Belch L46→L35 |
| Muk | Ice Punch L1, Thunder Punch L1, Acid L16, Fling L17, Sludge Wave L22, Toxic L24, Mud Shot L26, Payback L27, Poison Jab L30 | Disable L12→L1, Fire Punch L32→L1, Sludge L15→L11, Minimize L21→L12, Mud Bomb L18→L14, Screech L37→L19, Acid Armor L46→L24, Belch L52→L35, Memento L57→L48 |
| Shellder | Bubble Beam L22, Blizzard L50, Explosion L55 | Withdraw L4→L1, Supersonic L8→L4, Whirlpool L40→L7, Aurora Beam L37→L12, Protect L16→L14, Leer L20→L17, Ice Shard L28→L17, Clamp L25→L22, Razor Shell L32→L31, Iron Defense L49→L33, Ice Beam L52→L35, Brine L44→L35, Hydro Pump L61→L44, Shell Smash L56→L47 |
| Cloyster | Tackle L1, Clamp L1, Whirlpool L1, Water Gun L10, Leer L17, Ice Shard L17, Bubble Beam L22, Icicle Spear L26, Razor Shell L31, Iron Defense L33, Brine L35, Ice Beam L37, Blizzard L50 |  |
| Gastly | Smog L4, Psywave L15, Clear Smog L18, Poison Gas L23 | Payback L26→L23, Hex L43→L28 |
| Haunter | Smog L1, Psywave L15, Clear Smog L18 | Payback L28→L23, Hex L55→L28, Dream Eater L39→L35, Destiny Bond L50→L48, Nightmare L61→L51 |
| Gengar | Smog L1, Psywave L1, Clear Smog L18 | Payback L28→L23, Hex L55→L28, Dream Eater L39→L35, Destiny Bond L50→L48, Nightmare L61→L51 |
| Onix | Bulldoze L18, Earthquake L40 | Rock Throw L7→L4, Rage L13→L6, Slam L28→L13, Stealth Rock L16→L15, Dig L43→L18, Sandstorm L52→L29, Rock Slide L34→L30, Screech L31→L30, Stone Edge L46→L43, Double-Edge L49→L46 |
| Drowzee | Dream Eater L24, Payback L27, Swagger L30, Skill Swap L35, Zen Headbutt L38, Foul Play L42 | Disable L5→L4, Confusion L9→L6, Headbutt L13→L9, Poison Gas L17→L11, Meditate L21→L14, Psybeam L23→L17, Psych Up L33→L20, Psychic L49→L33, Future Sight L61→L46, Nasty Plot L53→L49 |
| Hypno | Dream Eater L24, Payback L27, Swagger L30 | Headbutt L13→L9, Poison Gas L17→L11, Meditate L21→L14, Psybeam L23→L17, Psych Up L33→L20, Psychic L49→L32 |
| Krabby | Razor Shell L25, Hone Claws L28, Cut L29, X-Scissor L31, Swords Dance L46 | Harden L11→L1, Leer L9→L7, Bubble Beam L15→L11, Mud Shot L19→L14, Metal Claw L21→L17, Brine L39→L20, Stomp L25→L23, Crabhammer L41→L34 |
| Kingler | Hammer Arm L1, Razor Shell L25, Cut L28, Hone Claws L28, X-Scissor L31, Swords Dance L46 | Harden L11→L1, Bubble Beam L15→L11, Mud Shot L19→L14, Metal Claw L21→L17, Brine L51→L20, Stomp L25→L23, Crabhammer L56→L27, Flail L63→L49 |
| Voltorb | Rapid Spin L1, Thunder Wave L14, Thundershock L19, Electric Terrain L21, Thunderbolt L35, Thunder L40, Signal Beam L40, Rain Dance L42, Nasty Plot L54 | Eerie Impulse L6→L4, Swift L20→L17, Discharge L37→L35 |
| Electrode | Volt Tackle L1, Weather Ball L1, Rapid Spin L1, Thunder Wave L14, Thundershock L19, Electric Terrain L21, Thunderbolt L35, Thunder L40, Signal Beam L40 | Spark L9→L1, Swift L20→L17, Discharge L41→L35, Explosion L47→L44, Mirror Coat L58→L49 |
| Exeggcute | Mega Drain L19, Psybeam L28, Grassy Terrain L39, Egg Bomb L40, Soft-Boiled L45 | Reflect L7→L5, Leech Seed L11→L9, Poisonpowder L15→L10, Confusion L19→L13, Natural Gift L37→L30, Solarbeam L43→L42, Bestow L50→L42, Psychic L47→L45 |
| Exeggutor | Stomp L13, Mega Drain L20, Psybeam L28, Growth L30, Grassy Terrain L39, Egg Bomb L40, Soft-Boiled L45 | Reflect L7→L1, Giga Drain L28→L1, Leech Seed L11→L9, Poisonpowder L15→L10, Solarbeam L43→L42, Psychic L47→L45 |
| Cubone | Tackle L1, Earthquake L47, Belly Drum L51, Iron Head L53 | Leer L13→L5, Focus Energy L17→L13, False Swipe L27→L15, Rage L23→L17, Fling L33→L27, Bone Rush L43→L33, Endeavor L41→L37, Double-Edge L51→L41, Retaliate L47→L43 |
| Marowak | Tackle L1, Head Smash L1, Earthquake L46, Belly Drum L51, Iron Head L53 | Leer L13→L5, Focus Energy L17→L13, False Swipe L27→L15, Rage L23→L17, Fling L33→L27, Bone Rush L43→L33, Endeavor L41→L37, Double-Edge L51→L41, Retaliate L47→L43 |
| Hitmonlee | Helping Hand L1, Fake Out L1, Feint L10, Mind Reader L23, Knock Off L27 | Foresight L37→L1, Focus Energy L21→L14, Wide Guard L41→L36 |
| Hitmonchan | Helping Hand L1, Fake Out L1, Foresight L1 | Bullet Punch L16→L14, Feint L21→L17, Drain Punch L37→L20, Mega Punch L46→L23, Ice Punch L33→L27, Thunder Punch L33→L27, Fire Punch L33→L27, Sky Uppercut L41→L30, Detect L50→L41 |
| Lickitung | Pound L1, Headbutt L19, Slam L21, Curse L25, Belly Drum L40 | Wrap L17→L1, Disable L25→L1, Defense Curl L9→L8, Stomp L21→L13, Rollout L33→L17, Chip Away L37→L24, Refresh L45→L29, Me First L41→L40, Screech L49→L43, Power Whip L53→L47, Wring Out L57→L52 |
| Koffing | Rapid Spin L1, Acid L23, Venoshock L25, Amnesia L26, Payback L28, Pain Split L49 | Clear Smog L15→L10, Selfdestruct L23→L15, Sludge L18→L16, Haze L26→L22, Memento L45→L30 |
| Weezing | Acid L23, Venoshock L25, Amnesia L26, Payback L28, Pain Split L49 | Clear Smog L15→L10, Sludge L18→L16, Self-Destruct L23→L20, Haze L26→L22, Memento L57→L30, Explosion L40→L39, Destiny Bond L46→L43, Belch L51→L47 |
| Rhyhorn | Rock Throw L12, Magnitude L23, Dig L24, Rock Slide L36, Double-Edge L56 | Stomp L17→L9, Smack Down L13→L9, Bulldoze L21→L16, Chip Away L25→L19, Take Down L37→L29, Earthquake L45→L39, Horn Drill L53→L40, Megahorn L49→L45 |
| Rhydon | Rock Throw L12, Magnitude L23, Dig L24, Rock Slide L36, Double-Edge L56 | Smack Down L13→L1, Bulldoze L21→L16, Chip Away L25→L19, Take Down L37→L29, Earthquake L48→L39, Megahorn L55→L45 |
| Chansey | Helping Hand L14, Disarming Voice L24, Heal Bell L42, Hyper Voice L46, Mega Punch L50 | Tail Whip L5→L4, Refresh L9→L6, Double Slap L12→L8, Softboiled L16→L10, Echoed Voice L30→L10, Bestow L20→L12, Take Down L27→L17, Minimize L23→L18, Sing L31→L22, Fling L35→L27, Egg Bomb L44→L28, Heal Pulse L39→L32, Light Screen L50→L37, Healing Wish L57→L49 |
| Tangela | Energy Ball L43, Morning Sun L55 | Absorb L10→L1, Poison Powder L14→L10, Bind L17→L13, Growth L20→L16, Mega Drain L23→L19, Knock Off L27→L22, Stun Spore L30→L23, Tickle L44→L28, Natural Gift L32→L28, Giga Drain L34→L31, Ancient Power L36→L34, Body Slam L39→L37 |
| Kangaskhan | Pound L1, Focus Energy L8, Circle Throw L29, Double-Edge L48 | Tail Whip L10→L1, Fake Out L7→L5, Bite L13→L12, Chip Away L31→L15, Mega Punch L25→L24, Dizzy Punch L34→L25, Crunch L37→L36, Body Slam L40→L37, Endure L43→L41, Reversal L50→L44 |
| Horsea | Bubblebeam L22, Aurora Beam L24, Dragon Rage L26, Dragon Breath L28, Waterfall L33, Flail L36 | Leer L9→L7, Water Gun L13→L10, Twister L17→L14, Agility L36→L26 |
| Seadra | Bubblebeam L22, Aurora Beam L24, Dragon Rage L26, Dragon Breath L28, Waterfall L33, Flail L38, Slam L41, Body Slam L47 | Twister L17→L14, Agility L36→L26, Dragon Pulse L45→L42, Dragon Dance L52→L50 |
| Goldeen | Bubble L1, Water Gun L3, Drill Peck L27, Swords Dance L30, Rain Dance L32, Aqua Tail L38, Hydro Pump L50 | Waterfall L32→L15, Fury Attack L24→L19, Horn Drill L40→L34, Megahorn L45→L35 |
| Seaking | Bubble L1, Water Gun L1, Drill Run L1, Drill Peck L27, Swords Dance L30, Rain Dance L32, Aqua Tail L38, Hydro Pump L50 | Waterfall L32→L15, Fury Attack L24→L19, Horn Drill L40→L34 |
| Staryu | Confusion L10, Psybeam L25, Psyshock L40, Refresh L55 | Camouflage L22→L1, Reflect Type L35→L10, Swift L16→L15, Bubble Beam L18→L16, Gyro Ball L24→L22, Light Screen L46→L27, Confuse Ray L40→L33, Psychic L42→L37, Cosmic Power L49→L41, Hydro Pump L53→L49 |
| Starmie | Confusion L1, Gravity L1, Icy Wind L1, Signal Beam L19, Psybeam L25, Psyshock L40, Refresh L55 | Swift L16→L1, Bubblebeam L18→L1, Water Gun L4→L1, Camouflage L22→L1, Reflect Type L35→L10, Gyro Ball L24→L22, Light Screen L46→L27, Psychic L42→L37, Cosmic Power L49→L41, Hydro Pump L53→L46 |
| Scyther | Razor Wind L1, Cut L15, Twineedle L42, Acrobatics L52 | Fury Cutter L25→L1, Pursuit L9→L8, False Swipe L13→L11, Slash L29→L28, Double Team L37→L31, Air Slash L50→L35, X-Scissor L41→L40, Night Slash L45→L44, Double Hit L49→L48, Feint L61→L57 |
| Jynx | Confusion L13, Icy Wind L13, Captivate L19, Psybeam L22, Frost Breath L28, Psychic L38, Ice Beam L41 | Heart Stamp L21→L10, Double Slap L15→L13, Ice Punch L18→L16, Body Slam L44→L43, Wring Out L49→L46, Blizzard L60→L54 |
| Electabuzz | Spark L17, Work Up L21, Mega Punch L32, Discharge L35, Electric Terrain L44, Cross Chop L48 | Low Kick L8→L6, Shock Wave L15→L9, Thunder Wave L19→L16, Electro Ball L22→L19, Screech L42→L25, Thunder Punch L29→L25, Thunderbolt L49→L42, Thunder L55→L52 |
| Magmar | Flame Wheel L17, Work Up L21, Will-O-Wisp L22, Poison Gas L25, Mega Punch L32 | Smokescreen L8→L6, Fire Spin L15→L9, Clear Smog L19→L16, Flame Burst L22→L19, Confuse Ray L27→L20, Fire Punch L29→L25, Sunny Day L42→L30, Lava Plume L36→L35, Flamethrower L46→L39, Fire Blast L55→L50 |
| Pinsir | Twineedle L1, Leech Life L1, Bug Bite L16, Double Hit L24, Slash L42, Megahorn L44 | Seismic Toss L8→L1, Harden L11→L5, Vital Throw L18→L10, Revenge L15→L13, Guillotine L50→L37 |
| Tauros | Refresh L1, Rock Climb L1, Iron Head L1, Outrage L1, Captivate L1, Leer L15, Stomp L19, Headbutt L22, Punishment L29, Take Down L32, Superpower L50 | Tail Whip L3→L1, Rage L5→L4, Horn Attack L8→L7, Rest L19→L18, Work Up L29→L25, Swagger L48→L40, Thrash L55→L45, Double-Edge L63→L50, Giga Impact L71→L60 |
| Gyarados | Tackle L1, Gust L20, Waterfall L25, Bounce L44, Slam L48 | Leer L21→L1, Hyper Beam L54→L50 |
| Lapras | Icy Wind L15, Aurora Beam L23, Waterfall L34, Surf L43, Heal Pulse L46, Blizzard L55 | Brine L37→L29, Safeguard L43→L33 |
| Eevee | Double Kick L14, Headbutt L22, Focus Energy L30, Wish L35, Jump Kick L36 | Sand Attack L5→L4, Quick Attack L13→L6, Bite L17→L9, Charm L29→L20, Baton Pass L33→L30 |
| Vaporeon | Bubble L1, Growl L1, Icy Wind L1, Jump Kick L1, Mist L12, Double Kick L14, Bite L17, Bubblebeam L26, Brine L29, Rest L47, Ice Beam L52 | Sand Attack L5→L4, Quick Attack L13→L6, Aqua Ring L25→L22 |
| Jolteon | Growl L1, Magnet Rise L1, Jump Kick L1, Charge L12, Bite L17, Eerie Impulse L22, Spark L26, Charge Beam L29, Thunderbolt L36, Electric Terrain L48 | Sand Attack L5→L4, Quick Attack L13→L6, Double Kick L17→L14, Thunder L50→L49 |
| Flareon | Leer L1, Growl L1, Inferno L1, Jump Kick L1, Double Kick L14, Facade L25, Flame Wheel L26, Growth L32, Will-O-Wisp L35, Flamethrower L36, Double-Edge L36 | Sand Attack L5→L4, Quick Attack L13→L6, Fire Spin L25→L12, Scary Face L29→L22, Lava Plume L37→L29 |
| Porygon | Swift L10, Electroweb L18, Barrier L40, Psyshock L44, Hyper Beam L50 | Psybeam L7→L4, Agility L12→L7, Recover L18→L14, Magnet Rise L23→L21, Signal Beam L29→L24, Tri Attack L50→L28, Recycle L34→L28, Discharge L40→L31, Magic Coat L56→L34, Lock-On L45→L41, Zap Cannon L62→L48 |
| Omanyte | Rock Throw L14, Clamp L14, Bubblebeam L18, Horn Attack L22, Spike Cannon L27, Iron Defense L29, Rock Slide L37, Power Gem L38, Earth Power L45, Spikes L51 | Leer L19→L1, Water Gun L10→L5, Rollout L16→L12, Mud Shot L25→L17, Protect L34→L23, Ancient Power L37→L26, Tickle L43→L35, Hydro Pump L55→L46, Shell Smash L50→L49 |
| Omastar | Stealth Rock L1, Rock Throw L14, Clamp L14, Bubblebeam L18, Iron Defense L29, Rock Slide L37, Power Gem L38, Earth Power L45, Spikes L51 | Leer L19→L1, Water Gun L10→L1, Rollout L16→L12, Mud Shot L25→L17, Protect L34→L23, Ancient Power L37→L26, Tickle L43→L35, Hydro Pump L55→L46, Shell Smash L50→L49 |
| Kabuto | Rock Throw L6, Water Gun L11, Smack Down L15, Mega Drain L20, Metal Sound L21, Slash L32, Rock Slide L36, Swords Dance L42, X-Scissor L43, Hydro Pump L48, Stone Edge L53 | Leer L11→L1, Absorb L6→L1, Sand Attack L21→L1, Ancient Power L46→L26, Aqua Jet L31→L28 |
| Kabutops | Rock Throw L1, Water Gun L11, Smack Down L15, Mega Drain L20, Metal Sound L21, Rock Slide L36, Swords Dance L42, X-Scissor L43, Hydro Pump L48, Stone Edge L53 | Sand Attack L21→L1, Ancient Power L46→L26, Aqua Jet L31→L28 |
| Aerodactyl | Gust L1, Rock Throw L27, Double-Edge L45, Dragon Claw L50, Stone Edge L60 | Agility L17→L15, Ancient Power L25→L20, Take Down L41→L25, Sky Drop L49→L30, Rock Slide L51→L40, Hyper Beam L65→L50, Giga Impact L81→L65 |
| Snorlax | Harden L33, Hammer Arm L62 | Block L41→L17, Rollout L36→L25, Crunch L49→L44, Heavy Slam L50→L49 |
| Articuno | Extrasensory L1, Heal Bell L1, Defog L1, Haze L13, Air Cutter L15, Drill Peck L40, Air Slash L40, Sky Attack L55 | Mist L8→L5, Ice Shard L15→L10, Mind Reader L22→L20, Ancient Power L29→L25, Agility L36→L35, Reflect L50→L45, Blizzard L78→L70 |
| Zapdos | Wing Attack L1, Extrasensory L1, Metal Sound L1, Eerie Impulse L1, Defog L1, Shock Wave L20, Electro Ball L30, Thunderbolt L45, Sky Attack L55, Baton Pass L61, Tailwind L80 | Thunder Wave L8→L5, Detect L15→L10, Pluck L22→L15, Ancient Power L29→L25, Agility L43→L35, Drill Peck L71→L42, Light Screen L64→L45, Thunder L78→L70 |
| Moltres | Extrasensory L1, Whirlwind L1, Defog L1, Incinerate L15, Growth L20, Flame Burst L30, Drill Peck L40, Fire Blast L51, Tailwind L80 | Fire Spin L8→L5, Endure L22→L10, Ancient Power L29→L25, Air Slash L50→L40, Sky Attack L78→L55, Solar Beam L71→L65 |
| Dratini | Tackle L1, Headbutt L18, Dragon Breath L31, Tri Attack L53 | Twister L11→L9, Dragon Rage L15→L14, Agility L25→L22, Dragon Tail L31→L27, Safeguard L45→L40, Outrage L55→L45, Dragon Dance L51→L48, Hyper Beam L61→L54 |
| Dragonair | Tackle L1, Headbutt L18, Dragon Breath L31, Tri Attack L53 | Dragon Rage L15→L14, Agility L25→L22, Dragon Tail L33→L27, Aqua Tail L39→L35, Safeguard L53→L40, Dragon Rush L47→L44, Dragon Dance L61→L48, Outrage L67→L50, Hyper Beam L75→L61 |
| Dragonite | Tackle L1, Heal Bell L1, Extreme Speed L1, Headbutt L18, Dragon Breath L31, Tri Attack L53 | Dragon Rage L15→L14, Agility L25→L22, Dragon Tail L33→L27, Aqua Tail L39→L35, Safeguard L53→L40, Dragon Rush L47→L44, Dragon Dance L61→L48, Outrage L67→L56, Hyper Beam L75→L61 |
| Mew | Sky Attack L1, Superpower L1, Knock Off L1, Iron Tail L1, Icy Wind L1, Soft-Boiled L1, Stealth Rock L1, Helping Hand L1, Trick L1, Defog L1, Psywave L1, Hyper Voice L10, Confusion L15, Psybeam L25 |  |
| Chikorita | Leech Seed L9, Mega Drain L21, Giga Drain L26, Seed Bomb L39, Heal Pulse L42, Sunny Day L46 | Razor Leaf L6→L4, Poison Powder L9→L6, Reflect L17→L12, Magical Leaf L20→L15, Natural Gift L23→L20, Light Screen L31→L23, Body Slam L34→L30, Safeguard L39→L34 |
| Bayleef | Leech Seed L9, Mega Drain L21, Giga Drain L26, Seed Bomb L39, Heal Pulse L42, Sunny Day L46 | Reflect L18→L12, Magical Leaf L20→L15, Natural Gift L26→L20, Light Screen L36→L23, Body Slam L40→L30, Safeguard L46→L34, Solarbeam L54→L45 |
| Meganium | Power Whip L1, Weather Ball L1, Leech Seed L9, Mega Drain L21 | Reflect L18→L12, Magical Leaf L20→L15, Natural Gift L26→L20, Light Screen L36→L23, Body Slam L40→L30, Safeguard L46→L34, Solarbeam L54→L45 |
| Cyndaquil | Work Up L25, Sunny Day L34, Endure L47, Fire Blast L50, Heat Wave L51 | Ember L10→L4, Quick Attack L13→L10, Defense Curl L22→L12, Flame Wheel L19→L16, Swift L31→L19, Flame Charge L28→L23, Lava Plume L37→L29, Flamethrower L40→L31, Rollout L49→L31, Inferno L46→L42, Double-Edge L55→L45 |
| Quilava | Work Up L25, Sunny Day L34, Heat Wave L45, Endure L47, Fire Blast L50 | Ember L10→L1, Quick Attack L13→L10, Defense Curl L24→L12, Flame Wheel L20→L16, Swift L31→L19, Flame Charge L35→L23, Lava Plume L42→L29, Flamethrower L46→L31, Rollout L57→L31, Inferno L53→L42, Double-Edge L64→L45 |
| Typhlosion | Thunder Punch L1, Work Up L25, Sunny Day L34, Heat Wave L45 | Quick Attack L13→L10, Defense Curl L24→L12, Flame Wheel L20→L16, Swift L31→L19, Flame Charge L35→L23, Lava Plume L42→L29, Flamethrower L46→L31, Rollout L57→L31, Inferno L53→L42 |
| Totodile | Bubble Beam L17, Agility L25, Dive L28 | Water Gun L6→L4, Bite L13→L11, Scary Face L15→L13, Chip Away L29→L22, Aqua Tail L43→L40 |
| Croconaw | Bubble Beam L17, Agility L25, Dive L28 | Bite L13→L11, Scary Face L15→L13, Ice Fang L21→L20, Chip Away L33→L22, Slash L39→L35, Screech L42→L37, Aqua Tail L51→L40, Hydro Pump L60→L50, Superpower L57→L51 |
| Feraligatr | Dynamic Punch L1, Bubble Beam L17, Circle Throw L22, Dive L28, Outrage L47 | Bite L13→L11, Scary Face L15→L13, Ice Fang L21→L20, Slash L39→L35, Screech L42→L37, Aqua Tail L51→L40, Hydro Pump L60→L50, Superpower L57→L51 |
| Sentret | Thief L9, Pursuit L16, Dig L20, Coil L22, Extremespeed L30, Double-Edge L43 | Quick Attack L7→L6, Helping Hand L16→L10, Fury Swipes L13→L12, Headbutt L25→L15, Baton Pass L39→L28 |
| Furret | Thief L1, Tackle L1, Hyper Voice L1, Pursuit L16, Dig L20, Extremespeed L30 | Helping Hand L17→L10, Fury Swipes L13→L12, Headbutt L28→L15, Baton Pass L40→L28, Sucker Punch L36→L34, Amnesia L44→L40, Double-Edge L56→L43, Me First L50→L46 |
| Hoothoot | Take Down L18, Psybeam L20, Light Screen L22, Wing Attack L24, Mirror Coat L30, Psychic L40, Hyper Voice L41, Defog L43, Future Sight L50 | Peck L7→L6, Echoed Voice L13→L10, Psycho Shift L19→L16, Roost L37→L29, Dream Eater L46→L45 |
| Noctowl | Future Sight L1, Take Down L18, Psybeam L20, Light Screen L22, Wing Attack L24, Mirror Coat L30, Psychic L40 | Echoed Voice L13→L10, Psycho Shift L19→L16, Roost L43→L29, Air Slash L35→L33 |
| Ledyba | Leech Life L6, Swift L10, Silver Wind L18, Work Up L22, Signal Beam L27, Giga Drain L36, Barrier L41, Me First L46 | Supersonic L5→L3, Baton Pass L26→L20, Agility L29→L24, Air Slash L36→L32 |
| Ledian | Leech Life L1, Power Swap L1, Guard Swap L1, Swift L1, Silver Wind L18, Work Up L22, Signal Beam L27 | Baton Pass L29→L20, Agility L33→L24, Air Slash L42→L32, Bug Buzz L40→L39, Double-Edge L47→L44 |
| Spinarak | Leech Life L5, Fury Swipes L10, Poison Fang L13, Twineedle L18, Fell Stinger L22, Giga Drain L25, Psychic L30, Megahorn L43, Knock Off L44 | Scary Face L12→L1, Night Shade L15→L8, Shadow Sneak L19→L15, Spider Web L29→L20, Poison Jab L43→L27, Pin Missile L36→L35, Sticky Web L50→L38 |
| Ariados | Leech Life L1 | Night Shade L15→L8, Shadow Sneak L19→L15, Spider Web L32→L20, Poison Jab L47→L27, Pin Missile L41→L35, Sticky Web L52→L38, Cross Poison L44→L41 |
| Crobat | Gust L1, Giga Drain L1, Sludge L27, Acrobatics L31, Sludge Bomb L36, X-Scissor L46, Toxic L50 | Swift L24→L19, Poison Fang L27→L25, Mean Look L32→L27, Haze L40→L34, Air Slash L48→L41, Quick Guard L51→L43 |
| Chinchou | Take Down L15, Thunderbolt L33, Rain Dance L33, Dive L35, Thunder L42, Charge L44 | Flail L31→L1, Thunder Wave L6→L5, Spark L23→L19, Signal Beam L28→L26, Discharge L34→L30, Ion Deluge L47→L38 |
| Lanturn | Take Down L15, Thunderbolt L33, Rain Dance L33, Dive L35, Thunder L42 | Flail L31→L1, Spark L23→L19, Signal Beam L28→L26, Discharge L34→L30, Ion Deluge L47→L38, Hydro Pump L45→L41 |
| Togepi | Helping Hand L1, Fairy Wind L1, Return L10, Disarming Voice L20, Swift L25, Dazzling Gleam L35, Tri Attack L43, Soft-Boiled L50 | Sweet Kiss L9→L7, Encore L17→L15, Follow Me L21→L17, Bestow L25→L22, Ancient Power L33→L27, Safeguard L37→L32, Double-Edge L45→L38, After You L53→L47 |
| Togetic | Helping Hand L1, Return L10, Disarming Voice L20, Tailwind L22, Wing Attack L24 | Fairy Wind L14→L1, Encore L17→L15, Follow Me L21→L17, Ancient Power L29→L27, Safeguard L37→L32 |
| Natu | Morning Sun L1, Air Cutter L16, Psybeam L21, Recover L30, Baton Pass L30, Air Slash L31, Wing Attack L40, Drill Peck L40 | Miracle Eye L36→L1, Confusion L15→L4, Teleport L9→L7, Confuse Ray L23→L19, Wish L28→L25, Power Swap L47→L40, Guard Swap L47→L40 |
| Xatu | Ally Switch L1, Air Cutter L16, Psybeam L21, Recover L30, Baton Pass L30, Wing Attack L40 | Confusion L15→L1, Miracle Eye L35→L1, Confuse Ray L23→L19, Wish L29→L25, Psycho Shift L43→L34, Power Swap L53→L40, Guard Swap L53→L40 |
| Mareep | Shock Wave L21, Thunderbolt L47, Natural Gift L47, Tail Glow L62 | Cotton Spore L11→L4, Thundershock L8→L7, Confuse Ray L25→L24 |
| Flaaffy | Shock Wave L21, Thunderbolt L47, Natural Gift L47, Tail Glow L62 | Cotton Spore L11→L1, Charge L16→L15, Take Down L20→L18, Confuse Ray L29→L24, Power Gem L34→L33, Discharge L38→L37, Signal Beam L47→L41, Thunder L56→L52 |
| Ampharos | Shock Wave L21, Thunderbolt L47 | Cotton Spore L11→L1, Charge L16→L15, Take Down L20→L18, Confuse Ray L29→L24, Power Gem L35→L33, Discharge L38→L37, Light Screen L57→L39, Cotton Guard L46→L44, Thunder L62→L52 |
| Bellossom | Poisonpowder L1, Charm L1, Absorb L1, Sleep Powder L13, Lucky Chant L20, Razor Leaf L23, Grassy Terrain L26, Morning Sun L28, Natural Gift L28, Giga Drain L31, Moonlight L35, Solar Beam L45 | Petal Blizzard L49→L1, Quiver Dance L39→L1, Petal Dance L59→L40 |
| Marill | Double Slap L19, Take Down L22, Aqua Jet L27, Covet L32, Belly Drum L45 | Helping Hand L16→L13, Aqua Ring L26→L24, Rain Dance L31→L28, Superpower L40→L39, Hydro Pump L47→L42 |
| Azumarill | Bounce L1, Double Slap L19, Take Down L22, Aqua Jet L27, Covet L32, Belly Drum L45 | Helping Hand L16→L13, Aqua Ring L29→L24, Rain Dance L35→L28, Superpower L46→L39, Hydro Pump L55→L42 |
| Sudowoodo | Fake Out L1, Submission L28, Curse L37, Thrash L46 | Feint Attack L19→L18, Rock Tomb L26→L20, Block L29→L23, Counter L36→L25, Sucker Punch L40→L34, Head Smash L54→L52 |
| Politoed | Bubble L1, Mist L1, Weather Ball L1, Sweet Kiss L1, Water Gun L1, Water Sport L1, Light Screen L15, Rain Dance L20, Muddy Water L31, Ice Beam L36, Amnesia L36 | Body Slam L34→L24, Bounce L37→L34 |
| Hoppip | Gust L1, Protect L24, Seed Bomb L42, Cotton Guard L45 | Tackle L8→L1, Synthesis L4→L3, Tail Whip L6→L5, Fairy Wind L10→L9, Poisonpowder L12→L10, Bullet Seed L19→L12, Mega Drain L25→L19, Leech Seed L22→L21, Cotton Spore L34→L24, U-turn L37→L26, Giga Drain L43→L30, Worry Seed L40→L38 |
| Skiploom | Gust L1, Protect L24, Seed Bomb L42, Cotton Guard L45 | Fairy Wind L10→L9, Poisonpowder L12→L10, Bullet Seed L20→L12, Mega Drain L28→L19, Leech Seed L24→L21, Cotton Spore L40→L24, U-turn L44→L26, Giga Drain L52→L30, Rage Powder L36→L35, Worry Seed L48→L38, Bounce L56→L48, Memento L60→L52 |
| Jumpluff | Gust L1, Encore L1, Protect L24, Seed Bomb L42, Cotton Guard L45 | Fairy Wind L10→L9, Poisonpowder L12→L10, Bullet Seed L20→L12, Mega Drain L29→L19, Leech Seed L24→L21, Cotton Spore L44→L24, U-turn L49→L26, Giga Drain L59→L30, Rage Powder L39→L35, Worry Seed L54→L38, Bounce L64→L48, Memento L69→L52 |
| Aipom | Pursuit L17, Low Kick L19, Dizzy Punch L28, Fling L35, Fake Out L38, Focus Punch L43, Beat Up L50 | Sand Attack L4→L3, Astonish L8→L6, Fury Swipes L18→L8, Tickle L16→L14, Swift L22→L20 |
| Sunkern | Bullet Seed L24, Petal Dance L30, Earth Power L46 | Grass Whistle L7→L6, Mega Drain L10→L9, Leech Seed L13→L11, Razor Leaf L16→L14, Worry Seed L19→L16, Endeavor L25→L19, Synthesis L28→L25 |
| Sunflora | Agility L1, Endeavor L19, Bullet Seed L24, Synthesis L25, Earth Power L46 | Ingrain L4→L1, Grass Whistle L7→L6, Mega Drain L10→L9, Leech Seed L13→L11, Razor Leaf L16→L14, Worry Seed L19→L16 |
| Yanma | Leech Life L1, Twister L12, Wing Attack L15, Supersonic L20, Signal Beam L24, Twineedle L25, Air Cutter L26, Air Slash L38, Acrobatics L49 | Quick Attack L6→L4, Sonic Boom L15→L10, U-turn L40→L35, Bug Buzz L46→L43 |
| Wooper | Mud-Slap L5, Headbutt L10, Bubble Beam L14, Magnitude L20, Body Slam L25, Aqua Tail L31 | Mud Sport L5→L4, Mud Shot L9→L7, Mud Bomb L19→L17, Amnesia L23→L19, Yawn L29→L28, Rain Dance L37→L33, Mist L43→L40, Haze L43→L40, Muddy Water L47→L45 |
| Quagsire | Recover L1, Mud-Slap L5, Headbutt L10, Bubble Beam L14, Magnitude L20 | Mud Shot L9→L1, Mud Bomb L19→L17, Amnesia L22→L19, Body Slam L27→L25, Yawn L31→L28, Aqua Tail L39→L31, Earthquake L35→L33, Rain Dance L41→L33, Mist L48→L40, Haze L48→L40, Muddy Water L53→L45 |
| Espeon | Growl L1, Ally Switch L1, Jump Kick L1, Telekinesis L12, Double Kick L14, Bite L17, Miracle Eye L25, Stored Power L45, Calm Mind L48, Reflect L52, Tri Attack L52 | Sand Attack L5→L4, Quick Attack L13→L6, Power Swap L45→L22, Psychic L37→L36 |
| Umbreon | Growl L1, Curse L1, Sucker Punch L1, Jump Kick L1, Torment L12, Double Kick L14, Bite L17, Snarl L20, Dark Pulse L37, Foul Play L52 | Sand Attack L5→L4, Quick Attack L13→L6, Guard Swap L45→L22 |
| Murkrow | Beat Up L1, Drill Peck L33, Sky Attack L53 | Quash L65→L1, Haze L11→L9, Wing Attack L15→L13, Night Shade L21→L17, Assurance L25→L21, Taunt L31→L25, Feint Attack L35→L29, Mean Look L41→L37, Foul Play L44→L41, Tailwind L50→L45, Sucker Punch L55→L49, Torment L61→L57 |
| Slowking | Heal Block L1, Psybeam L25, Brine L35, Amnesia L40, Future Sight L50 | Growl L5→L1, Water Gun L9→L1, Confusion L14→L11, Disable L19→L15, Headbutt L23→L18, Water Pulse L28→L22, Zen Headbutt L32→L31, Swagger L41→L36, Trump Card L49→L48, Psych Up L54→L53 |
| Misdreavus | Night Shade L4, Ominous Wind L17, Trick L19, Icy Wind L22, Screech L24, Sing L24, Extrasensory L32, Wonder Room L40 | Spite L5→L1, Astonish L10→L4, Confuse Ray L14→L8, Mean Look L19→L10, Psybeam L27→L14, Shadow Ball L35→L27, Pain Split L32→L29, Grudge L50→L35, Perish Song L46→L43 |
| Unown | Ancientpower L1 |  |
| Girafarig | Odor Sleuth L4, Bite L8, Zen Headbutt L27, Work Up L29, Tri Attack L40, Body Slam L42, Skill Swap L48 | Psybeam L19→L15, Double Hit L28→L24, Crunch L37→L32, Baton Pass L41→L33, Psychic L50→L38, Nasty Plot L46→L44 |
| Pineco | Harden L1, Pin Missile L7, Mega Drain L15, Steamroller L32 | Rapid Spin L17→L4, Bug Bite L9→L7, Bide L20→L14, Spikes L28→L27, Payback L31→L30 |
| Forretress | Harden L1 | Rapid Spin L17→L1, Bide L20→L14, Spikes L28→L27, Payback L32→L30, Iron Defense L42→L39, Gyro Ball L46→L42, Double-Edge L50→L46 |
| Dunsparce | Tackle L1, Headbutt L10, Flail L39, Dragon Rush L50 | Rollout L3→L1, Spite L6→L4, Pursuit L8→L6, Yawn L16→L14, Dig L33→L15, Take Down L28→L20, Roost L26→L22, Glare L36→L25, Endure L48→L37 |
| Gligar | Mud-Slap L16, Wing Attack L18, Air Cutter L24, Earthquake L36, Sky Uppercut L38 | Sand Attack L4→L1, Harden L7→L3, Quick Attack L13→L6, Sand Tomb L25→L10, Fury Cutter L16→L14, Screech L35→L24 |
| Steelix | Bulldoze L18, Earthquake L45 | Rock Slide L34→L1, Rock Throw L7→L4, Rage L13→L6, Slam L28→L13, Stealth Rock L16→L15, Dig L43→L18, Screech L31→L30, Stone Edge L46→L43, Double-Edge L49→L46 |
| Snubbull | Double Slap L14, Covet L24, Heal Bell L31, Take Down L32, Super Fang L34, Thrash L44, Double-Edge L47 | Lick L13→L10, Roar L25→L16, Rage L31→L21, Crunch L49→L39 |
| Granbull | Double Slap L14, Rage L21, Covet L24 | Lick L13→L10, Roar L27→L16, Play Rough L51→L38 |
| Qwilfish | Poison Tail L16, Sludge L20, Bubblebeam L30, Protect L32, Toxic L36 | Bubble L13→L1, Harden L9→L5, Minimize L9→L5, Revenge L29→L21, Pin Missile L41→L26, Brine L33→L28, Poison Jab L37→L31, Aqua Tail L45→L36 |
| Scizor | Razor Wind L1, Cut L15, Double Team L24, Steel Wing L35, Twineedle L42 | Fury Cutter L25→L1, Pursuit L9→L8, False Swipe L13→L11, Slash L29→L28, Iron Defense L37→L31, X-Scissor L41→L40, Night Slash L45→L44, Double Hit L49→L48 |
| Shuckle | Acid L1, Knock Off L1, Stealth Rock L1, Infestation L12, Defense Curl L18, Sandstorm L24, Acid Armor L31, Protect L35 | Shell Smash L34→L1, Rock Throw L23→L3, Gastro Acid L27→L6, Wrap L9→L7, Safeguard L16→L15, Rock Slide L38→L30, Bug Bite L42→L39, Stone Edge L49→L45 |
| Heracross | Spike Cannon L1, Struggle Bug L1, Pin Missile L5, Work Up L6, Twineedle L34, Cross Chop L38 | Fury Attack L23→L15, Reversal L46→L41 |
| Sneasel | Pursuit L4, Assurance L15, Ice Punch L33, Night Slash L39, Beat Up L47, Blizzard L50 | Quick Attack L8→L6, Icy Wind L14→L9, Knock Off L28→L12, Fury Swipes L16→L13, Agility L20→L18, Metal Claw L22→L20, Slash L34→L22, Screech L32→L30 |
| Teddiursa | Metal Claw L15, Captivate L28, Submission L44, Play Rough L50, Yawn L53 | Fury Swipes L8→L6, Sweet Scent L22→L11, Rest L43→L29, Snore L43→L34, Charm L36→L35, Thrash L50→L42 |
| Ursaring | Submission L1, Metal Claw L15, Circle Throw L24, Focus Energy L28, Play Rough L50, Giga Impact L57 | Fury Swipes L8→L6, Sweet Scent L22→L11, Rest L47→L29, Snore L49→L34, Scary Face L42→L35, Thrash L52→L42 |
| Slugma | Flame Wheel L21, Rock Blast L27, Power Gem L39, Fire Blast L48 | Harden L13→L1, Rock Throw L8→L7, Incinerate L15→L14, Clear Smog L20→L17, Ancient Power L22→L20, Amnesia L36→L22, Body Slam L41→L28, Flamethrower L48→L34, Earth Power L50→L45 |
| Magcargo | Inferno L1, Flame Wheel L21, Rock Blast L27, Body Slam L28, Power Gem L39, Fire Blast L48 | Harden L13→L1, Incinerate L15→L14, Clear Smog L20→L17, Ancient Power L22→L20, Amnesia L36→L22, Flamethrower L40→L34 |
| Swinub | Take Down L26, Ice Fang L30, Dig L35, Icicle Crash L44 | Mud Sport L5→L3, Powder Snow L8→L6, Mud-Slap L11→L8, Endure L14→L12, Icy Wind L21→L16, Ice Shard L24→L19, Mist L35→L34, Amnesia L48→L45 |
| Piloswine | Ice Shard L19, Mud Shot L22, Take Down L26, Dig L35, Blizzard L50 | Mud-Slap L11→L1, Endure L14→L12, Icy Wind L21→L16, Mist L35→L34, Earthquake L43→L39, Amnesia L58→L45 |
| Corsola | Growth L1, Rock Throw L9, Water Gun L13, Spikes L22, Hydro Pump L43 | Bubble L4→L1, Refresh L13→L7, Lucky Chant L23→L12, Brine L27→L26, Power Gem L41→L31, Aqua Ring L38→L35 |
| Remoraid | Swift L5, Simple Beam L28, Seed Bomb L30, Scald L36, Sludge Bomb L41 | Lock-On L6→L1, Psybeam L10→L8, Bubble Beam L18→L11, Bullet Seed L38→L14, Focus Energy L22→L20, Water Pulse L26→L22, Ice Beam L34→L33 |
| Octillery | Zap Cannon L1, Lock-On L1, Water Pulse L22, Seed Bomb L30, Scald L36, Sludge Bomb L41, Egg Bomb L53 | Bubble Beam L18→L11, Bullet Seed L46→L14, Focus Energy L22→L20, Ice Beam L40→L33, Signal Beam L34→L33, Hydro Pump L55→L44, Hyper Beam L58→L48, Soak L64→L50 |
| Mantine | Gust L1, Scald L33, Bounce L41, Mirror Coat L45 | Headbutt L16→L7, Water Pulse L19→L18, Wide Guard L23→L21, Take Down L27→L24, Air Slash L34→L28, Hydro Pump L49→L45 |
| Skarmory | Whirlwind L1, Swift L12, Air Cutter L14, Feint L17, Slash L35, Night Slash L43, Iron Defense L52, Defog L55, Brave Bird L59 | Fury Attack L15→L12, Spikes L28→L17, Metal Sound L42→L19, Steel Wing L34→L26, Drill Peck L45→L38 |
| Houndour | Torment L20, Flame Wheel L22, Snarl L23, Flame Burst L26, Feint Attack L29, Destiny Bond L56 | Roar L13→L7, Smog L8→L7, Bite L16→L12, Odor Sleuth L20→L15, Fire Fang L24→L18, Embargo L36→L31, Flamethrower L39→L38, Dark Pulse L45→L41, Nasty Plot L46→L45, Inferno L56→L52 |
| Houndoom | Torment L20, Flame Wheel L22, Snarl L23, Flame Burst L26, Feint Attack L29, Destiny Bond L56 | Roar L13→L1, Bite L16→L1, Beat Up L28→L1, Odor Sleuth L20→L15, Fire Fang L24→L18, Embargo L36→L31, Flamethrower L39→L38, Dark Pulse L45→L41 |
| Kingdra | Bubblebeam L22, Aurora Beam L24, Dragon Breath L28, Flail L38, Body Slam L47, Outrage L56 | Twister L17→L14, Agility L36→L26, Dragon Dance L52→L50 |
| Phanpy | Mud-Slap L5, Mud Sport L7, Bulldoze L27, Earthquake L40, Curse L52 | Natural Gift L13→L12, Magnitude L16→L14 |
| Donphan | Mud-Slap L1, Odor Sleuth L1, Endure L19, Flail L23, Take Down L25, Scary Face L33, Superpower L44, Double-Edge L48 | Assurance L15→L12, Magnitude L16→L14, Body Slam L33→L30, Earthquake L43→L40 |
| Porygon2 | Sharpen L1, Curse L1, Imprison L1, Swift L10, Electroweb L18, Psyshock L44 | Psybeam L7→L4, Agility L12→L7, Recover L18→L14, Magnet Rise L23→L21, Signal Beam L29→L24, Recycle L34→L28, Discharge L40→L31, Lock-On L45→L41, Hyper Beam L67→L50 |
| Stantler | Pursuit L17, Reflect L33, Light Screen L33, Rock Climb L35, Double-Edge L40, Dream Eater L45 | Role Play L33→L1, Astonish L7→L6, Hypnosis L10→L9, Stomp L13→L12, Sand Attack L16→L14, Confuse Ray L23→L18, Captivate L50→L20, Zen Headbutt L38→L31, Jump Kick L43→L41, Imprison L49→L46 |
| Hitmontop | Fake Out L1, Helping Hand L1, Foresight L1, Low Kick L9 | Rapid Spin L19→L18, Agility L37→L30, Gyro Ball L42→L33, Wide Guard L46→L39, Quick Guard L46→L39 |
| Smoochum | Double Slap L13, Icy Wind L16, Psybeam L22, Frost Breath L28, Ice Punch L30, Ice Beam L41, Nasty Plot L46 | Powder Snow L11→L1, Lick L5→L1, Sweet Kiss L8→L7, Heart Stamp L21→L10 |
| Elekid | Spark L17, Work Up L21, Mega Punch L32, Electric Terrain L44, Cross Chop L48 | Thundershock L5→L1, Low Kick L8→L6, Shock Wave L15→L9, Thunder Wave L19→L16, Electro Ball L22→L19, Thunder Punch L29→L25 |
| Magby | Flame Wheel L17, Work Up L21, Poison Gas L25, Will-O-Wisp L28, Mega Punch L32, Dark Pulse L48 | Ember L5→L1, Smokescreen L8→L6, Fire Spin L15→L9, Clear Smog L19→L16, Flame Burst L22→L19, Fire Punch L29→L25 |
| Miltank | Block L1, Iron Head L1, Helping Hand L1, Work Up L1, Refresh L1, Mega Punch L22, Flail L45, Play Rough L50, Double-Edge L55, Last Resort L60 | Growl L3→L1, Defense Curl L5→L4, Stomp L8→L7, Rollout L19→L15, Captivate L33→L25, Wake-Up Slap L50→L29, Heal Bell L48→L40 |
| Raikou | Aura Sphere L1, Charge L12, Extreme Speed L30, Thunderbolt L31, Mind Reader L74, Zap Cannon L80 | Roar L15→L1, Thunder Shock L8→L1, Quick Attack L22→L6, Spark L29→L11, Thunder Fang L50→L18, Reflect L36→L24, Crunch L43→L41, Rain Dance L71→L54, Thunder L85→L60, Calm Mind L78→L68 |
| Entei | Flame Wheel L11, Curse L11, Light Screen L24, Extreme Speed L30, Crunch L41, Sunny Day L54, Flare Blitz L60 | Roar L15→L1, Ember L8→L1, Stomp L29→L6, Fire Fang L50→L18, Flamethrower L36→L31, Fire Blast L71→L61, Calm Mind L78→L68 |
| Suicune | Air Slash L1, Whirlpool L1, Aqua Ring L1, Extreme Speed L30, Ice Beam L31, Surf L36, Reflect L41, Light Screen L51 | Mist L36→L1, Gust L22→L6, Extrasensory L64→L51, Hydro Pump L71→L61, Calm Mind L78→L68 |
| Larvitar | Rock Throw L8, Smack Down L13, Bulldoze L25, Dragon Claw L56 | Screech L10→L9, Payback L37→L21, Thrash L28→L26, Stone Edge L50→L43 |
| Pupitar | Rock Throw L1, Smack Down L13, Bulldoze L25, Dragon Claw L56 | Payback L41→L21, Thrash L28→L26, Stone Edge L60→L43, Earthquake L54→L47, Hyper Beam L67→L61 |
| Tyranitar | Rock Throw L1, Smack Down L13, Bulldoze L25, Dragon Claw L56 | Payback L41→L21, Thrash L28→L26, Stone Edge L63→L43, Earthquake L54→L47, Hyper Beam L73→L61, Giga Impact L82→L67 |
| Lugia | Feather Dance L1, Aqua Tail L1, Defog L1, Whirlpool L10, Psycho Boost L66, Tailwind L75 | Gust L9→L1, Safeguard L65→L5, Natural Gift L85→L15, Extrasensory L23→L20, Recover L71→L22, Hydro Pump L37→L35, Aeroblast L43→L40, Ancientpower L57→L44, Future Sight L79→L60, Calm Mind L93→L65, Sky Attack L99→L70 |
| Ho-Oh | Heat Wave L1, Defog L1, Feather Dance L1, Fire Spin L10, Tailwind L75 | Gust L9→L1, Safeguard L65→L5, Natural Gift L85→L15, Extrasensory L23→L20, Recover L71→L22, Fire Blast L37→L25, Sacred Fire L43→L40, Ancientpower L57→L44, Sky Attack L99→L60, Calm Mind L93→L65, Future Sight L79→L70 |
| Celebi | Helping Hand L1, Mega Drain L20, Zen Headbutt L25, Psybeam L30, Nasty Plot L60, Earth Power L65 | Heal Block L55→L1, Natural Gift L44→L1, Safeguard L10→L5, Magical Leaf L19→L10, Ancient Power L28→L15, Healing Wish L73→L30, Future Sight L64→L45, Perish Song L91→L50, Leaf Storm L82→L55 |
| Igglybuff | Fairy Wind L7, Double Slap L14, Round L14, Perish Song L25 | Pound L5→L1 |
| Treecko | Absorb L5, False Swipe L13, Astonish L16, Growth L18, Chip Away L29, Fling L41, Solar Beam L46 | Quick Attack L9→L7, Pursuit L17→L10, Dragon Breath L24→L21, Energy Ball L37→L33, Endeavor L45→L36 |
| Grovyle | Razor Leaf L15, Growth L18, Leaf Tornado L24, Focus Energy L26 | Pursuit L18→L10, False Swipe L48→L13, Dragon Breath L24→L21, Slash L33→L29, X-Scissor L43→L41, Leaf Storm L58→L46, Quick Guard L53→L48 |
| Torchic | Flame Charge L18, Feather Dance L34, Bounce L44, Overheat L48 | Ember L6→L5, Peck L14→L6, Quick Attack L23→L21, Mirror Move L41→L28, Flamethrower L46→L38 |
| Combusken | Fire Punch L23, Rolling Kick L25, Mach Punch L32, Bounce L44, Overheat L48, High Jump Kick L51, Brave Bird L55 | Peck L14→L7, Flame Charge L19→L18, Quick Attack L23→L21, Mirror Move L47→L28, Sky Uppercut L53→L38 |
| Blaziken | Mach Punch L1, Thunder Punch L1, Rolling Kick L25, Mirror Move L28, Bounce L44, Overheat L48 | Peck L14→L1, Flame Charge L19→L18, Quick Attack L23→L21, Sky Uppercut L57→L38, Slash L44→L41 |
| Mudkip | Mud Shot L13, Bubble Beam L16, Mud Bomb L23, Rock Slide L32, Aqua Tail L38, Double-Edge L43 | Water Gun L6→L5, Foresight L12→L10, Mud Sport L20→L18, Take Down L36→L26, Whirlpool L33→L28 |
| Marshtomp | Bubble Beam L16, Mud Sport L18, Dive L28, Hydro Pump L50 | Foresight L12→L10, Take Down L42→L26, Earthquake L48→L43, Endeavor L52→L46 |
| Swampert | Earth Power L1, Bubble Beam L16, Mud Sport L18, Take Down L26, Hydro Pump L50 | Foresight L12→L10, Dive L39→L28, Earthquake L48→L43, Endeavor L56→L46 |
| Poochyena | Pursuit L8, Thief L15, Super Fang L39, Double-Edge L43, Torment L46 | Odor Sleuth L13→L1, Roar L16→L12, Embargo L28→L22, Take Down L40→L27 |
| Mightyena | Pursuit L18 | Odor Sleuth L13→L1, Roar L16→L12, Swagger L20→L19, Embargo L32→L22, Sucker Punch L52→L46 |
| Zigzagoon | Fury Swipes L18, Slash L31, Double-Edge L38, Play Rough L42 | Tail Whip L5→L4, Mud Sport L17→L16, Covet L23→L22, Fling L41→L24, Flail L29→L26, Rest L35→L32, Belly Drum L37→L35 |
| Linoone | Pursuit L20, Pin Missile L29, Night Slash L46 | Mud Sport L17→L16, Fury Swipes L19→L18, Covet L24→L22, Fling L48→L24, Slash L32→L26, Rest L40→L32, Belly Drum L43→L35 |
| Silcoon | Tackle L1, String Shot L1, Poison Sting L5 |  |
| Beautifly | String Shot L1, Harden L1, Leech Life L10, Sleep Powder L12, Air Slash L30, Signal Beam L43, Hurricane L43, Beat Up L45, Defog L47 | Rage L37→L1, Stun Spore L15→L12, Morning Sun L17→L16, Air Cutter L20→L18, Whirlwind L30→L26 |
| Cascoon | Tackle L1, Poison Sting L1, String Shot L1 |  |
| Dustox | Poison Sting L1, String Shot L1, Harden L1, Leech Life L10, Silver Wind L17, Hypnosis L20, Reflect L27, Sludge Bomb L30, Signal Beam L43, Synchronoise L43, Imprison L45, Sticky Web L47, Psychic L48 | Poison Powder L15→L12, Moonlight L17→L16, Venoshock L20→L18 |
| Lotad | Seed Bomb L30, Worry Seed L32, Tickle L42, Hydro Pump L49 | Bubble L9→L1, Natural Gift L12→L11, Nature Power L24→L12, Bubble Beam L21→L17 |
| Lombre | Soak L32, Tickle L42 | Bubble L9→L1, Growl L3→L1, Fury Swipes L12→L11, Bubble Beam L24→L17, Rain Dance L38→L27, Uproar L32→L30 |
| Ludicolo | Water Gun L1, Natural Gift L11, Petal Dance L26, Soak L32, Teeter Dance L38 | Bubble L9→L1, Absorb L6→L1, Fake Out L16→L14, Bubble Beam L24→L17, Water Pulse L30→L18, Rain Dance L38→L27, Zen Headbutt L40→L39 |
| Seedot | Tackle L1, Absorb L7, Bullet Seed L8, Leech Seed L14, Headbutt L17, Seed Bomb L30, Self-Destruct L36, Worry Seed L39, Torment L42, Solar Beam L44 | Nature Power L15→L11, Synthesis L21→L19 |
| Nuzleaf | Absorb L7, Knock Off L18, Leaf Tornado L23, Synthesis L26, Sunny Day L27, Leaf Storm L44 | Razor Wind L20→L1, Harden L3→L1, Feint Attack L24→L20 |
| Shiftry | Assurance L1, Absorb L1, Defog L11, Knock Off L18, Synthesis L26, Sunny Day L27, Tailwind L32, Leaf Storm L44, Hurricane L49 | Razor Wind L20→L1 |
| Taillow | Chip Away L22, Whirlwind L23, Tailwind L28, Hyper Voice L39 | Wing Attack L13→L12, Double Team L17→L15, Aerial Ace L21→L18, Air Slash L33→L32 |
| Swellow | Sky Attack L1, Chip Away L22, Whirlwind L23, Tailwind L28, Hyper Voice L39 | Wing Attack L13→L12, Double Team L17→L15, Aerial Ace L21→L18, Quick Guard L27→L25 |
| Wingull | Hydro Pump L42, Tailwind L44, Defog L47 | Mist L12→L11, Quick Attack L19→L18, Air Slash L40→L36 |
| Pelipper | Air Cutter L22, Feather Dance L25, Rain Dance L32 | Supersonic L5→L1, Mist L12→L11, Payback L19→L18, Stockpile L33→L25, Swallow L33→L25, Spit Up L33→L25 |
| Kirlia | Fairy Wind L1, Psybeam L18, Wish L42, Moonblast L58 | Magical Leaf L17→L1, Charm L40→L16, Imprison L33→L32 |
| Gardevoir | Fairy Wind L1, Lucky Chant L15, Charm L16, Psybeam L18 | Magical Leaf L17→L1, Captivate L44→L23, Imprison L35→L32, Hypnosis L49→L47, Dream Eater L53→L49 |
| Surskit | Leech Life L5, Infestation L14, Hydro Pump L37 | Bubble Beam L17→L16, Aqua Jet L30→L26, Baton Pass L35→L33 |
| Masquerain | Leech Life L1, Icy Wind L32, Hydro Pump L42 | Gust L17→L14, Bubble Beam L24→L17, Air Slash L38→L36 |
| Shroomish | Synthesis L31 | Mega Drain L12→L11, Poison Powder L19→L18, Growth L29→L21, Toxic L33→L29, Seed Bomb L36→L34 |
| Breloom | Drain Punch L1, Brick Break L29, Worry Seed L42 | Bullet Seed L33→L11, Feint L19→L18, Counter L22→L21, Force Palm L28→L26, Mind Reader L37→L33, Seed Bomb L44→L37, Dynamic Punch L50→L49 |
| Slakoth | Fury Swipes L12, Mega Punch L31, Block L34, Knock Off L38 | Encore L6→L5, Slack Off L9→L8, Covet L22→L21, Chip Away L25→L24, Counter L30→L27 |
| Vigoroth | Yawn L1, Vital Throw L15, Faint Attack L22, Mega Punch L31, Retaliate L38 | Fury Swipes L14→L12, Slash L23→L21, Chip Away L27→L24, Counter L33→L27 |
| Nincada | Silver Wind L28, X-Scissor L30 | Sand Attack L9→L1, Mud-Slap L17→L8, Fury Swipes L13→L11, Mind Reader L25→L15, Metal Claw L21→L18, Dig L37→L22, Bide L29→L27 |
| Ninjask | Gust L8, Aerial Ace L22, Silver Wind L28, U-turn L28 | Fury Swipes L13→L9, Mind Reader L29→L15 |
| Shedinja | Leech Life L1, Astonish L8, Gust L12, Silver Wind L23, Shadow Ball L29, X-Scissor L35, Faint Attack L38, Bug Buzz L44 | Fury Swipes L13→L9, Mind Reader L25→L15, Confuse Ray L29→L26, Heal Block L41→L32 |
| Whismur | Disarming Voice L9, Work Up L22, Flail L29, Boomburst L44, Endeavor L49 | Astonish L8→L1, Howl L11→L6, Supersonic L18→L11, Stomp L22→L18, Roar L29→L26, Hyper Voice L39→L29, Synchronoise L43→L39 |
| Loudred | Disarming Voice L9, Work Up L22, Boomburst L44, Outrage L49, Hyper Beam L50 | Supersonic L18→L11, Stomp L23→L18, Roar L32→L26, Hyper Voice L45→L29, Synchronoise L50→L39 |
| Exploud | Disarming Voice L9 | Supersonic L18→L11, Stomp L23→L18, Roar L32→L26, Synchronoise L53→L39, Hyper Beam L64→L55 |
| Makuhita | Brick Break L30, Body Slam L32, Fling L35, Superpower L38 | Seismic Toss L31→L1, Sand Attack L4→L3, Arm Thrust L7→L5, Fake Out L10→L8, Force Palm L13→L12, Whirlwind L16→L14, Smelling Salts L28→L20, Wake-Up Slap L34→L24, Heavy Slam L46→L41 |
| Hariyama | Bulk Up L1, Brick Break L30, Body Slam L32, Fling L35, Superpower L38, Focus Punch L51 | Seismic Toss L34→L1, Close Combat L46→L1, Fake Out L10→L8, Force Palm L13→L12, Whirlwind L16→L14, Smelling Salts L30→L20, Wake-Up Slap L39→L24, Heavy Slam L54→L41, Reversal L50→L43 |
| Nosepass | Headbutt L11, Shock Wave L17, Ancient Power L20, Smelling Salts L26, Iron Defense L34, Tri Attack L39, Thunderbolt L40, Sleep Talk L45 | Harden L4→L1, Block L7→L5, Rock Throw L10→L9, Sandstorm L34→L33 |
| Skitty | Fury Swipes L9, Take Down L23, Faint Attack L26, Play Rough L30, Encore L32, Hyper Voice L34, Moonblast L42 | Attract L10→L3, Copycat L19→L6, Double Slap L16→L11, Covet L34→L11, Assist L31→L16, Wake-Up Slap L29→L20, Charm L25→L23 |
| Delcatty | Helping Hand L1, Follow Me L1, Fury Swipes L9, Take Down L19, Faint Attack L26 | Copycat L19→L6, Covet L34→L11, Assist L31→L16, Wake-Up Slap L29→L20, Charm L25→L23 |
| Sableye | Taunt L9, Bite L12, Shadow Punch L24, Crunch L27, Pain Split L31, Parting Shot L41, Sucker Punch L45 | Foresight L4→L1, Punishment L24→L1, Quash L44→L1, Astonish L9→L3, Fury Swipes L11→L5, Shadow Sneak L16→L14, Fake Out L21→L17, Knock Off L26→L21, Shadow Claw L29→L24, Confuse Ray L32→L26, Shadow Ball L39→L36 |
| Mawile | Sweet Scent L1, Double Slap L12, Meteor Mash L45, Metal Burst L47, Swords Dance L53 | Swallow L41→L1, Spit Up L41→L1, Fake Tears L5→L3, Bite L9→L6, Iron Defense L33→L27 |
| Aron | Rock Throw L9, Rock Blast L23, Submission L42, Earthquake L51, Head Smash L56 | Iron Defense L37→L15, Roar L19→L16, Take Down L28→L21, Metal Sound L31→L25 |
| Lairon | Rock Throw L9, Rock Blast L23, Metal Sound L25, Double-Edge L41, Submission L42 | Iron Defense L39→L15, Roar L19→L16, Take Down L28→L21, Autotomize L47→L44, Heavy Slam L51→L47 |
| Aggron | Submission L1, Rock Throw L9, Rock Blast L23, Metal Sound L25, Double-Edge L41 | Iron Defense L39→L15, Roar L19→L16, Take Down L28→L21, Heavy Slam L51→L47 |
| Meditite | Karate Chop L13, Jump Kick L22, Rolling Kick L23, Extrasensory L29, Drain Punch L32, Zen Headbutt L44 | Detect L9→L1, Endure L12→L10, Force Palm L17→L12, Psych Up L31→L20, Reversal L42→L38 |
| Medicham | Karate Chop L14 | Endure L12→L10, Force Palm L17→L12, Psych Up L31→L20, Reversal L42→L38 |
| Electrike | Thunder Shock L7, Shock Wave L17, Electric Terrain L29, Snarl L32, Thunderbolt L36, Crunch L40, Rain Dance L46 | Roar L34→L1, Bite L24→L20, Charge L44→L31 |
| Manectric | Thunder Shock L1, Shock Wave L17, Snarl L32, Thunderbolt L36, Crunch L40, Wild Charge L43, Rain Dance L46 | Flamethrower L45→L1, Roar L36→L1, Bite L24→L20, Charge L48→L31, Thunder L54→L50 |
| Plusle | Thunder Shock L1, Magnetic Flux L1, Quick Guard L1, Fake Tears L21, Thunderbolt L28 | Swift L16→L14, Discharge L31→L26, Agility L37→L33 |
| Minun | Thunder Shock L1, Wide Guard L1, Shock Wave L10, Follow Me L16, Charm L25 | Charge L28→L1, Swift L16→L14, Discharge L31→L26, Agility L37→L33 |
| Volbeat | Captivate L1, Leech Life L10, Silver Wind L23, Baton Pass L29, U-turn L35, Bug Buzz L40, Light Screen L41, Moonblast L45 | Struggle Bug L15→L12, Tail Glow L22→L19, Signal Beam L26→L24, Protect L29→L26, Helping Hand L36→L32, Zen Headbutt L33→L32 |
| Illumise | Leech Life L10, Follow Me L16, Silver Wind L23, Signal Beam L24, U-turn L35, Reflect L41 | Flatter L29→L1, Charm L9→L6, Struggle Bug L15→L12, Wish L22→L19, Helping Hand L36→L32, Extrasensory L47→L32 |
| Roselia | Venoshock L25, Sludge L27, Solar Beam L50 | Sweet Scent L31→L1, Aromatherapy L43→L22, Ingrain L34→L33, Toxic L40→L37, Petal Dance L50→L40 |
| Gulpin | Body Slam L26, Recover L38 | Yawn L5→L4, Poison Gas L8→L6, Encore L20→L16, Gastro Acid L36→L18, Toxic L25→L24, Gunk Shot L49→L43 |
| Swalot | Recover L38 | Encore L20→L16, Gastro Acid L42→L18, Toxic L25→L24, Sludge Bomb L37→L34 |
| Carvanha | Water Pulse L18, Dive L28, Slash L30, Taunt L34, Skull Bash L42, Hydro Pump L46 | Rage L4→L1, Focus Energy L8→L7, Aqua Jet L11→L10, Assurance L15→L13, Poison Fang L32→L26 |
| Sharpedo | Water Pulse L18, Dive L28, Hydro Pump L46 | Aqua Jet L11→L10, Assurance L15→L13, Poison Fang L34→L26, Taunt L56→L34, Skull Bash L51→L41 |
| Wailmer | Tackle L1, Yawn L21, Body Slam L29, Heavy Slam L42, Curse L45, Wide Guard L51 | Growl L4→L3, Water Gun L7→L5, Rollout L10→L8, Whirlpool L13→L11, Astonish L16→L13, Mist L23→L16, Rest L29→L24, Water Spout L33→L32, Bounce L45→L35, Dive L41→L40 |
| Wailord | Double-Edge L1, Tackle L1, Noble Roar L1, Yawn L21, Body Slam L29, Heavy Slam L42, Curse L45, Wide Guard L51 | Whirlpool L13→L11, Astonish L16→L13, Mist L23→L16, Rest L29→L24, Water Spout L33→L32, Bounce L45→L35, Dive L41→L40, Hydro Pump L49→L48 |
| Numel | Mud-Slap L1, Flame Wheel L17, Take Down L20, Rock Slide L32, Eruption L45, Fissure L55 | Ember L5→L4, Focus Energy L8→L7, Flame Burst L15→L14, Amnesia L19→L17, Flamethrower L43→L36, Double-Edge L47→L46 |
| Camerupt | Mud-Slap L1, Heat Wave L1, Flame Wheel L17, Take Down L20, Flamethrower L36, Double-Edge L46 | Flame Burst L15→L14, Amnesia L19→L17, Earthquake L42→L40 |
| Torkoal | Clear Smog L14, Yawn L18, Sunny Day L24, Slack Off L33, Heat Crash L46, Overheat L50 | Withdraw L7→L1, Smokescreen L15→L1, Smog L4→L1, Rapid Spin L10→L1, Fire Spin L13→L6, Flame Wheel L18→L17, Body Slam L27→L25, Heat Wave L45→L30, Amnesia L40→L37 |
| Spoink | Tackle L1, Confusion L8, Extrasensory L21, Barrier L23, Sleep Talk L32, Yawn L42, Skill Swap L48 | Psywave L7→L5, Odor Sleuth L10→L7, Psych Up L15→L10, Psybeam L14→L13, Confuse Ray L18→L15, Magic Coat L21→L18, Payback L38→L26, Psyshock L35→L29, Psychic L40→L38, Bounce L50→L40 |
| Grumpig | Headbutt L1, Tackle L1, Slack Off L1, Confusion L8, Extrasensory L21, Barrier L23, Sleep Talk L32, Yawn L42, Skill Swap L48 | Snore L33→L1, Psych Up L15→L10, Confuse Ray L18→L15, Magic Coat L21→L18, Payback L38→L26, Psyshock L35→L29, Psychic L40→L36, Bounce L50→L40 |
| Spinda | Petal Dance L1, Role Play L1, Assist L1, Rapid Spin L1, Play Rough L33, Outrage L39, Dynamic Punch L45 | Superpower L45→L1, Copycat L5→L4, Psybeam L14→L13, Hypnosis L19→L16, Dizzy Punch L23→L20, Sucker Punch L28→L23, Teeter Dance L32→L25, Psych Up L41→L27, Thrash L55→L30, Flail L50→L36, Double-Edge L43→L42 |
| Trapinch | Hyper Fang L33, Earth Power L36, Magnitude L38, Block L39, Screech L43, Bug Bite L43, Hyper Beam L55 | Mud-Slap L5→L4, Sandstorm L36→L15 |
| Vibrava | Bite L1, Uproar L20, Crunch L25, Dig L27, Signal Beam L33, Earth Power L36, Hyper Beam L55 | Supersonic L19→L1, Sandstorm L36→L15, Dragon Dance L41→L39 |
| Flygon | Superpower L1, Bite L1, Crunch L25, Dig L27, Signal Beam L33, Earth Power L36 | Sandstorm L36→L1, Supersonic L19→L1, Dragon Tail L28→L20 |
| Cacnea | Pursuit L7, Seed Bomb L24, Dark Pulse L37 | Absorb L4→L1, Growth L7→L4, Sand Attack L13→L7, Needle Arm L16→L14, Ingrain L22→L21, Sucker Punch L34→L27, Spikes L30→L28, Cotton Spore L46→L39, Sandstorm L50→L47, Destiny Bond L54→L48 |
| Cacturne | Spike Cannon L1, Pursuit L7, Seed Bomb L24 | Sand Attack L13→L7, Needle Arm L16→L14, Ingrain L22→L21, Sucker Punch L34→L27, Spikes L30→L28, Cotton Spore L49→L39, Sandstorm L54→L45 |
| Swablu | Air Cutter L13, Take Down L19, Pluck L23, Feather Dance L28, Heal Bell L29, Sky Attack L45 | Astonish L3→L1, Sing L5→L3, Fury Attack L7→L5, Safeguard L9→L7, Disarming Voice L11→L9, Refresh L26→L11, Round L17→L16, Hyper Voice L37→L33 |
| Altaria | Dragon Rush L1, Air Cutter L13, Take Down L19 | Fury Attack L7→L5, Safeguard L9→L7, Disarming Voice L11→L9, Refresh L26→L11, Round L17→L16, Hyper Voice L37→L33, Perish Song L52→L46 |
| Zangoose | Metal Claw L24, Feint Attack L34, Double-Edge L40 | False Swipe L29→L1, Pursuit L12→L11, Swords Dance L47→L32 |
| Seviper | Poison Sting L1, Revenge L25, Super Fang L32, Gunk Shot L40, Iron Tail L43, Sucker Punch L48 | Lick L6→L3, Haze L34→L5, Poison Fang L21→L10, Screech L14→L12, Venom Drench L24→L15, Glare L19→L17, Coil L44→L23, Poison Jab L31→L30, Crunch L39→L37 |
| Lunatone | Icy Wind L12, Psybeam L19, Calm Mind L21, Ancient Power L28, Moonlight L34, Baton Pass L43, Ice Beam L46 | Psywave L13→L1, Heal Block L33→L30 |
| Solrock | Will-O-Wisp L9, Flame Charge L12, Rock Tomb L19, Curse L21, Psybeam L25, Ancient Power L29, Zen Headbutt L33, Morning Sun L34, Rock Blast L38, Baton Pass L43 | Psywave L13→L1, Heal Block L33→L30 |
| Barboach | Yawn L14, Zen Headbutt L29, Earth Power L36 | Mud Sport L6→L5, Water Sport L6→L5, Water Gun L9→L8, Mud Bomb L13→L12, Magnitude L20→L13, Muddy Water L35→L29 |
| Whiscash | Yawn L14, Sleep Talk L26, Earth Power L36 | Mud Bomb L13→L12, Magnitude L20→L13, Muddy Water L39→L29, Future Sight L45→L39, Fissure L52→L50 |
| Corphish | Assurance L15, Aqua Jet L20, Metal Claw L24 | Leer L10→L9, Bubble Beam L14→L12, Taunt L34→L31 |
| Crawdaunt | Assurance L15, Aqua Jet L20, Metal Claw L24 | Bubble Beam L14→L12, Taunt L36→L31, Crabhammer L48→L36, Crunch L43→L39 |
| Baltoy | Smokescreen L3, Stealth Rock L8, Mud Shot L19, Psychic L36, Zen Headbutt L41, Earthquake L42, Hyper Beam L48 | Heal Block L10→L1, Mud-Slap L7→L5, Psybeam L16→L11, Self-Destruct L28→L17, Extrasensory L31→L27, Sandstorm L46→L30, Earth Power L40→L33, Imprison L52→L46 |
| Claydol | Gravity L1, Smokescreen L3, Stealth Rock L8 | Heal Block L10→L1, Mud-Slap L7→L5, Psybeam L16→L11, Self-Destruct L28→L17, Extrasensory L31→L27, Sandstorm L46→L30, Earth Power L40→L33, Imprison L52→L46 |
| Lileep | Rock Throw L7, Mega Drain L12, Rock Blast L33, Stealth Rock L38, Recover L44 | Acid L5→L4, Brine L21→L20, Gastro Acid L31→L22, Stockpile L46→L30, Swallow L46→L30, Spit Up L46→L30, Wring Out L52→L50 |
| Cradily | Rock Throw L1, Leech Seed L1, Mega Drain L12, Rock Blast L33, Stealth Rock L38, Recover L44 | Brine L21→L20, Gastro Acid L31→L22 |
| Anorith | Rock Throw L15, Brine L20, Hone Claws L25, Twineedle L36, Stone Edge L45, Swords Dance L50 | Mud Sport L4→L1, Water Gun L15→L6, Smack Down L13→L8, Metal Claw L17→L14, Ancient Power L21→L17, Bug Bite L25→L23, Crush Claw L37→L28, Rock Blast L53→L32 |
| Armaldo | Iron Tail L1, Rock Throw L15, Brine L20, Hone Claws L25, Twineedle L36, Aqua Tail L41, Stone Edge L45, Swords Dance L50 | Smack Down L13→L8, Metal Claw L17→L14, Ancient Power L21→L17, Bug Bite L25→L23, Rock Blast L53→L32 |
| Milotic | Sing L1, Whirlpool L10, Light Screen L40, Dragon Pulse L46, Mirror Coat L50 | Attract L34→L1, Safeguard L37→L5, Twister L14→L7, Recover L27→L25, Coil L42→L34 |
| Castform | Water Pulse L10, Flame Wheel L10, Aurora Beam L10, Incinerate L10, Icy Wind L10, Secret Power L15, Muddy Water L30, Heat Wave L30, Freeze-Dry L30, Tri Attack L35 | Water Gun L10→L1, Ember L10→L1, Powder Snow L10→L1, Headbutt L15→L5 |
| Kecleon | Fake Out L1, Conversion L1, Swift L20, Swagger L22 | Feint L10→L7, Psybeam L18→L16, Camouflage L30→L27, Substitute L42→L30, Shadow Claw L33→L32, Sucker Punch L46→L40 |
| Shuppet | Lick L1, Astonish L14, Revenge L25, Substitute L34 | Shadow Sneak L13→L12, Curse L26→L17, Snatch L42→L41, Grudge L46→L44, Phantom Force L54→L48 |
| Banette | Lick L1, Play Rough L1 | Shadow Sneak L13→L12, Snatch L42→L41, Grudge L46→L44 |
| Duskull | Hypnosis L31, Shadow Punch L32, Pain Split L37, Snatch L37, Sucker Punch L44, Phantom Force L53 | Disable L6→L4, Astonish L9→L6, Foresight L14→L8, Pursuit L22→L11, Shadow Sneak L17→L14, Will-O-Wisp L25→L18, Hex L38→L21, Payback L49→L26, Curse L33→L28, Mean Look L46→L34, Shadow Ball L41→L40, Future Sight L54→L48 |
| Dusclops | Hypnosis L31, Pain Split L37 | Astonish L9→L1, Foresight L14→L8, Pursuit L22→L11, Shadow Sneak L17→L14, Will-O-Wisp L25→L18, Hex L38→L21, Payback L49→L26, Curse L33→L28, Mean Look L46→L34, Shadow Ball L41→L40 |
| Tropius | Outrage L1, Air Cutter L18, Sunny Day L23, Defog L43 | Sweet Scent L6→L5, Stomp L10→L9, Whirlwind L21→L11, Magical Leaf L16→L14, Solar Beam L54→L38, Synthesis L48→L45, Dragon Pulse L51→L46 |
| Chimecho | Follow Me L1, Helping Hand L1, Ally Switch L3, Echoed Voice L6, Disarming Voice L13 | Psywave L16→L1, Recover L45→L1, Uproar L32→L10, Yawn L13→L11, Take Down L19→L16, Heal Bell L27→L22, Heal Pulse L47→L27, Safeguard L38→L32 |
| Absol | Air Cutter L26, Crunch L40, Air Slash L44 | Pursuit L10→L7, Psycho Cut L37→L35, Sucker Punch L45→L41 |
| Snorunt | Fake Tears L23, Icicle Spear L24, Ice Beam L37, Body Slam L40, Endeavor L43 | Ice Shard L10→L7, Hail L50→L13, Headbutt L28→L18, Ice Fang L23→L21, Frost Breath L37→L26, Crunch L41→L30 |
| Glalie | Ice Ball L1, Super Fang L1, Scary Face L23, Icicle Spear L24, Icicle Crash L37, Body Slam L40, Explosion L47, Wide Guard L49 | Hail L54→L15, Headbutt L28→L18, Ice Fang L23→L21, Frost Breath L37→L26, Crunch L41→L30, Blizzard L48→L43 |
| Spheal | Water Pulse L25, Frost Breath L29, Dive L33, Avalanche L40, Hydro Pump L47, Slack Off L53 | Rollout L5→L4, Ice Ball L13→L11, Brine L17→L15, Body Slam L26→L16, Aurora Beam L21→L18, Rest L31→L25, Snore L31→L25 |
| Sealeo | Water Pulse L25, Frost Breath L29, Dive L33, Avalanche L40, Hydro Pump L47, Slack Off L53 | Rollout L5→L4, Ice Ball L13→L11, Brine L17→L15, Body Slam L26→L16, Aurora Beam L21→L18, Rest L31→L25, Snore L31→L25, Blizzard L50→L43, Sheer Cold L52→L50 |
| Walrein | Icicle Spear L1, Super Fang L1, Water Pulse L25 | Rollout L5→L4, Ice Ball L13→L11, Brine L17→L15, Body Slam L26→L16, Aurora Beam L21→L18, Rest L31→L25, Snore L31→L25, Blizzard L50→L43, Sheer Cold L52→L50 |
| Huntail | Agility L1, Take Down L21, Double-Edge L43, Shell Smash L50 | Water Pulse L14→L9, Dive L26→L25, Coil L45→L30, Aqua Tail L39→L35, Hydro Pump L50→L47 |
| Gorebyss | Psybeam L27, Double-Edge L43, Shell Smash L50 | Agility L9→L1, Captivate L23→L5, Water Pulse L14→L9, Amnesia L16→L13, Dive L26→L25, Coil L45→L30, Dazzling Gleam L35→L32, Aqua Tail L39→L35, Hydro Pump L50→L47 |
| Relicanth | Water Pulse L18, Take Down L22, Sleep Talk L30, Rock Slide L37, Stealth Rock L46, Hydro Pump L51 | Rock Tomb L13→L10, Yawn L35→L13, Rest L42→L30, Double-Edge L50→L41 |
| Luvdisc | Rain Dance L23, Dive L31, Lovely Kiss L32 | Sweet Kiss L31→L1, Agility L7→L3, Heart Stamp L22→L21, Safeguard L49→L39, Aqua Ring L40→L39 |
| Bagon | Slam L13, Twister L15, Fire Fang L24, Thrash L47, Outrage L64 | Scary Face L39→L33, Zen Headbutt L34→L33 |
| Shelgon | Slam L13, Twister L15, Fire Fang L24, Thrash L47, Outrage L64 | Scary Face L42→L33, Zen Headbutt L35→L33 |
| Salamence | Slam L13, Twister L15, Thrash L47, Outrage L64 | Scary Face L42→L33, Zen Headbutt L35→L33, Double-Edge L63→L61 |
| Metang | Psybeam L30, Gravity L34, Flash Cannon L37, Hammer Arm L49 | Pursuit L23→L22, Scary Face L35→L25, Iron Defense L47→L39 |
| Metagross | Thunder Punch L1, Ice Punch L1, Stealth Rock L1, Refresh L11, Psybeam L30, Gravity L34, Flash Cannon L37 | Pursuit L23→L22, Scary Face L35→L25, Iron Defense L52→L39 |
| Regirock | Gravity L1, Stealth Rock L1, Rapid Spin L1, Thunder Punch L10, Rock Blast L35, Recover L65 | Iron Defense L37→L25, Ancient Power L31→L25 |
| Regice | Gravity L1, Spikes L1, Rapid Spin L1, Shock Wave L10, Water Pulse L15, Blizzard L45, Recover L65 | Amnesia L37→L25, Ancient Power L31→L25, Ice Beam L43→L35 |
| Registeel | Gravity L1, Autotomize L1, Seismic Toss L15, Meteor Mash L45, Heavy Slam L55, Recover L65 | Amnesia L37→L25, Iron Defense L37→L25, Ancient Power L31→L25, Flash Cannon L43→L35 |
| Kyogre | Avalanche L1, Icy Wind L10, Rest L25, Surf L40 | Calm Mind L50→L45, Double-Edge L80→L50, Water Spout L90→L65 |
| Groudon | Iron Tail L1, Fire Punch L10, Stealth Rock L30, Flamethrower L45 | Rest L30→L25, Bulk Up L50→L45, Solar Beam L60→L50, Fire Blast L75→L60, Eruption L90→L65 |
| Rayquaza | Earth Power L1, Sky Drop L10, Dragon Claw L20, Tailwind L30, Sky Attack L75 | Ancient Power L15→L1, Rest L35→L15, Extreme Speed L45→L40, Dragon Dance L60→L45, Fly L65→L60 |
| Deoxys | Fire Punch L1, Thunder Punch L1, Ice Punch L1, Ally Switch L1, Confusion L1, Drain Punch L30, Trick L65 | Night Shade L7→L5, Teleport L13→L10, Pursuit L25→L15, Snatch L37→L20, Zen Headbutt L49→L25, Cosmic Power L55→L35, Psycho Shift L43→L40, Hyper Beam L73→L50, Recover L61→L55, Psycho Boost L67→L60 |
| Kadabra | Psyshock L36, Power Split L44 | Telekinesis L33→L30, Role Play L41→L38 |
| Alakazam | Psyshock L36, Power Split L44 | Disable L18→L1, Telekinesis L33→L30, Calm Mind L41→L38 |
| Magikarp | Bounce L35 | Flail L30→L25 |
| Mewtwo | Metronome L1, Zen Headbutt L1, Drain Punch L1, Psybeam L7, Submission L31 | Swift L8→L1, Psych Up L22→L13, Miracle Eye L29→L19, Power Swap L43→L37, Guard Swap L43→L37, Recover L50→L49, Barrier L64→L55, Aura Sphere L70→L67, Amnesia L79→L73, Mist L86→L79, Psystrike L100→L85, Me First L93→L91 |
| Pichu | Spark L11, Bestow L18, Electro Ball L22 | Tail Whip L5→L4, Thunder Wave L18→L8 |
| Cleffa | Disarming Voice L10, Metronome L24 | Encore L4→L3, Sing L7→L6 |
| Wobbuffet | Tickle L1 |  |
| Delibird | Celebrate L1, Powder Snow L5, Charm L10, Pluck L15, Aurora Beam L25, Hail L30, Blizzard L45, Roost L50, Sky Attack L55 |  |
| Tyrogue | Rock Smash L10 |  |
| Blissey | Wish L1, Recycle L1, Echoed Voice L10, Helping Hand L14, Disarming Voice L24, Heal Bell L42, Hyper Voice L46 | Tail Whip L5→L1, Refresh L9→L6, Double Slap L12→L8, Bestow L20→L12, Take Down L27→L17, Sing L31→L22, Fling L34→L27, Egg Bomb L44→L30, Heal Pulse L39→L32, Light Screen L50→L37, Healing Wish L57→L49 |
| Ralts | Fairy Wind L1, Psybeam L18, Wish L42, Moonblast L58 | Charm L34→L23 |
| Slaking | Sucker Punch L1, Fury Swipes L12, Mega Punch L31, Block L34, Knock Off L38, Play Rough L45 | Covet L23→L21, Chip Away L27→L24, Counter L33→L27 |
| Azurill | Tackle L7, Double Slap L19 | Helping Hand L16→L13 |
| Feebas | Bounce L35 | Flail L30→L25 |
| Wynaut | Tickle L30 |  |
| Beldum | Iron Defense L25, Zen Headbutt L30, Iron Head L40 |  |
| Latias | Twister L8, Tailwind L45, Trick L55 | Zen Headbutt L41→L35, Psychic L51→L50 |
| Latios | Twister L8, Tailwind L45, Imprison L55 | Zen Headbutt L41→L35, Psychic L51→L50 |
| Jirachi | Ice Punch L1, Thunder Punch L1, Fire Punch L1, Mirror Shot L12, Skill Swap L16, Play Rough L24, Gravity L40, Meteor Mash L52 | Refresh L25→L1, Helping Hand L15→L1, Rest L5→L4, Swift L10→L8, Iron Head L40→L32, Healing Wish L50→L48, Cosmic Power L60→L56 |
| Budew | Venoshock L20 |  |
| Roserade | Venoshock L25, Grass Whistle L43 | Growth L4→L1, Aromatherapy L43→L22 |
| Ambipom | Fire Punch L1, Thunder Punch L1, Ice Punch L1, Pursuit L17, Low Kick L23, Dizzy Punch L28, Fling L35, Fake Out L38, Focus Punch L43 | Fury Swipes L18→L8, Tickle L16→L14, Swift L22→L20 |
| Mismagius | Ominous Wind L17, Trick L19, Icy Wind L22, Sing L24, Extrasensory L32, Wonder Room L40 | Mystical Fire L40→L1, Confuse Ray L14→L8, Mean Look L19→L10, Psybeam L27→L14, Pain Split L32→L29, Grudge L50→L35, Perish Song L46→L43 |
| Honchkrow | Brave Bird L1, Beat Up L1, Swagger L23, Drill Peck L33, Sky Attack L53, Dark Pulse L55 | Quash L65→L1, Night Shade L21→L17, Assurance L25→L21, Taunt L31→L25, Feint Attack L35→L29, Mean Look L41→L37, Foul Play L44→L41, Tailwind L50→L45, Torment L61→L57 |
| Chingling | Psyshock L19, Recover L24 | Growl L4→L1, Astonish L7→L3, Confusion L10→L5, Yawn L13→L8, Entrainment L19→L11, Uproar L32→L15 |
| Bonsly | Uproar L28, Curse L37, Stone Edge L43 | Rock Throw L12→L8, Feint Attack L19→L18, Rock Tomb L26→L20, Block L29→L23, Counter L36→L25, Sucker Punch L40→L34 |
| Mime Jr. | Psywave L15, Magical Leaf L21, Dazzling Gleam L39 | Role Play L43→L3, Meditate L8→L5, Double Slap L11→L10, Encore L18→L12, Light Screen L22→L18, Reflect L22→L18, Psybeam L25→L24, Substitute L29→L27, Recycle L32→L30, Trick L36→L32, Psychic L39→L36, Baton Pass L46→L43, Safeguard L50→L47 |
| Happiny | Covet L7, Natural Gift L14, Soft-Boiled L18, Uproar L23, Last Resort L28 | Copycat L5→L3, Refresh L9→L5, Sweet Kiss L12→L10 |
| Munchlax | Slack Off L62 | Screech L20→L17, Rollout L36→L25 |
| Mantyke | Gust L4, Scald L33, Bounce L41, Mirror Coat L48 | Supersonic L3→L1, Headbutt L16→L7, Water Pulse L19→L18, Wide Guard L23→L21, Take Down L27→L24, Air Slash L36→L28, Aqua Ring L39→L38, Hydro Pump L49→L45 |
| Weavile | Pursuit L1, Slash L33, Ice Punch L35, Beat Up L44 | Icy Wind L14→L9, Fury Swipes L16→L13, Nasty Plot L20→L18, Metal Claw L22→L20, Screech L32→L30 |
| Lickilicky | Belly Drum L1, Drain Punch L1, Pound L1, Curse L27 | Supersonic L5→L1, Defense Curl L9→L1, Wrap L17→L12, Stomp L21→L16, Disable L25→L18, Chip Away L37→L24, Refresh L45→L29, Me First L41→L40, Screech L49→L43, Gyro Ball L61→L56 |
| Rhyperior | Stealth Rock L1, Rock Slide L36, Double-Edge L56 | Smack Down L13→L1, Bulldoze L21→L16, Chip Away L25→L19, Take Down L37→L29 |
| Tangrowth | Energy Ball L43, Morning Sun L55 | Absorb L10→L1, Sleep Powder L4→L1, Poison Powder L14→L10, Bind L17→L13, Growth L20→L16, Mega Drain L23→L19, Knock Off L27→L22, Stun Spore L30→L25, Natural Gift L32→L28, Giga Drain L34→L31, Ancient Power L36→L34, Body Slam L39→L37, Tickle L44→L40 |
| Electivire | Ice Punch L1, Work Up L21, Mega Punch L32, Discharge L35, Cross Chop L48 | Shock Wave L15→L9, Thunder Wave L19→L16, Electro Ball L22→L19, Thunder Punch L29→L25, Screech L42→L38, Thunderbolt L49→L42, Thunder L55→L52, Giga Impact L62→L57 |
| Magmortar | Aura Sphere L1, Zap Cannon L1, Work Up L21, Will-O-Wisp L28, Mega Punch L32 | Fire Spin L15→L9, Clear Smog L19→L16, Flame Burst L22→L19, Fire Punch L29→L25, Lava Plume L36→L35, Flamethrower L46→L42, Fire Blast L55→L52, Hyper Beam L62→L57 |
| Togekiss | Return L10, Disarming Voice L20, Tailwind L22, Air Cutter L25 | Fairy Wind L14→L1, Encore L17→L15, Follow Me L21→L17, Ancient Power L29→L27, Safeguard L37→L32 |
| Yanmega | Defog L1, Leech Life L1, Feint L1, Twister L12, Wing Attack L15 | Sonic Boom L15→L10, U-turn L40→L35 |
| Leafeon | Worry Seed L1, Jump Kick L1, Growl L1, Grassy Terrain L12, Double Kick L14, Bite L17, Bullet Seed L29, X-Scissor L48, Solar Beam L52 | Sand Attack L5→L4, Quick Attack L13→L6, Magical Leaf L20→L9, Leaf Blade L45→L37 |
| Glaceon | Sheer Cold L1, Jump Kick L1, Growl L1, Powder Snow L9, Disable L12, Double Kick L14, Haze L22, Frost Breath L29, Yawn L35, Ice Beam L37, Freeze-Dry L48 | Sand Attack L5→L4, Quick Attack L13→L6 |
| Gliscor | Wing Attack L18, Sky Uppercut L38, Earthquake L44, Sky Attack L59 | Quick Attack L13→L1, Sand Tomb L25→L10, Fury Cutter L16→L14, Screech L35→L24 |
| Mamoswine | Icy Wind L16, Ice Shard L19, Take Down L26, Dig L35, Amnesia L51 | Mud-Slap L11→L8, Endure L14→L12 |
| Porygon-Z | Curse L1, Imprison L1, Swift L10, Electroweb L18, Gravity L21, Trick L34, Foul Play L44 | Psybeam L7→L4, Agility L12→L7, Recover L18→L14, Signal Beam L29→L24, Embargo L34→L28, Discharge L40→L31, Tri Attack L50→L38, Lock-On L45→L41, Hyper Beam L67→L52 |
| Gallade | Cross Chop L1, Double Kick L1 | Wide Guard L23→L20 |
| Probopass | Heavy Slam L11, Shock Wave L17, Ancient Power L20, Flash Cannon L39, Iron Head L54 | Rock Throw L10→L1, Sandstorm L34→L33 |
| Dusknoir | Snatch L37 | Astonish L9→L1, Foresight L14→L8, Pursuit L22→L11, Shadow Sneak L17→L14, Will-O-Wisp L25→L18, Hex L38→L21, Payback L49→L26, Curse L33→L29, Mean Look L46→L34, Shadow Ball L41→L40 |
| Froslass | Trick L1, Icicle Spear L21, Frost Breath L26, Curse L49 | Hail L54→L15, Draining Kiss L23→L18, Captivate L41→L23, Ice Beam L44→L37, Blizzard L48→L47 |
| Sylveon | Lucky Chant L1, Jump Kick L1, Confide L1, Double Kick L14, Bite L17, Wrap L25, Amnesia L32, Dazzling Gleam L37, Encore L48, Hyper Voice L52 | Sand Attack L5→L4, Quick Attack L13→L6, Swift L17→L12, Misty Terrain L29→L22 |
| Mr. Mime |  | Role Play L43→L3, Meditate L8→L5, Double Slap L11→L10, Encore L18→L12, Reflect L22→L18, Light Screen L22→L18, Psybeam L25→L24, Substitute L29→L27, Recycle L32→L30, Trick L36→L32, Psychic L39→L36, Baton Pass L46→L43, Safeguard L50→L47 |
| Sceptile |  | Pursuit L18→L10, False Swipe L51→L13, Dragon Breath L24→L21, Slash L33→L29, Detect L39→L38, Quick Guard L57→L48 |
| Clamperl |  | Shell Smash L50→L40 |
| Magnezone |  | Spark L19→L17, Screech L39→L19, Electro Ball L29→L22, Magnet Rise L53→L28, Discharge L43→L37, Gyro Ball L59→L45 |

</details>

Legacy learnset adds never remove a move. **Left out at this engine's learnset cap** (lowest-level adds kept): Venusaur Frenzy Plant L55, Charizard Outrage L48, Charizard Fire Blast L52, Charizard Blast Burn L55, Arbok Foul Play L48, Persian Hyper Beam L50, Golduck Power Gem L42, Dodrio Mega Kick L52, Dewgong Work Up L27, Dewgong Avalanche L44, Dewgong Blizzard L50, Muk Body Slam L37, Muk Pain Split L38, Muk Punishment L45, Muk Hammer Arm L52, Hypno Skill Swap L35, Hypno Zen Headbutt L38, Hypno Foul Play L42, Electrode Rain Dance L42, Electrode Nasty Plot L54, Electrode Refresh L59, Hitmonlee Bounce L43, Hitmonchan Power-Up Punch L7, Hitmonchan Karate Chop L25, Hitmonchan Dynamic Punch L36, Hitmonchan Dizzy Punch L39, Hitmonchan Submission L42, Hitmonchan Shadow Punch L47, Jolteon Zap Cannon L52, Flareon Play Rough L48, Flareon Fire Blast L52, Flareon Superpower L52, Mew Zen Headbutt L30, Meganium Giga Drain L26, Meganium Heal Pulse L42, Meganium Sunny Day L46, Meganium Flower Shield L54, Typhlosion Endure L47, Typhlosion Fire Blast L50, Noctowl Hyper Voice L41, Noctowl Defog L43, Ledian Giga Drain L36, Ledian Barrier L41, Ledian Me First L46, Ariados Electroweb L1, Ariados Fury Swipes L10, Ariados Poison Fang L13, Ariados Twineedle L18, Ariados Giga Drain L25, Ariados Psychic L30, Ariados Megahorn L43, Ariados Knock Off L44, Togetic Air Cutter L25, Togetic Tri Attack L39, Togetic Defog L47, Togetic Soft-Boiled L50, Xatu Drill Peck L40, Xatu Morning Sun L49, Ampharos Tail Glow L62, Forretress Pin Missile L1, Forretress Mega Drain L15, Forretress Steamroller L32, Forretress Spike Cannon L33, Granbull Heal Bell L31, Granbull Take Down L32, Granbull Super Fang L34, Granbull Crunch L39, Granbull Thrash L44, Granbull Double-Edge L47, Qwilfish Sludge Bomb L45, Magcargo Earthquake L50, Donphan Curse L52, Hitmontop Low Sweep L15, Hitmontop Seismic Toss L22, Hitmontop Storm Throw L28, Hitmontop Dig L29, Hitmontop Dynamic Punch L36, Hitmontop Sucker Punch L42, Hitmontop Iron Tail L51, Grovyle Dual Chop L36, Grovyle Extreme Speed L41, Grovyle Dragon Pulse L54, Sceptile Extreme Speed L1, Sceptile Fake Out L5, Sceptile Vine Whip L10, Sceptile Razor Leaf L15, Sceptile Astonish L16, Sceptile Growth L18, Sceptile Leaf Tornado L24, Sceptile Focus Energy L26, Sceptile Solar Beam L51, Mightyena Take Down L27, Mightyena Super Fang L39, Mightyena Double-Edge L43, Mightyena Torment L46, Pelipper Air Slash L36, Ninjask Air Cutter L34, Ninjask Acrobatics L34, Ninjask Metal Claw L38, Ninjask Quick Guard L50, Exploud Work Up L22, Exploud Outrage L49, Skitty Mimic L43, Skitty Wish L47, Delcatty Play Rough L30, Delcatty Encore L32, Delcatty Hyper Voice L34, Delcatty Moonblast L42, Delcatty Mimic L43, Delcatty Wish L47, Lairon Earthquake L51, Lairon Head Smash L56, Aggron Autotomize L44, Aggron Earthquake L51, Aggron Head Smash L56, Medicham Jump Kick L22, Medicham Rolling Kick L23, Medicham Extrasensory L29, Medicham Drain Punch L32, Plusle Fake Out L30, Plusle Extreme Speed L37, Plusle Volt Tackle L48, Minun Thunderbolt L28, Minun Magnetic Flux L28, Minun Trick L34, Minun Wish L37, Minun Volt Tackle L48, Vibrava Dragon Rush L55, Vibrava Boomburst L59, Flygon Bug Buzz L44, Flygon Hyper Beam L55, Flygon Dragon Rush L55, Flygon Boomburst L59, Cacturne Dark Pulse L37, Altaria Feather Dance L28, Altaria Heal Bell L29, Altaria Dragon Claw L42, Baltoy Recover L53, Claydol Mud Shot L19, Claydol Psychic L36, Claydol Zen Headbutt L41, Claydol Earthquake L42, Claydol Recover L53, Kecleon Psychic L37, Kecleon Double-Edge L44, Shuppet Destiny Bond L56, Banette Astonish L14, Banette Revenge L25, Banette Substitute L34, Banette Shadow Claw L37, Banette Destiny Bond L50, Dusclops Snatch L37, Dusclops Sucker Punch L44, Dusclops Phantom Force L53, Chimecho Psyshock L20, Chimecho Psychic L38, Chimecho Wish L38, Chimecho Magic Room L44, Chimecho Hyper Voice L47, Walrein Frost Breath L29, Walrein Dive L33, Walrein Avalanche L40, Walrein Hydro Pump L47, Slaking Double-Edge L50, Slaking Giga Impact L65, Togekiss Tri Attack L45, Togekiss Defog L47, Togekiss Soft-Boiled L50, Yanmega Supersonic L20, Yanmega Signal Beam L24, Yanmega Air Cutter L26, Yanmega Slash L28, Yanmega Acrobatics L49, Gallade Brick Break L28, Gallade Sacred Sword L39, Gallade Zen Headbutt L46, Dusknoir Sucker Punch L44, Dusknoir Phantom Force L53, Dusknoir Drain Punch L58, Froslass Sheer Cold L58.

### evolution changes (16)

- Poliwag → Poliwhirl: level 25 → 18 (yellow)
- Goldeen → Seaking: level 33 → 26 (xy)
- Spinarak → Ariados: level 22 → 21 (crystal)
- Pineco → Forretress: level 29 → 25 (crystal)
- Slugma → Magcargo: level 38 → 27 (crystal)
- Ralts → Kirlia: level 20 → 16 (emerald)
- Aron → Lairon: level 32 → 28 (emerald)
- Vibrava → Flygon: level 45 → 42 (emerald)
- Venonat → Venomoth: level 31 → 28 (xy)
- Swablu → Altaria: level 35 → 30 (xy)
- Kadabra → Alakazam: **added** method level (42) (yellow)
- Machoke → Machamp: **added** method level (38) (yellow)
- Graveler → Golem: **added** method level (38) (yellow)
- Haunter → Gengar: **added** method level (42) (yellow)
- Eevee → Glaceon: **added** method item (Dawn Stone) (xy)
- Murkrow → Honchkrow: **added** method move (Beat Up) (xy)

Skipped (engine lacks it): Seadra -> Kingdra: item Dragon Scale not found in this engine; Tyrogue -> Hitmontop: item Brick Piece not found in this engine; Clamperl -> Huntail: item Deepseatooth not found in this engine; Clamperl -> Gorebyss: item Deepseascale not found in this engine; Rhydon -> Rhyperior: item Protector not found in this engine; Rhydon -> Rhyperior: item Protector not found in this engine; Electabuzz -> Electivire: item Electirizer not found in this engine; Electabuzz -> Electivire: item Electirizer not found in this engine; Magmar -> Magmortar: item Magmarizer not found in this engine; Magmar -> Magmortar: item Magmarizer not found in this engine; Feebas -> Milotic: item Prism Scale not found in this engine; Dusclops -> Dusknoir: item Reaper Cloth not found in this engine
