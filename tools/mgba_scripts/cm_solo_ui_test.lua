-- Live layer: Solo Mode's pick at the REAL code-entry screen (2026-12-05; src/solo_mode.c, tools/inject_character_mode.py "Solo Mode").
-- From naming_open.ss (the CODE naming screen open at the mart clipboard, cursor on 'A'): type SOLO<n> (letters on the
-- UPPER page, then SELECT x2 to the digits page, the cursor carries over), commit (START -> A), A-mash the dialogue, assert.
-- Env: SOLO_CODE (default SOLO25), SOLO_EXPECT = pick | refused | invalid, SOLO_NUM (the number expected, pick: 25 = Pikachu),
--      SOLO_CM = 1 presets Character Mode on (flag 0x2B0 + char) first (refused), SOLO_SAVE = a savestate path to write at the
--      end (pick: tools/savestates/solo_active.ss, the gift layer's start), CM_EXPECT_CHECKS.
-- Breakpoints (MGBA_HEADLESS_DEBUGGER=1) on Solo's own functions prove which path ran, so a layer where nothing happened
-- cannot pass: CM_SoloCode (the code reached Solo's matcher), CM_SoloPushForms (pick path), CM_SoloStash (the party sweep).
local H = dofile("tools/mgba_scripts/harness.lua")
local L = dofile("build/solo_layout.lua")
local D = dofile("tools/mgba_scripts/mon_decrypt.lua")
local K = H.KEY
local FLAG_CM, VAR_CHAR, VAR_SOLO = 0x2B0, 0x40E4, 0x40E0
local code = os.getenv("SOLO_CODE") or "SOLO25"
local expect = os.getenv("SOLO_EXPECT") or "pick"
local num = tonumber(os.getenv("SOLO_NUM") or "25")
local PARTY_COUNT = H.gPlayerPartyCount

local ROWS = { "ABCDEF .", "GHIJKL ,", "MNOPQRS ", "TUVWXYZ " }
local function findKey(ch)
    for r, row in ipairs(ROWS) do
        local c = row:find(ch, 1, true)
        if c then return r - 1, c - 1 end
    end
    error("char not on the UPPER page: " .. ch)
end

local plan = {}                                  -- {key, frames until the next step}
local function add(k, w) plan[#plan + 1] = { k, w or 40 } end
local cr, cc, others = 0, 0, false
for i = 1, #code do
    local ch = code:sub(i, i)
    if ch:match("%d") then
        if not others then                       -- park at (0,0), SELECT x2 (settle 70 frames each)
            while cr > 0 do add(K.UP) cr = cr - 1 end
            while cc > 0 do add(K.LEFT) cc = cc - 1 end
            add(K.SELECT, 70); add(K.SELECT, 70)
            others = true
        end
        local d = ch:byte() - 48                 -- digits page: 0-4 on row 0, 5-9 on row 1
        local r, c = d // 5, d % 5
        while cr < r do add(K.DOWN) cr = cr + 1 end
        while cr > r do add(K.UP) cr = cr - 1 end
        while cc < c do add(K.RIGHT) cc = cc + 1 end
        while cc > c do add(K.LEFT) cc = cc - 1 end
        add(K.A)
    else
        assert(not others, "letters after digits not supported")
        local r, c = findKey(ch)
        while cr < r do add(K.DOWN) cr = cr + 1 end
        while cr > r do add(K.UP) cr = cr - 1 end
        while cc < c do add(K.RIGHT) cc = cc + 1 end
        while cc > c do add(K.LEFT) cc = cc - 1 end
        add(K.A)
    end
end
add(K.START); add(K.A)
local f0, commit = 40, 40
for i, st in ipairs(plan) do
    local at = commit
    H.onFrame(function(g) if g == at then H.press(st[1], 8) end end)
    if i < #plan then commit = commit + st[2] end
end
local commitFrame = commit

local hits = { code = 0, push = 0, stash = 0 }
H.breakpoint("SoloCode", L.CM_SoloCode, function() hits.code = hits.code + 1 end)
H.breakpoint("SoloPushForms", L.CM_SoloPushForms, function() hits.push = hits.push + 1 end)
H.breakpoint("SoloStash", L.CM_SoloStash, function() hits.stash = hits.stash + 1 end)

local before = {}
H.onFrame(function(f)
    if f == 8 then
        if os.getenv("SOLO_CM") == "1" then H.setFlag(FLAG_CM); H.setVar(VAR_CHAR, 1) end
        before.party = emu:read8(PARTY_COUNT)
        before.s0 = D.decode(H.gPlayerParty).species
        H.log(("before: party=%d slot0=%d solo=%d cm=%d"):format(before.party, before.s0, H.getVar(VAR_SOLO), H.getFlag(FLAG_CM)))
    end
    if f == commitFrame - 20 then emu:screenshot("build/live_solo_typed_" .. expect .. ".png") end
end)
-- A through the form list's pick and the first message, then B only: an A at the clipboard after the script ended
-- reopens the code entry (solo_active.ss would then be saved with the naming screen up)
H.mash(K.A, commitFrame + 80, commitFrame + 200, 45)
H.mash(K.B, commitFrame + 230, commitFrame + 760, 45)
H.onFrame(function(f)
    if f == commitFrame + 900 then
        local party, solo = emu:read8(PARTY_COUNT), H.getVar(VAR_SOLO)
        local s0 = D.decode(H.gPlayerParty).species
        H.log(("observed: code=%d push=%d stash=%d party %d->%d slot0=%d solo=%d"):format(
              hits.code, hits.push, hits.stash, before.party, party, s0, solo))
        emu:screenshot("build/live_solo_end_" .. expect .. ".png")
        H.assertTrue("the typed code reached Solo's matcher (CM_SoloCode ran)", hits.code >= 1)
        if expect == "pick" then
            H.assertEq("VAR_SOLO = the picked species", solo, num)
            H.assertTrue("the form list ran (CM_SoloPushForms)", hits.push >= 1)
            H.assertEq("the party was swept (CM_SoloStash ran once)", hits.stash, 1)
            H.assertEq("the party is the one Pokemon", party, 1)
            H.assertEq("party slot 0 is the picked species", s0, num)
            H.assertEq("the Pokemon is Lv5", emu:read8(H.gPlayerParty + 0x54), 5)
            H.assertEq("Character Mode stays off", H.getFlag(FLAG_CM), 0)
            local sv = os.getenv("SOLO_SAVE")
            if sv then emu:saveStateFile(sv); H.log("saved " .. sv) end
        else
            H.assertEq("VAR_SOLO stays 0", solo, 0)
            H.assertEq("the form list never ran", hits.push, 0)
            H.assertEq("the party was not swept", hits.stash, 0)
            H.assertEq("party unchanged", party, before.party)
            H.assertEq("slot 0 unchanged", s0, before.s0)
        end
        H.finish()
    end
end)
