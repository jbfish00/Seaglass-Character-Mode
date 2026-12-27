-- Live test: the player's battle back sprite is the character's (2026-12-25). The same file in Seaglass and Lazarus.
--
-- Walks into the grass from a savestate with Character Mode on for CM_CHAR (or off), then watches the real battle: every
-- 64x64 sprite's video memory and palette are compared with the expected art (CM_BACK_EXPECT, written by
-- tools/tests/back_pic_env.py from sprites/back/ or, for a character the game draws itself, from the base ROM).
--   CM_EXPECT=on      the picture stands there in its own palette, and on the send-out the CM_FRAMES pictures of the throw
--                     are all seen (a native bust is one still picture; Lazarus plays the short throw: poses 0, 1, 3)
--   CM_EXPECT=off     CM off: no sprite ever shows the character's art
-- Env: CM_STILL (one picture only: a native bust), CM_CHAR, CM_EXPECT, CM_BACK_EXPECT, CM_FRAMES, CM_GAME (seaglass / lazarus), CM_SHOTS, CM_EXPECT_CHECKS
local H = dofile("tools/mgba_scripts/harness.lua")
local K = H.KEY
local setFlag, setVar = H.setFlag or H.flagSet, H.setVar or H.varSet
local GAME = os.getenv("CM_GAME")
local CFG = ({ seaglass = { sprites = 0x02039810, var = 0x40E4 }, lazarus = { sprites = 0x0203B5CC, var = 0x40E0 } })[GAME]
local ON = os.getenv("CM_EXPECT") ~= "off"
local FRAMES = tonumber(os.getenv("CM_FRAMES"))
local SHOTS = os.getenv("CM_SHOTS")
local fh = assert(io.open(os.getenv("CM_BACK_EXPECT"), "rb")); local blob = fh:read("a"); fh:close()
local WANT, PAL = {}, {}
for i = FRAMES - 1, 0, -1 do WANT[blob:sub(i * 2048 + 1, (i + 1) * 2048)] = i end
for k = 1, 15 do PAL[k] = string.unpack("<I2", blob, FRAMES * 2048 + 2 * k + 1) end

H.onFrame(function(f)
    if f ~= 5 then return end
    if ON then setFlag(0x2B0); setVar(CFG.var, tonumber(os.getenv("CM_CHAR"))) end
    local seq = {}
    local function add(k, n) for _ = 1, n do seq[#seq + 1] = k end end
    if GAME == "seaglass" then
        add(K.RIGHT, 3); add(K.DOWN, 3)
        for _ = 1, 60 do add(K.RIGHT, 1); add(K.DOWN, 1); add(K.LEFT, 1); add(K.UP, 1) end
    else
        add(K.DOWN, 3); add(K.LEFT, 4); add(K.DOWN, 2); add(K.LEFT, 6); add(K.DOWN, 3)
        for _ = 1, 60 do add(K.DOWN, 2); add(K.UP, 2); add(K.LEFT, 1); add(K.DOWN, 2); add(K.UP, 2); add(K.RIGHT, 1) end
    end
    for _, k in ipairs(seq) do H.press(k, 16, 8) end
end)

-- the first 64x64 sprite whose video memory is one of the pictures: frame, its palette right?
local function look()
    for i = 0, 63 do
        local s = CFG.sprites + i * 0x44
        if (emu:read8(s + 0x3E) & 1) == 1 and (emu:read8(s + 1) >> 6) == 0 and (emu:read8(s + 3) >> 6) == 3 then
            local a2 = emu:read16(s + 4)
            local hit = WANT[emu:readRange(0x06010000 + (a2 & 0x3FF) * 32, 2048)]
            if hit then
                local ok = true
                for k = 1, 15 do ok = ok and emu:read16(0x05000200 + (a2 >> 12) * 32 + 2 * k) == PAL[k] end
                return hit, ok
            end
        end
    end
end
local inBattle, first, seen, palOk, order, last, shot, big = nil, nil, {}, 0, {}, nil, {}, 0
local function battle()          -- a wild battle draws 64x64 sprites; the overworld never does
    for i = 0, 63 do
        local s = CFG.sprites + i * 0x44
        if (emu:read8(s + 0x3E) & 1) == 1 and (emu:read8(s + 1) >> 6) == 0 and (emu:read8(s + 3) >> 6) == 3 then return true end
    end
end
H.onFrame(function(f)
    if f < 60 then return end
    if not inBattle then
        if f % 4 == 0 and battle() then inBattle = f; H.clearInput(); H.log("battle at frame " .. f) end
        if f > 14000 then H.assertTrue("a wild battle started", false); H.finish() end
        return
    end
    local dt = f - inBattle
    if dt > 300 and dt % 40 == 0 and dt < 900 then H.press(K.A, 4) end
    local hit, ok = look()
    if hit then
        first = first or dt
        if not seen[hit] then seen[hit] = true; order[#order + 1] = hit; if SHOTS then emu:screenshot(("%s_pose%d.png"):format(SHOTS, hit)) end end
        if ok then palOk = palOk + 1 end
        if dt == 260 and SHOTS then emu:screenshot(SHOTS .. "_stand.png") end
    end
    if dt == 260 and SHOTS and not hit then emu:screenshot(SHOTS .. "_stand.png") end
    if dt == 1000 then
        H.log(("pictures in the order seen: %s; first at +%s; in its own palette on %d frames"):format(table.concat(order, " "), tostring(first), palOk))
        H.assertTrue("a wild battle started", true)
        if ON then
            H.assertTrue("the character's own picture stands on the player's side, in its own palette", seen[0] and palOk > 60)
            local want, had = {}, {}            -- two poses with the same picture (Steven's 1 and 2) are seen as one
            for _, i in ipairs(os.getenv("CM_STILL") and { 0 } or GAME == "seaglass" and { 0, 1, 2, 3, 4 } or { 0, 1, 3 }) do
                local k = WANT[blob:sub(i * 2048 + 1, (i + 1) * 2048)]
                if not had[k] then had[k] = true; want[#want + 1] = k end
            end
            want = table.concat(want, " ")
            H.assertTrue(("the pictures of the throw came in the order %s"):format(want), table.concat(order, " ") == want)
        else
            H.assertTrue("Character Mode off: the character's picture never shows", #order == 0)
        end
        H.finish()
    end
end)
