# Source ROM

- File: `seaglass v3.0.gba`
- Our patched ROM is 33,554,432 bytes (32 MiB) since 2026-12-25: the player art sits at 0x09000000 and up.
- Size: 16,777,216 bytes (16 MiB) — standard/unexpanded GBA cart size, not enlarged despite Seaglass's large cross-gen roster claims (achieved via compression/repointing within the vanilla map, common for pokeemerald-expansion-based hacks).
- SHA1: `b9f4d332d30fc88c379f9e037f9eae3b2755ead4` (see `rom.sha1`)
- Header: title `POKEMON EMER`, game code `BPEE`, maker `01`, version byte `0` — confirms Emerald (English/USA, rev 0) base.
- Provenance: extracted from `seaglass v3.0.zip` (single raw `.gba` file, no readme) supplied directly by the user — already the Seaglass patch applied to a clean Emerald ROM (not a base ROM + separate patch to combine ourselves). Filename version (`v3.0`) matches the latest publicly documented Seaglass release researched during planning.
- All addresses/offsets recorded anywhere in this project are pinned to this exact SHA1. A differently-repackaged "same version" file must be re-verified before trusting any note here against it.
