-- Live layer: Solo Mode gifts go to the PC (2026-12-05; ruling 9; src/solo_mode.c CM_SoloGiveNative).
-- From solo_active.ss (the pick layer's end: Solo on as Pikachu, party [Pikachu], facing the mart clipboard) on the
-- build_solo_gift_testrom.py ROM, whose clipboard runs the hack's native give idiom through a real give site's word
-- (Hoppip Lv5). A at the clipboard, then B to clear the give's messages.
--   WANT=pc:    the party stays [Pikachu] (count 1), box 0 gains the Hoppip, gSpecialVar_Result = 1 ("sent to the PC")
--   WANT=party: (Solo off: SOLO_OFF=1, or the control ROM) the Hoppip joins the party (count 2), box 0 unchanged
-- Env: WANT, SOLO_OFF, CM_EXPECT_CHECKS.
local H = dofile("tools/mgba_scripts/harness.lua")
local D = dofile("tools/mgba_scripts/mon_decrypt.lua")
local WANT = os.getenv("WANT") or "pc"
local K = H.KEY
local VAR_SOLO = 0x40E0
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
        before.party, before.box = emu:read8(H.gPlayerPartyCount), box0()
        H.log(string.format("before: solo=%d party=%d box0=%d slot0=%d", H.getVar(VAR_SOLO), before.party, before.box,
              D.decode(H.gPlayerParty).species))
    end
    if f == 60 then H.press(K.A, 6) end
end)
H.mash(K.B, 200, 1400, 30)
H.onFrame(function(f)
    if f == 1500 then
        local party, box = emu:read8(H.gPlayerPartyCount), box0()
        local last = D.decode(H.gPlayerParty + (party - 1) * 100).species
        H.log(string.format("after: party=%d (last %d) box0=%d result=%d", party, last, box, emu:read16(0x020055F0)))
        H.assertEq("the fixture is Solo as Pikachu (or off)", before.party, 1)
        if WANT == "pc" then
            H.assertEq("party unchanged (the gift went to the PC)", party, before.party)
            H.assertEq("box0 +1", box, before.box + 1)
            H.assertEq("party[0] is still Pikachu", D.decode(H.gPlayerParty).species, 25)
        else
            H.assertEq("the gift joined the party", party, before.party + 1)
            H.assertEq("box0 unchanged", box, before.box)
            H.assertEq("the new party member is the Hoppip", last, 187)
        end
        H.finish()
    end
end)
