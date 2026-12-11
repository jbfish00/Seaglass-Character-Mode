-- Live layers: Solo gifts, the Daycare egg and the in-game trade (2026-12-11; user ruling 2026-12-08;
-- src/solo_mode.c CM_SoloGiveEgg / CM_SoloTradeToPC; ported from Lazarus's cm_solo_gifts2_test.lua). From solo_active.ss
-- (Solo on as Pikachu, party [Pikachu], facing the mart clipboard) on a build_solo_gifts2_testrom.py ROM. A at the
-- clipboard, then B to clear any message.
--   MODE=egg:   both Daycare slots get the party Pikachu's BoxPokemon (sb1 + 0x2700, stride 0x8C, offspringPersonality
--               at +0x118; read off GiveEggFromDaycare's thunk 0x080F5121 -> _GiveEggFromDaycare 0x080F4F50), the
--               clipboard runs `special 0xBB`.
--               WANT=pc: the party stays [Pikachu] (count 1) and box 0 gains the egg; WANT=party: the egg joins (count 2).
--   MODE=trade: slot 1 = a copy of slot 0 (count 2), the clipboard runs `setvar 0x8005, 1; callnative CM_SoloTradeToPC`.
--               WANT=pc: count 1, box 0 +1; WANT=party: count 2, box 0 unchanged.
--   LONE=1 (trade): the party is left at [Pikachu] and 0x8005 = 1 points past it: nothing moves (count 1, box 0 +0).
-- Env: MODE, WANT, LONE, SOLO_OFF, CM_EXPECT_CHECKS.
local H = dofile("tools/mgba_scripts/harness.lua")
local MODE, WANT, LONE = os.getenv("MODE") or "egg", os.getenv("WANT") or "pc", os.getenv("LONE") == "1"
local K = H.KEY
local VAR_SOLO = 0x40E0
local DAYCARE = 0x2700
local before = {}

local function box0()
    local base = emu:read32(H.gPokemonStoragePtr)
    local n = 0
    for slot = 0, 29 do if emu:read32(base + 4 + slot * 80) ~= 0 then n = n + 1 end end
    return n
end

H.onFrame(function(f)
    if f == 10 then
        if os.getenv("SOLO_OFF") == "1" then H.setVar(VAR_SOLO, 0) end
        if MODE == "egg" then
            local dc = emu:read32(H.gSaveBlock1Ptr) + DAYCARE
            for s = 0, 1 do
                for i = 0, 79 do emu:write8(dc + s * 0x8C + i, emu:read8(H.gPlayerParty + i)) end
            end
            emu:write32(dc + 2 * 0x8C, 0x1234ABCD)         -- offspringPersonality
        elseif not LONE then
            for i = 0, 99 do emu:write8(H.gPlayerParty + 100 + i, emu:read8(H.gPlayerParty + i)) end
            emu:write8(H.gPlayerPartyCount, 2)
        end
        before.party, before.box = emu:read8(H.gPlayerPartyCount), box0()
        H.log(string.format("before: mode=%s solo=%d party=%d box0=%d", MODE, H.getVar(VAR_SOLO), before.party, before.box))
    end
    if f == 60 then H.press(K.A, 6) end
end)
H.mash(K.B, 200, 1000, 30)
H.onFrame(function(f)
    if f == 1100 then
        local party, box = emu:read8(H.gPlayerPartyCount), box0()
        H.log(string.format("after: party=%d box0=%d", party, box))
        if LONE then
            H.assertEq("lone mon: the party keeps it", party, 1)
            H.assertEq("lone mon: box0 unchanged", box, before.box)
        elseif MODE == "egg" then
            if WANT == "pc" then
                H.assertEq("egg: the party stays [Pikachu]", party, before.party)
                H.assertEq("egg: box0 +1", box, before.box + 1)
            else
                H.assertEq("egg: joined the party", party, before.party + 1)
                H.assertEq("egg: box0 unchanged", box, before.box)
            end
        else
            if WANT == "pc" then
                H.assertEq("trade: slot 1 went to the PC", party, 1)
                H.assertEq("trade: box0 +1", box, before.box + 1)
            else
                H.assertEq("trade: the party keeps both", party, 2)
                H.assertEq("trade: box0 unchanged", box, before.box)
            end
        end
        H.finish()
    end
end)
