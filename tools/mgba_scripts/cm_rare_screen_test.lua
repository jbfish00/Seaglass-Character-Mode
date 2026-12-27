-- Live test: the end credits' cyclist, the head on the Frontier Pass's map and the figure in the cable car (2026-12-26).
-- The screen is opened with the game's own function (CB2_StartCreditsSequence, ShowFrontierMap, CB2_LoadCableCar) from an overworld
-- savestate; video memory and the unfaded palette are compared with the SOURCE art (tools/tests/rare_screen_env.py).
-- Env: CM_SCREEN credits | pass | cable, CM_GENDER, CM_EXPECT on | off, CM_CHAR, CM_RARE, CM_FOOT, CM_SHOTS
local H = dofile("tools/mgba_scripts/harness.lua")
local S, G, ON = os.getenv("CM_SCREEN"), tonumber(os.getenv("CM_GENDER") or 0), os.getenv("CM_EXPECT") == "on"
local f = assert(io.open(os.getenv("CM_RARE"), "rb")); local ART = f:read("a"); f:close()
local PAL, CYC, HEAD, FOOT = ART:sub(3, 32), ART:sub(33, 14368), ART:sub(14369, 14496), ART:sub(14497)
assert(#FOOT == tonumber(os.getenv("CM_FOOT")))
local HOOK, SET_CB2 = 0x080007B0, 0x08000684
-- calls: { function, r0, frame }; the Frontier Pass opens first (ShowFrontierPass), then its map (ShowFrontierMap)
local CALLS = ({ credits = { { SET_CB2, 0x080F20D9, 30 } }, pass = { { 0x081401F8, 0x080F20D9, 30 }, { 0x08141348, 0x080F20D9, 180 } },
    cable = { { SET_CB2, 0x080DD3BD, 30 } } })[S]
local OLD_CB = { credits = 0x080F3570, pass = 0x08141344 }
local TAG, RANGE, PTAG, UNFADED, SPR = 0x03006344, 0x030063C4, 0x03006644, 0x02018C90, 0x0202063C
local opened, seen = nil, false
local REGS = { "r0", "r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12", "sp", "lr", "cpsr" }

local saved, k = nil, 1
emu:setBreakpoint(function()
    if saved then
        for _, r in ipairs(REGS) do emu:writeRegister(r, saved[r]) end
        saved, k = nil, k + 1
        if k > #CALLS then opened = H.frame() end
        return
    end
    if opened or H.frame() < CALLS[k][3] then return end
    if k == 1 then
        local sb1 = emu:read32(H.gSaveBlock1Ptr)
        emu:write8(emu:read32(H.gSaveBlock2Ptr) + 8, G);
        (ON and H.setFlag or H.clearFlag)(0x2B0)
        H.setVar(0x40E4, tonumber(os.getenv("CM_CHAR")))
        if S == "pass" then emu:write8(sb1 + 4, 26); emu:write8(sb1 + 5, 4); emu:write16(sb1, 20); emu:write16(sb1 + 2, 30) end
    end
    saved = {}
    for _, r in ipairs(REGS) do saved[r] = emu:readRegister(r) end
    emu:writeRegister("r0", CALLS[k][2]); emu:writeRegister("lr", HOOK | 1); emu:writeRegister("pc", CALLS[k][1])
end, HOOK)
-- the head is only drawn when the map lies in the frontier (map section 58): answer that for GetCurrentRegionMapSectionId's caller
if S == "pass" then emu:setBreakpoint(function() emu:writeRegister("r0", 58) end, 0x08141886) end
if OLD_CB[S] then emu:setBreakpoint(function() seen = true end, OLD_CB[S]) end

local function tiles(tag)
    for k = 0, 63 do if emu:read16(TAG + 2 * k) == tag then return 0x06010000 + 32 * emu:read16(RANGE + 4 * k) end end
end
local function pal(tag)
    for k = 0, 15 do if emu:read16(PTAG + 2 * k) == tag then return emu:readRange(UNFADED + 512 + 32 * k + 2, 30) end end
end
local function same(tag, want) local a = tiles(tag); return a ~= nil and emu:readRange(a, #want) == want end

H.onFrame(function(n)
    if not opened or n < opened + (S == "cable" and 200 or S == "credits" and 700 or 150) then return end
    if os.getenv("CM_SHOTS") then emu:screenshot(os.getenv("CM_SHOTS") .. ".png") end
    local pic, p
    if S == "credits" then
        pic, p = same(1002 + G, CYC), pal(1002 + G) == PAL
        local bike = tiles(1001)
        H.assertEq("the separate bicycle is " .. (ON and "gone" or "there"), bike ~= nil and emu:readRange(bike, 0x1000) == ("\0"):rep(0x1000), ON)
    elseif S == "pass" then
        pic, p = same(4, HEAD .. HEAD), pal(4 + G) == PAL
    else
        seen, pic, p = true, false, false
        for a = 0, 1023 - #FOOT // 32 do if emu:readRange(0x06010000 + 32 * a, #FOOT) == FOOT then pic = true end end
        for k = 0, 15 do if emu:readRange(UNFADED + 512 + 32 * k + 2, 30) == PAL then p = true end end
    end
    H.assertEq("the screen opened", seen, true)
    H.assertEq("the picture is the character's", pic, ON)
    H.assertEq("the palette is the character's", p, ON)
    H.finish()
end)
