-- Live test: the player's front picture is the character's (2026-12-26). The same file in Seaglass and Lazarus.
--
-- CM_SCREEN picks the real screen, opened by the game's own code:
--   card      START > the player's name: the trainer card            partner   the same with gReceivedRemoteLinkPlayers set (a link
--             partner's card runs the same code): the STOCK picture
--   hof       CB2_DoHallOfFameScreenDontSaveData put into gMain      mugshot   a wild battle whose transition is set to the
--             (what GameClear does, without the save)                           Elite Four / Champion one (id 12) as it starts
--   continue  Lazarus: save in game, reset, the Continue screen
-- A picture is "shown" when all its 8x8 tiles (each distinct, non-empty one) stand in video memory and its 15 colours in one row of
-- palette memory (the trainer card draws into a window, the others are sprites; the tiles are the same). While one is awaited, the
-- other one must never be complete: with Character Mode on the character's and not the stock one, off or `partner` the reverse.
-- Env: CM_SCREEN, CM_EXPECT (on / off = Character Mode), CM_CHAR, CM_GAME, CM_FRONT_EXPECT (tools/tests/front_pic_env.py), CM_SHOTS
local H = dofile("tools/mgba_scripts/harness.lua")
local K = H.KEY
local setFlag, setVar = H.setFlag or H.flagSet, H.setVar or H.varSet
local function clearFlag(flag)
    if H.clearFlag then return H.clearFlag(flag) end
    local a = H.flagAddr(flag); emu:write8(a, emu:read8(a) & (0xFF ~ (1 << (flag % 8))))
end
local GAME, SCREEN = os.getenv("CM_GAME"), os.getenv("CM_SCREEN")
local C = ({
    seaglass = { var = 0x40E4, actions = 0x0201D334, count = 0x0201D330, main = 0x030014B4, hof = 0x08145814, trans = { 0x080B1710, 0x080B1758, 0x080B17D4 },
                 remote = 0x03002619 },
    lazarus = { var = 0x40E0, actions = 0x0201F098, count = 0x0201F097, main = 0x030014B8, hof = 0x081550B0, trans = { 0x080B2574, 0x080B25BC, 0x080B2638 },
                remote = 0x0300261D },
})[GAME]
local CM_ON = os.getenv("CM_EXPECT") ~= "off"
local WANT_OWN = CM_ON and SCREEN ~= "partner"
local SHOTS = os.getenv("CM_SHOTS")
local fh = assert(io.open(os.getenv("CM_FRONT_EXPECT"), "rb")); local blob = fh:read("a"); fh:close()
local ZERO = ("\0"):rep(32)

-- the 64x64 picture k as the tiles it covers when drawn dx, dy pixels off the 8-pixel grid
local function picture(k, dx, dy)
    local b, tiles, n, seen = blob:sub(k * 0x820 + 1, (k + 1) * 0x820), {}, 0, {}
    local function px(x, y)
        x, y = x - dx, y - dy
        if x < 0 or y < 0 or x > 63 or y > 63 then return 0 end
        local v = b:byte(((y // 8) * 8 + x // 8) * 32 + (y % 8) * 4 + (x % 8) // 2 + 1)
        return x % 2 == 0 and v & 15 or v >> 4
    end
    for t = 0, 80 do
        local row = {}
        for i = 0, 31 do
            local x, y = t % 9 * 8 + i % 4 * 2, t // 9 * 8 + i // 4
            row[#row + 1] = string.char(px(x, y) | px(x + 1, y) << 4)
        end
        local s = table.concat(row)
        if s ~= ZERO and not seen[s] then seen[s] = true; n = n + 1; tiles[n] = s end
    end
    return { tiles = tiles, n = n, pal = b:sub(0x800 + 3, 0x820) }
end
-- the card's own offsets (sTrainerPicOffset: 1,0 on an Emerald card, 13,4 on a FireRed one), modulo 8; sprites sit on the grid
local GRID = (SCREEN == "card" or SCREEN == "partner") and { { 1, 0 }, { 5, 4 } } or { { 0, 0 } }
local own, stock = {}, {}
for i, g in ipairs(GRID) do own[i] = picture(0, g[1], g[2]) end

local function stockPicture()       -- the id the untouched game would use, from the save block and its own tables
    local sb2 = emu:read32(H.gSaveBlock2Ptr or 0x03003668)
    local gender = emu:read8(sb2 + 8)
    if GAME == "seaglass" then return 71 + (gender ~= 0 and 1 or 0) end
    return emu:read16(0x085E4BEC + 0x4C * emu:read8(sb2 + 0x16) + 0x14 + 4 * gender)
end

local function shown1(p, vram, pal)
    for i = 1, p.n do
        local at, ok = 1, false
        while true do
            at = vram:find(p.tiles[i], at, true)
            if not at then break end
            if (at - 1) % 32 == 0 then ok = true; break end
            at = at + 1
        end
        if not ok then return false end
    end
    for row = 0, 31 do if pal:sub(row * 32 + 3, row * 32 + 32) == p.pal then return true end end
    return false
end

local function shown(ps, vram, pal)
    for _, p in ipairs(ps) do if shown1(p, vram, pal) then return true end end
    return false
end

local t0, ownAt, stockAt, forced = nil, nil, nil, 0
local LIMIT = ({ card = 400, partner = 400, hof = 2600, mugshot = 420, continue = 900 })[SCREEN]
local WAIT = ({ card = 100, partner = 100, hof = 60, mugshot = GAME == "lazarus" and 34 or 90, continue = 100 })[SCREEN]       -- keep looking this long after the first hit

H.onFrame(function(f)
    if f == 5 then
        if CM_ON then setFlag(0x2B0); setVar(C.var, tonumber(os.getenv("CM_CHAR"))) else clearFlag(0x2B0) end
        local id = stockPicture()
        for i, g in ipairs(GRID) do stock[i] = picture(1 + id, g[1], g[2]) end
        H.log(("stock picture %d; tiles own %d stock %d"):format(id, own[1].n, stock[1].n))
    end
end)

if SCREEN == "card" or SCREEN == "partner" then
    H.onFrame(function(f)
        if f == 20 then H.press(K.START, 6) end
        if f == 70 then
            local at
            for i = 0, emu:read8(C.count) - 1 do if emu:read8(C.actions + i) == 4 then at = i end end        -- MENU_ACTION_PLAYER
            assert(at, "no trainer card row in the START menu")
            for _ = 1, at do H.press(K.DOWN, 6, 8) end
        end
        if f == 220 then H.press(K.A, 6); t0 = f end
        if SCREEN == "partner" and f >= 220 then emu:write8(C.remote, 1) end
    end)
elseif SCREEN == "hof" then
    H.onFrame(function(f)
        if f == 30 then
            emu:write32(C.main, 0); emu:write8(C.main + 0x438, 0); emu:write32(C.main + 4, C.hof | 1); t0 = f
        end
    end)
elseif SCREEN == "mugshot" then
    for _, a in ipairs(C.trans) do
        emu:setBreakpoint(function() emu:writeRegister("r0", 12); forced = forced + 1; if not t0 then t0 = H.frame(); H.clearInput() end end, a)
    end
    H.onFrame(function(f)
        if f ~= 6 then return end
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
elseif SCREEN == "continue" then
    -- cm_saveload_test.lua's way through the START menu: Save, yes, overwrite, wait
    for _, pk in ipairs({ { 30, K.START }, { 80, K.DOWN }, { 100, K.DOWN }, { 120, K.DOWN }, { 150, K.A }, { 220, K.A }, { 300, K.A }, { 1200, K.A } }) do
        H.onFrame(function(f) if f == pk[1] then H.press(pk[2], 6) end end)
    end
    H.onFrame(function(f)
        if f == 1500 then emu:reset(); t0 = f end
        if t0 and f > 1600 and f % 40 == 0 and not (ownAt or stockAt) then H.press(K.A, 4) end
    end)
end

H.onFrame(function(f)
    if not t0 then
        if f > 14000 then H.assertTrue("the screen opened", false); H.finish() end
        return
    end
    local dt = f - t0
    if dt > 0 and dt % 4 == 0 then
        local vram, pal = emu:readRange(0x06000000, 0x18000), emu:readRange(0x05000000, 0x400)
        if not ownAt and shown(own, vram, pal) then ownAt = dt end
        if not stockAt and shown(stock, vram, pal) then stockAt = dt end
    end
    local at = WANT_OWN and ownAt or not WANT_OWN and stockAt
    if dt == LIMIT or (at and dt == at + WAIT) then
        if SHOTS then emu:screenshot(SHOTS .. ".png") end
        H.log(("%s: the character's picture first at %s, the stock one at %s"):format(SCREEN, tostring(ownAt), tostring(stockAt)))
        H.assertTrue("the screen opened", SCREEN ~= "mugshot" or forced > 0)
        if WANT_OWN then
            H.assertTrue("the character's own picture is on the screen in its own colours", ownAt ~= nil)
            H.assertTrue("the stock picture never is", stockAt == nil)
        else
            H.assertTrue("the stock picture is on the screen", stockAt ~= nil)
            H.assertTrue("the character's picture never is", ownAt == nil)
        end
        H.finish()
    end
end)
