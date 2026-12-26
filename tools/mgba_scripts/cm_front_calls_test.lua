-- Live test: which callers of the game's "player's front picture" functions get the character (2026-12-26). The same file in Seaglass
-- and Lazarus.
-- The screens that are hard to walk to (Battle Dome cards, Pokedex size screens) and the callers that must keep the game's picture
-- (new-game intro, link partners, recorded battles) are run on the emulated CPU from their real call instruction: at ReadKeys' entry
-- (once a frame) every register is saved, the CPU is put on the BL with its arguments, a breakpoint on the next instruction reads the
-- picture id, everything is put back. Every site with both genders, Character Mode on and off; the trainer card also with
-- gReceivedRemoteLinkPlayers set. Literal lists: 0 = stock always, 1 = the player's own, 2 = the card.
-- Env: CM_GAME, CM_CHAR, CM_FRONT_ROW (the character's row, from tools/tests/front_checks.py)
local H = dofile("tools/mgba_scripts/harness.lua")
local setVar = H.setVar or H.varSet
local GAME, ROW = os.getenv("CM_GAME"), tonumber(os.getenv("CM_FRONT_ROW"))
local HOOK = 0x080007B0          -- ReadKeys in both games
local VAR, REMOTE = GAME == "seaglass" and 0x40E4 or 0x40E0, GAME == "seaglass" and 0x03002619 or 0x0300261D
local REGS = { "r0", "r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12", "sp", "lr", "cpsr" }
local G = function(g) return { r0 = g }, 71 + g end                                  -- PlayerGenderToFrontTrainerPicId(gender)
local F = function(g) return { r0 = g == 0 and 60 or 63 }, 71 + g end                -- FacilityClassToPicIndex(class)
local H2 = function(g) return { r0 = g, r1 = 1 }, 71 + g end                         -- ..._Debug(gender, getClass)
local O = function(g) return { r0 = 1, r1 = g, r2 = 0 }, emu:read16(0x085E4BEC + 0x4C + 0x14 + 4 * g) end   -- (outfit 1, gender, front)
local SITES = ({
    seaglass = {
        { 0x0806DC5C, G, 1 }, { 0x0806EC5E, G, 1 }, { 0x0806EC66, G, 1 }, { 0x080B3E60, G, 1 }, { 0x081997BC, G, 1 }, { 0x081A367C, G, 1 },
        { 0x08145F9A, H2, 1 }, { 0x0820E3FC, F, 2 },
        { 0x0805B4A6, G, 0 }, { 0x0805B564, G, 0 }, { 0x0805FE48, G, 0 }, { 0x08061C58, G, 0 }, { 0x08061C70, G, 0 },
        { 0x081628F6, F, 0 }, { 0x0816292E, F, 0 }, { 0x0820E434, F, 0 },
    },
    lazarus = {
        { 0x0815581C, O, 1 }, { 0x0806DEE4, O, 1 }, { 0x0806EC6C, O, 1 }, { 0x0823A426, O, 1 }, { 0x0823A4D4, O, 1 },
        { 0x081B1004, G, 1 }, { 0x081BC358, G, 1 }, { 0x0822A9F4, O, 2 },
        { 0x080605A0, O, 0 }, { 0x081720B0, O, 0 }, { 0x081720EC, O, 0 },
        { 0x0805BDFA, G, 0 }, { 0x0805BEAE, G, 0 }, { 0x080623C0, G, 0 }, { 0x080623D8, G, 0 },
    },
})[GAME]
local cases = {}
for _, s in ipairs(SITES) do
    for g = 0, 1 do
        for _, on in ipairs({ true, false }) do cases[#cases + 1] = { s = s, g = g, on = on, own = on and s[3] > 0 } end
        if s[3] == 2 then cases[#cases + 1] = { s = s, g = g, on = true, remote = 1, own = false } end
    end
end
local ci, cur, saved, bad, own, stock = 1, nil, nil, {}, 0, 0

local function cm(on)
    if H.clearFlag then (on and H.setFlag or H.clearFlag)(0x2B0)
    else
        local a = H.flagAddr(0x2B0); local bit = 1 << (0x2B0 % 8)
        emu:write8(a, on and (emu:read8(a) | bit) or (emu:read8(a) & (0xFF ~ bit)))
    end
    setVar(VAR, on and tonumber(os.getenv("CM_CHAR")) or 0)
end

emu:setBreakpoint(function()
    if cur or ci > #cases or H.frame() < 30 then return end
    local c = cases[ci]
    saved = {}
    for _, r in ipairs(REGS) do saved[r] = emu:readRegister(r) end
    cm(c.on); emu:write8(REMOTE, c.remote or 0)
    local regs, st = c.s[2](c.g)
    c.want = c.own and ROW or st
    for r, v in pairs(regs) do emu:writeRegister(r, v) end
    cur = c
    emu:writeRegister("pc", c.s[1])
end, HOOK)
for _, s in ipairs(SITES) do
    emu:setBreakpoint(function()
        if not cur or cur.s ~= s then return end
        local v = emu:readRegister("r0")
        if v ~= cur.want then bad[#bad + 1] = ("%08X gender %d %s%s: %d, want %d"):format(s[1], cur.g, cur.on and "on" or "off", cur.remote and " link" or "", v, cur.want)
        elseif cur.own then own = own + 1 else stock = stock + 1 end
        ci = ci + 1
        for _, r in ipairs(REGS) do emu:writeRegister(r, saved[r]) end
        emu:write8(REMOTE, 0)
        emu:writeRegister("pc", HOOK)
        cur = nil
    end, s[1] + 4)
end
H.onFrame(function(f)
    if ci <= #cases and f < 1500 then return end
    for _, b in ipairs(bad) do H.log("WRONG " .. b) end
    H.log(("%d calls: %d gave the character, %d the game's own picture"):format(ci - 1, own, stock))
    H.assertEq("every call site was run", ci - 1, GAME == "seaglass" and 66 or 62)
    H.assertEq("the player's own pictures are the character", own, 16)
    H.assertEq("wrong pictures", #bad, 0)
    H.finish()
end)
