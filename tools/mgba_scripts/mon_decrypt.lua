-- Decrypt a party/box mon's 48-byte substructure block (Gen 3 layout, kept by
-- pokeemerald-expansion): key = personality ^ otId, order = personality % 24,
-- Growth substructure: species u16 @0, item u16 @2, experience u32 @4.
-- The checksum (u16 @ +0x1C, the sum of the decrypted u16s) validates it.
local M = {}
local ORDERS = { "GAEM","GAME","GEAM","GEMA","GMAE","GMEA","AGEM","AGME","AEGM","AEMG","AMGE","AMEG",
                 "EGAM","EGMA","EAGM","EAMG","EMGA","EMAG","MGAE","MGEA","MAGE","MAEG","MEGA","MEAG" }
function M.decode(addr)
    local pid, otid = emu:read32(addr), emu:read32(addr + 4)
    local key = pid ~ otid
    local words = {}
    for i = 0, 11 do words[i] = emu:read32(addr + 0x20 + 4 * i) ~ key end
    local sum = 0
    for i = 0, 11 do sum = (sum + (words[i] & 0xFFFF) + (words[i] >> 16)) & 0xFFFF end
    local pos = ORDERS[pid % 24 + 1]:find("G") - 1
    local g0, g1 = words[pos * 3], words[pos * 3 + 1]
    return { pid = pid, species = g0 & 0x7FF, exp = g1 & 0x1FFFFF, raw_exp = g1,
             ok = sum == emu:read16(addr + 0x1C), level = emu:read8(addr + 0x54) }
end
-- Edit a mon in place (2026-12-20, the Solo evolution layer): decrypt the 12 words, hand the Growth and Attacks
-- substructures to fn as tables, re-encode them, recompute the checksum, re-encrypt.
--   g = {species, item, exp}   a = {moves = {m1..m4}, pp = {p1..p4}}
function M.edit(addr, fn)
    local pid, otid = emu:read32(addr), emu:read32(addr + 4)
    local key = pid ~ otid
    local w = {}
    for i = 0, 11 do w[i] = emu:read32(addr + 0x20 + 4 * i) ~ key end
    local order = ORDERS[pid % 24 + 1]
    local gp, ap = (order:find("G") - 1) * 3, (order:find("A") - 1) * 3
    local g = { species = w[gp] & 0xFFFF, item = w[gp] >> 16, exp = w[gp + 1] }
    local a = { moves = { w[ap] & 0xFFFF, w[ap] >> 16, w[ap + 1] & 0xFFFF, w[ap + 1] >> 16 },
                pp = { w[ap + 2] & 0xFF, (w[ap + 2] >> 8) & 0xFF, (w[ap + 2] >> 16) & 0xFF, w[ap + 2] >> 24 } }
    fn(g, a)
    w[gp] = (g.species & 0xFFFF) | ((g.item & 0xFFFF) << 16)
    w[gp + 1] = g.exp & 0xFFFFFFFF
    w[ap] = (a.moves[1] & 0xFFFF) | ((a.moves[2] & 0xFFFF) << 16)
    w[ap + 1] = (a.moves[3] & 0xFFFF) | ((a.moves[4] & 0xFFFF) << 16)
    w[ap + 2] = (a.pp[1] & 0xFF) | ((a.pp[2] & 0xFF) << 8) | ((a.pp[3] & 0xFF) << 16) | ((a.pp[4] & 0xFF) << 24)
    local sum = 0
    for i = 0, 11 do sum = (sum + (w[i] & 0xFFFF) + (w[i] >> 16)) & 0xFFFF end
    emu:write16(addr + 0x1C, sum)
    for i = 0, 11 do emu:write32(addr + 0x20 + 4 * i, w[i] ~ key) end
end
return M
