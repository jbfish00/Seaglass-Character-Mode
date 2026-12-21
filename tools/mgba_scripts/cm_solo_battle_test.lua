-- Live layer: Solo Mode's battle lock (2026-12-05; src/solo_mode.c CM_CB2_InitBattle / CM_SoloFinishBattle).
-- From at_8_8.ss (free roam next to Route 101 grass) a Pikachu (species 25; its 100 raw bytes taken from Lazarus's
-- fixture: the struct is self-contained, encrypted by its own pid / ot id) is written into party slot 1 and slot 0 keeps
-- whatever the fixture holds, so the party is two families: [X, Pikachu]. Character Mode is off. VAR_SOLO = SOLO (25 =
-- Pikachu's family, 0 = Solo off). The player walks into grass until a wild battle starts, then runs.
--   SOLO=25: while the battle runs the battle party is [Pikachu] alone (count 1) and the copy pointer (VAR_SOLO_HI/LO) is
--            set; Pikachu is the mon sent out (gBattleMons[0]); afterwards the party is [X, Pikachu] again, same order,
--            and the copy pointer is cleared.
--   SOLO=0:  control: the battle party is the whole party (count 2) and X (slot 0) is sent out.
--   TWO=1:   1-vs-2 (2026-12-11; ruling 2026-12-08; as Lazarus's layer): BATTLE_TYPE_TWO_OPPONENTS is ORed into
--            gBattleTypeFlags right after CM_CB2_InitBattle's call of the engine's CB2_InitBattle (its first BL) and
--            cleared again at the end of that frame, so only Solo's decision sees two trainers. With one family member
--            the copy is still made (the SOLO=25 assertions); the CM_SOLO_OLD_TWO build keeps the whole party there and
--            FAILS them.
--   WHITE=1: blackout (2026-12-20): at the action menu the battler's HP is set to 1 (once) and the foe made fast, strong
--            and bulky; FIGHT until the foe's hit lands. SOLO=25: the family (Pikachu) faints with X alive -> a lost
--            battle (gBattleOutcome 2, 800 frames after the faint), X never sent out, afterwards [X, Pikachu] with
--            Pikachu healed by the whiteout. SOLO=0: X leads and faints; the battle goes on (outcome 0).
--   EVO=1:   evolution (2026-12-20): slot 1 is re-encoded as Caterpie (10) Lv6, 1 EXP short of Lv7 (Medium Fast 343),
--            one move (Tackle); the foe is set to 1 HP and FIGHT wins. SOLO=10: the battle party is [Caterpie] alone,
--            Caterpie (battle slot 0, real slot 1) levels, and after the battle the real slot 1 evolves into Metapod (11)
--            while X (slot 0) is untouched: CM_SoloFinishBattle remaps gLeveledUpInBattle from battle slots to real
--            slots. The CM_SOLO_OLD_EVO build (the bits left on battle slots) checks X instead and FAILS. SOLO=0: X
--            leads and wins; the native path: slot 1 is Metapod exactly when its level reached 7 (party Exp. Share).
-- Env: SOLO, TWO, WHITE, EVO, CM_EXPECT_CHECKS, CM_SHOT (png prefix). Needs MGBA_HEADLESS_DEBUGGER=1 (a breakpoint on CM_CB2_InitBattle).
local H = dofile("tools/mgba_scripts/harness.lua")
local L = dofile(os.getenv("SOLO_LAYOUT") or "build/solo_layout.lua")   -- a control build: its own layout
local D = dofile("tools/mgba_scripts/mon_decrypt.lua")
local K = H.KEY
local FLAG_CM, VAR_SOLO, VAR_HI, VAR_LO = 0x2B0, 0x40E0, 0x40E1, 0x40E3
local SOLO = tonumber(os.getenv("SOLO") or "25")
local SHOT = os.getenv("CM_SHOT")
local GBATTLEMONS = 0x02000360
local PIKACHU = "88f27b1b6b49c93cbbd5d5d5d5d5d5d5d5d50202bbd5d5d5d5d5d500959b0000fabbb2279ebb5238e3897318c4bbe627cebb"
    .. "b227fda59a27e3bbb227e3bbb227e3bbb227e3e1372627e9951be3bbb2270000000005ff120012000b000a000e0009000c00"
local hits, inBattle, done = 0, nil, false
local WHITE = os.getenv("WHITE") == "1"
local EVO = os.getenv("EVO") == "1"
local wonAt, evoSet = nil, false
local OUTCOME = 0x02000698                 -- gBattleOutcome (intake/data/seaglass.symmatch.json; WHITE asserts it both ways)
local weakened, faintAt, outcomeAfter, xSent = false, nil, nil, false
local introAt, origS0, endedAt

local function party()
    local t = {}
    for i = 0, 5 do t[#t + 1] = D.decode(H.gPlayerParty + i * 100).species end
    return t
end
local function ptr() return (H.getVar(VAR_HI) << 16) | H.getVar(VAR_LO) end

H.breakpoint("CM_CB2_InitBattle", L.CM_CB2_InitBattle, function() hits = hits + 1 end)

local FLAGS, TWO_OPP, twoSet, twoCleared = 0x020002C0, 1 << 15, nil, false
if os.getenv("TWO") == "1" then
    local fn = L.CM_CB2_InitBattle & ~1
    local at
    for a = fn, fn + 0x20, 2 do
        if (emu:read16(a) >> 11) == 0x1E and (emu:read16(a + 2) >> 11) == 0x1F then at = a + 4 break end
    end
    assert(at, "no BL in CM_CB2_InitBattle")
    H.log(string.format("TWO: CM_CB2_InitBattle %08X, flags set at %08X", fn, at))
    H.breakpoint("TWO flags", at, function()
        if twoSet then return end
        twoSet = H.frame()
        emu:write32(FLAGS, emu:read32(FLAGS) | TWO_OPP)
    end)
    H.onFrame(function(f)
        if twoSet and not twoCleared and f >= twoSet then
            twoCleared = true
            emu:write32(FLAGS, emu:read32(FLAGS) & ~TWO_OPP)
            H.log(string.format("TWO: flag cleared, party count now %d", emu:read8(H.gPlayerPartyCount)))
        end
    end)
end

H.onFrame(function(f)
    if f == 5 then
        assert(#PIKACHU == 200, "Pikachu fixture is " .. #PIKACHU .. " hex chars")
        for i = 0, 99 do emu:write8(H.gPlayerParty + 100 + i, tonumber(PIKACHU:sub(2 * i + 1, 2 * i + 2), 16)) end
        emu:write8(H.gPlayerPartyCount, 2)
        if EVO then   -- Caterpie Lv6, 342 EXP (Lv7 = 343), Tackle only (a full move list would prompt on Metapod's Harden)
            D.edit(H.gPlayerParty + 100, function(g, a) g.species = 10; g.item = 0; g.exp = 342; a.moves = {33, 0, 0, 0}; a.pp = {35, 0, 0, 0} end)
            emu:write8(H.gPlayerParty + 100 + 0x54, 6)
            local m = D.decode(H.gPlayerParty + 100)
            H.log(string.format("EVO: slot 1 species %d exp %d checksum ok %s", m.species, m.exp, tostring(m.ok)))
        end
        H.clearFlag(FLAG_CM)
        H.setVar(VAR_SOLO, SOLO); H.setVar(VAR_HI, 0); H.setVar(VAR_LO, 0)
        local p = party()
        origS0 = p[1]
        H.log(string.format("setup: solo=%d party count=%d [%d,%d]", SOLO, emu:read8(H.gPlayerPartyCount), p[1], p[2]))
        local seq = {}
        local function add(k, n) for _ = 1, n do seq[#seq + 1] = k end end
        add(K.RIGHT, 3); add(K.DOWN, 3)
        for _ = 1, 60 do add(K.RIGHT, 1); add(K.DOWN, 1); add(K.LEFT, 1); add(K.UP, 1) end
        for _, k in ipairs(seq) do H.press(k, 16, 6) end
    end
    -- the battle's start: Solo's own CB2_InitBattle wrapper ran (the 9 pool words are retargeted to it); the family copy is
    -- made AFTER the original returns, so the in-battle snapshot is taken 200 frames later
    if not introAt and hits > 0 and f > 10 then
        introAt = f
        H.clearInput()                                   -- the walking route's remaining presses
        H.log("battle wrapper ran at f=" .. f)
    end
    if introAt and f == introAt + 200 then
        local p = party()
        inBattle = { count = emu:read8(H.gPlayerPartyCount), s0 = p[1], s1 = p[2], ptr = ptr() }
        H.log(string.format("in battle: party count=%d [%d,%d] copy=%08X", inBattle.count, p[1], p[2], inBattle.ptr))
    end
    if introAt and f == introAt + 420 then
        inBattle.sent = emu:read16(GBATTLEMONS)
        H.log("sent out: species " .. inBattle.sent)
        if SHOT then emu:screenshot(SHOT .. "_battle.png") end
    end
    if introAt and inBattle and not endedAt then
        if SOLO ~= 0 and inBattle.ptr ~= 0 and ptr() == 0 and f > introAt + 420 then endedAt = f; H.log("battle ended at f=" .. f) end
        if SOLO == 0 and f == introAt + 1800 then endedAt = f - 90 end
    end
    if WHITE and introAt and inBattle and f >= introAt + 420 then
        if not weakened then
            weakened = true
            emu:write16(GBATTLEMONS + 0x2A, 1); emu:write16(GBATTLEMONS + 0x02, 1); emu:write16(GBATTLEMONS + 0x08, 1)   -- ours: 1 HP, attack + sp. atk 1
            H.log("WHITE: battler 0 (species " .. emu:read16(GBATTLEMONS) .. ") at 1 HP")
        end
        if not faintAt then
            emu:write16(GBATTLEMONS + 0x60 + 0x2A, 500); emu:write16(GBATTLEMONS + 0x60 + 0x06, 999)
            emu:write16(GBATTLEMONS + 0x60 + 0x02, 999); emu:write16(GBATTLEMONS + 0x60 + 0x08, 999)   -- foe: bulky, first, strong
            if emu:read16(GBATTLEMONS + 0x2A) == 0 then faintAt = f; H.log("WHITE: battler 0 fainted at f=" .. f) end
        end
        if SOLO ~= 0 and emu:read16(GBATTLEMONS) == origS0 and origS0 ~= 25 then xSent = true end
        if faintAt and f == faintAt + 800 then outcomeAfter = emu:read8(OUTCOME); H.log("WHITE: gBattleOutcome 800 frames after the faint: " .. outcomeAfter) end
        if SOLO == 0 and faintAt and f == faintAt + 900 then endedAt = f end
    end
    if EVO and introAt and inBattle and f >= introAt + 420 and not wonAt then
        if not evoSet then evoSet = true; H.log("EVO: battler 0 species " .. emu:read16(GBATTLEMONS)) end
        if emu:read16(GBATTLEMONS + 0x60 + 0x2A) > 1 then emu:write16(GBATTLEMONS + 0x60 + 0x2A, 1) end   -- foe 1 HP (never revived)
        emu:write16(GBATTLEMONS + 0x06, 999)                                                              -- ours first
        if emu:read8(OUTCOME) == 1 then wonAt = f; H.log("EVO: won at f=" .. f) end
        if SHOT and (f - introAt) % 200 == 0 then
            emu:screenshot(SHOT .. "_e" .. (f - introAt) .. ".png")
            H.log(string.format("EVO f+%d: hp ours %d foe %d outcome %d", f - introAt, emu:read16(GBATTLEMONS + 0x2A), emu:read16(GBATTLEMONS + 0x60 + 0x2A), emu:read8(OUTCOME)))
        end
        if f > introAt + 440 then
            -- the action and move cursors are remembered across battles: steer to FIGHT / move 1 (top-left) before each A
            local k = (f - introAt) % 140
            if k == 0 or k == 54 then H.press(K.LEFT, 4) elseif k == 12 or k == 66 then H.press(K.UP, 4)
            elseif k == 24 or k == 78 then H.press(K.A, 4) elseif k == 110 then H.press(K.B, 4) end
        end
    end
    -- after the win only A (B would cancel the evolution scene)
    if EVO and wonAt and not done and f > wonAt and (f - wonAt) % 60 == 30 then H.press(K.A, 4) end
    if EVO and not done and ((wonAt and f == wonAt + 3000) or f == 14000) then
        done = true
        local p = party()
        local lv1 = emu:read8(H.gPlayerParty + 100 + 0x54)
        local after = { count = emu:read8(H.gPlayerPartyCount), s0 = p[1], s1 = p[2], ptr = ptr() }
        H.log(string.format("EVO after: party count=%d [%d,%d] slot 1 Lv%d copy=%08X", after.count, p[1], p[2], lv1, after.ptr))
        if SHOT then emu:screenshot(SHOT .. "_after.png") end
        H.assertTrue("EVO: a wild battle started (Solo's battle wrapper ran)", introAt ~= nil and inBattle ~= nil)
        if not introAt or not inBattle then H.finish() return end
        H.assertTrue("EVO: the battle was won", wonAt ~= nil)
        if SOLO ~= 0 then
            H.assertEq("EVO: battle party = the family only (count)", inBattle.count, 1)
            H.assertEq("EVO: the mon sent out is Caterpie", inBattle.sent, 10)
            H.assertTrue("EVO: Caterpie reached Lv7", lv1 >= 7)
            H.assertEq("EVO: real slot 1 evolved into Metapod", after.s1, 11)
            H.assertTrue("EVO: X (slot 0) untouched, party count 2", after.count == 2 and after.s0 == origS0)
            H.assertEq("EVO: the copy pointer is cleared", after.ptr, 0)
        else
            H.assertTrue("EVO off: slot 0 (X) is sent out", inBattle.sent == inBattle.s0 and inBattle.sent ~= 10)
            H.assertEq("EVO off: slot 1 is Metapod exactly when it reached Lv7", after.s1, lv1 >= 7 and 11 or 10)
        end
        H.finish() return
    end
    if EVO then return end
    -- WHITE: FIGHT + the first move, B through the texts, until the faint
    if WHITE and introAt and f > introAt + 440 and not faintAt and f < introAt + 6000 then
        local k = (f - introAt) % 120
        if k == 0 then H.press(K.A, 4) elseif k == 40 then H.press(K.A, 4) elseif k == 80 then H.press(K.B, 4) end
    end
    if WHITE and faintAt and SOLO ~= 0 and not endedAt and (f - faintAt) % 60 == 0 then H.press(K.B, 4) end
    -- run: the action menu's Run is bottom-right; B clears text, the cycle repeats until the battle is over
    if not WHITE and introAt and f > introAt + 440 and f < introAt + 3000 and not endedAt then
        local k = (f - introAt) % 120
        if k == 0 then H.press(K.RIGHT, 4) elseif k == 20 then H.press(K.DOWN, 4)
        elseif k == 40 then H.press(K.A, 4) elseif k == 80 then H.press(K.B, 4) end
    end
    if endedAt and f == endedAt + 1 then H.clearInput() end
    if done then return end
    if WHITE and endedAt and SOLO ~= 0 and f > endedAt and f < endedAt + 1500 and (f - endedAt) % 60 == 0 then H.press(K.A, 4) end
    if (endedAt and f == endedAt + (WHITE and SOLO ~= 0 and 1600 or 90)) or f == 12000 then
        done = true
        local p = party()
        local after = { count = emu:read8(H.gPlayerPartyCount), s0 = p[1], s1 = p[2], ptr = ptr() }
        H.log(string.format("after: party count=%d [%d,%d] copy=%08X", after.count, p[1], p[2], after.ptr))
        if SHOT then emu:screenshot(SHOT .. "_after.png") end
        H.assertTrue("a wild battle started (Solo's battle wrapper ran)", introAt ~= nil)
        if not introAt or not inBattle then H.finish() return end
        if WHITE then
            H.assertTrue("WHITE: battler 0 fainted", faintAt ~= nil)
            H.assertEq("WHITE: gBattleOutcome 800 frames after the faint", outcomeAfter or -1, SOLO ~= 0 and 2 or 0)
            if SOLO ~= 0 then
                H.assertEq("WHITE: battle party = the family only (count)", inBattle.count, 1)
                H.assertEq("WHITE: the mon sent out is Pikachu", inBattle.sent, 25)
                H.assertEq("WHITE: X (not family) never sent out", xSent and 1 or 0, 0)
                H.assertTrue("WHITE: after, [X, Pikachu] in their own slots", after.count == 2 and after.s0 == origS0 and after.s1 == 25)
                local hp, mx = emu:read16(H.gPlayerParty + 100 + 0x56), emu:read16(H.gPlayerParty + 100 + 0x58)
                H.log("WHITE: Pikachu hp " .. hp .. "/" .. mx)
                H.assertTrue("WHITE: the whiteout healed Pikachu (HP = max)", hp == mx and hp > 0)
                H.assertEq("WHITE: the copy pointer is cleared", after.ptr, 0)
            end
            H.finish() return
        end
        if SOLO ~= 0 then
            H.assertEq("battle party = the family only (count)", inBattle.count, 1)
            H.assertTrue("the battle ended (the copy was merged back)", endedAt ~= nil)
            H.assertEq("battle party slot 0 is Pikachu", inBattle.s0, 25)
            H.assertTrue("the copy pointer is set during the battle", inBattle.ptr >= 0x02000000 and inBattle.ptr < 0x02040000)
            H.assertEq("the mon sent out is Pikachu", inBattle.sent, 25)
            H.assertEq("after: the whole party is back (count)", after.count, 2)
            H.assertTrue("after: same order [X, Pikachu]", after.s0 == origS0 and after.s1 == 25)
            H.assertEq("after: the copy pointer is cleared", after.ptr, 0)
        else
            H.assertEq("control: battle party = the whole party (count)", inBattle.count, 2)
            H.assertTrue("control: slot 0 (not Pikachu) is sent out", inBattle.sent == inBattle.s0 and inBattle.sent ~= 25)
            H.assertTrue("control: after, [X, Pikachu]", after.count == 2 and after.s1 == 25)
        end
        H.finish()
    end
end)
