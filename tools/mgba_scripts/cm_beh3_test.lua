-- Live layer: behaviour round 3 (Seaglass, 2026-12-11; tools/character_mode/behaviour_cards.json "round": 3, stubs in dead
-- HandleMoveInputUnused 0x0805DE18). The real ROM code runs on the emulated CPU: at ReadKeys' entry (main thread,
-- every frame) every register is saved, the CPU is pointed at a card's hook site with chosen inputs, a breakpoint at the
-- instruction after the hook reads the result, then every register is restored and the game goes on. N draws per card.
--   Disable  site 0x080A2B5A, r2 = 0xA0 (the byte with its low nibble cleared) -> r2 = 0xA0 | t, t in 4..7, all seen
--   Encore   site 0x080A2C6C, r3 = 0                                         -> r3 in 4..8, all seen
--   Taunt    site 0x080A4AD0, r1 = 0, carry clear                             -> r1 in 3..5, all seen
--   Flail    site 0x080CB1B4, r1 = maxHP 96, [r3+42] = HP 30                  -> GetScaledHPFraction = 15 (own 48ths; 64ths would be 20)
-- Each also checks the registers the stub must keep. The CM_NO_BEH3 build (the previous release) FAILS: Disable 4,
-- Encore 3, Taunt 3 (Flail is 15 in both: never edited since 2026-12-21). Env: CM_EXPECT_CHECKS, N (draws per random card, default 120).
local H = dofile("tools/mgba_scripts/harness.lua")
local N = tonumber(os.getenv("N") or "120")
local HOOK = 0x080007B0          -- ReadKeys (main loop, once a frame; CallCallbacks is not reached from this state)
local SCRATCH = 0x0203FF00
local REGS = {"r0", "r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11", "r12", "sp", "lr", "cpsr"}
local CARRY = 1 << 29
local cases = {
    {name = "Disable", site = 0x080A2B5A, ret = 0x080A2B5E, n = N,
     set = {r1 = 0x22222222, r2 = 0xA0, r3 = 0x44444444}, out = "r2", keep = {"r1", "r3"}},
    {name = "Encore", site = 0x080A2C6C, ret = 0x080A2C70, n = N,
     set = {r0 = 0x11111111, r1 = 0x22222222, r2 = 0x33333333, r3 = 0}, out = "r3", keep = {"r0", "r1", "r2"}},
    {name = "Taunt", site = 0x080A4AD0, ret = 0x080A4AD4, n = N,
     set = {r0 = 0x11111111, r1 = 0, r2 = 0x33333333, r3 = 0x44444444}, out = "r1", keep = {"r0", "r2", "r3"}},
    {name = "Flail", site = 0x080CB1B4, ret = 0x080CB1BE, n = 1,
     set = {r1 = 96, r3 = SCRATCH}, out = "r0", keep = {}},
}
local ci, k, saved, savedMem, cur, warm = 1, 0, nil, nil, nil, 30
local got = {}
for _, c in ipairs(cases) do got[c.name] = {vals = {}, kept = true} end

local function restore()
    for _, r in ipairs(REGS) do emu:writeRegister(r, saved[r]) end
    if savedMem then emu:write16(SCRATCH + 42, savedMem) savedMem = nil end
    emu:writeRegister("pc", HOOK)
    cur = nil
end

local function report()
    local function seen(t, lo, hi)
        local all, inr = true, true
        for v = lo, hi do if not t[v] then all = false end end
        for v, _ in pairs(t) do if v < lo or v > hi then inr = false end end
        return all and inr
    end
    local function list(t) local s = {} for v, n in pairs(t) do s[#s + 1] = v .. "x" .. n end table.sort(s) return table.concat(s, " ") end
    local d, e, t, f = got.Disable, got.Encore, got.Taunt, got.Flail
    H.log("Disable timers: " .. list(d.vals)); H.log("Encore timers: " .. list(e.vals)); H.log("Taunt timers: " .. list(t.vals))
    H.assertTrue("Disable: every draw 4..7 (high nibble kept) and all four seen", seen(d.vals, 4, 7) and d.hi)
    H.assertTrue("Encore: every draw 4..8 and all five seen", seen(e.vals, 4, 8))
    H.assertTrue("Taunt: every draw 3..5 and all three seen", seen(t.vals, 3, 5))
    H.assertTrue("the stubs keep the caller's registers", d.kept and e.kept and t.kept)
    H.assertEq("Flail: GetScaledHPFraction(30, 96) (the hack's own 48ths)", next(f.vals), 15)
    H.finish()
end

emu:setBreakpoint(function()
    if cur or ci > #cases then return end
    if H.frame() < warm then return end
    local c = cases[ci]
    saved = {}
    for _, r in ipairs(REGS) do saved[r] = emu:readRegister(r) end
    for r, v in pairs(c.set) do emu:writeRegister(r, v) end
    if c.name == "Taunt" then emu:writeRegister("cpsr", saved.cpsr & ~CARRY) end
    if c.name == "Flail" then savedMem = emu:read16(SCRATCH + 42); emu:write16(SCRATCH + 42, 30) end
    cur = c
    emu:writeRegister("pc", c.site)
end, HOOK)

for _, c in ipairs(cases) do
    emu:setBreakpoint(function()
        if cur ~= c then return end
        local v = emu:readRegister(c.out)
        local g = got[c.name]
        if c.name == "Disable" then
            g.hi = (g.hi == nil or g.hi) and (v & 0xF0) == 0xA0
            v = v & 0x0F
        end
        g.vals[v] = (g.vals[v] or 0) + 1
        for _, r in ipairs(c.keep) do
            if emu:readRegister(r) ~= c.set[r] then g.kept = false end
        end
        k = k + 1
        if k >= c.n then ci, k = ci + 1, 0 end
        restore()
        if ci > #cases then report() end
    end, c.ret)
end
H.onFrame(function(f) if f > warm + 4000 then H.log("timeout: case " .. ci) report() end end)
