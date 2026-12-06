-- Seaglass Character Mode — reusable test harness (mgba-headless).
--
-- This is the closed-binary port of Pokemon ROWE's testing methodology.
-- ROWE (full C source) compiled an in-game DEBUG MENU into the ROM
-- (src/debug.c: Give Pokemon, set VAR_CHARACTER_ID, warp, heal party,
-- toggle FLAG_SYS_NO_CATCHING, access PC) and drove it by hand through
-- mgba-qt with xdotool keypresses + screenshots. See docs/TESTING.md for
-- the full method-by-method mapping and what does/doesn't port.
--
-- We cannot compile a C menu into a closed binary. Instead every debug-menu
-- CAPABILITY is reproduced here from OUTSIDE the ROM, via mGBA's scripting
-- API: direct RAM read/write (= "Give Pokemon"/"set var"/"set flag"),
-- scripted controller input (= the human pressing buttons), breakpoints on
-- ROM addresses (= something ROWE's menu could NOT do at all), and state
-- assertions. Everything runs headless and deterministically, so unlike
-- ROWE's one-off manual playtests these are repeatable regression tests.
--
-- Usage from another script:
--   local H = dofile("tools/mgba_scripts/harness.lua")
--   H.onFrame(function(f) ... end)
--   H.press(H.KEY.A, 4)          -- press A for 4 frames, then release
--   H.sequence({{H.KEY.A, 4}, {H.KEY.DOWN, 2}})
--   H.log("something")
--   H.assertEq("party count", H.rd8(addr), 1)
--   H.finish()                   -- prints PASS/FAIL summary
--
-- Run:
--   ./tools/mgba_src/build/mgba-headless --script <yourscript.lua> \
--     [-t savestate] "rom/seaglass v3.0.gba" 2>&1 | grep -E "HARNESS|PASS|FAIL"
--
-- All API calls used here were empirically verified against this exact
-- mgba-headless build (see CLAUDE.md's Toolchain section) — emu:setBreakpoint,
-- emu:addKey/clearKey (genuinely drives the emulated pad, confirmed via
-- getKeys() observing 0->1->0), emu:read8/16/32, console:log.

local H = {}

-- GBA key bit indices, from mgba's include/mgba/internal/gba/input.h
H.KEY = {
    A = 0, B = 1, SELECT = 2, START = 3,
    RIGHT = 4, LEFT = 5, UP = 6, DOWN = 7,
    R = 8, L = 9,
}

-- ---------------------------------------------------------------- RAM anchors
--
-- CONFIRMED (this session, empirically, on rom/seaglass v3.0.gba @ rom.sha1):
--   The three most-referenced consecutive IWRAM words in the whole ROM are
--   0x030051B8 / 0x030051BC / 0x030051C0. All three read 0x00000000 at boot
--   and hold EWRAM pointers (0x0200C960 / 0x0200B9B0 / 0x0200FF74) by frame
--   240 — i.e. runtime-initialized pointers into EWRAM. This is exactly the
--   shape of pokeemerald-expansion's gSaveBlock2Ptr / gSaveBlock1Ptr /
--   gPokemonStoragePtr trio.
--
--   DISAMBIGUATED (this session, via probe_saveblock.lua on the truck state):
--     0x030051B8 -> gSaveBlock1Ptr    (header read as pos.x/y + WarpData
--                                       location: in the truck it read
--                                       x=2 y=2 map=25.40 — the truck map)
--     0x030051BC -> gSaveBlock2Ptr    (starts with the 8-byte playerName field)
--     0x030051C0 -> gPokemonStoragePtr (all zero at new game = empty PC)
--   SaveBlock1 layout confirmed vanilla: +0x00 s16 pos.x, +0x02 s16 pos.y,
--   +0x04 u8 mapGroup, +0x05 u8 mapNum, +0x06 u8 warpId. These give live
--   player coords + current map — the robust nav/scene-detection signal used
--   by nav_coords.lua (truck exit detected as map 25.40 -> 0.9 Littleroot).
H.SAVEBLOCK_PTRS = { 0x030051B8, 0x030051BC, 0x030051C0 }
H.gSaveBlock1Ptr = 0x030051B8
H.gSaveBlock2Ptr = 0x030051BC
H.gPokemonStoragePtr = 0x030051C0
-- SaveBlock1 field offsets (vanilla pokeemerald struct SaveBlock1):
H.SB1_POS_X   = 0x00  -- s16
H.SB1_POS_Y   = 0x02  -- s16
H.SB1_MAPGRP  = 0x04  -- u8
H.SB1_MAPNUM  = 0x05  -- u8

-- TODO / NOT YET CONFIRMED — these are what unlock the *state-mutation* half
-- of the ROWE debug-menu port ("Give Pokemon", "set var", "toggle catching").
-- They are much easier to find from a save that actually HAS a party than by
-- static analysis, which is why find_ram_anchors.lua exists: run it against a
-- savestate with Pokemon in the party and it will locate gPlayerParty by
-- scanning EWRAM for real 100-byte Pokemon structs. Until then, leave nil —
-- every helper below that needs one will fail loudly rather than poke a
-- guessed address (poking the wrong EWRAM address is exactly how you get a
-- "bug" that isn't real).
-- CONFIRMED (2026-07-15) once a starter (Torchic) was obtained autonomously:
-- gPlayerParty scanned by matching the player's OT-ID (SaveBlock2+0x0A =
-- 0x99BDB9EF) against EWRAM Pokemon records, then disambiguated from transient
-- copies by ROM literal-ref count (this address: 577 refs; the two copies: 3
-- each). Struct stride is 100 bytes (0x64 -- expansion kept vanilla size).
-- gEnemyParty is the adjacent block (gPlayerParty + 6*100 = 0x02019E78) in
-- pokeemerald layout -- verify before relying on it for the catch trace.
H.gPlayerParty = 0x02019C20   -- EWRAM base of the 6x100-byte party array
H.PARTY_STRIDE = 100          -- struct Pokemon size (bytes)
H.gEnemyParty = 0x02019E78    -- VERIFIED (2026-07-16): wild mon materializes here in battle
H.gPlayerPartyCount = 0x02019C1D  -- u8 count. CONFIRMED via GiveMonToPlayer's own
                                  -- literal pool + live catch (count 1->2).

-- Catch/give ENFORCEMENT (CONFIRMED 2026-07-16 via live headless catch trace +
-- disasm — see docs/ROUTINE_MAP.md). These are the Character-Mode Phase-4 hooks.
H.GiveMonToPlayer = 0x081AA5AC        -- party-add fn (BL target). The enforcement point.
H.GiveMon_callers = {
    battle_catch = 0x080A6A46,        -- PRIMARY catch hook (gate off-roster -> PC)
    egg_hatch    = 0x08188514,        -- daycare/hatch (exempt)
    script_gift  = 0x081F18DE,        -- ScriptGiveMon (gate gifts)
}
H.SetMonData = 0x081A9CA0
H.GetMonData = 0x081A94AC
H.AddBagItem = 0x0814D2D0
-- Bag "give item" (give_pokeballs.lua): pocket descriptor table EWRAM 0x0200B0B8
-- (stride 8, [pocket-1]={u32 slots*, u8 cap}); slot {u16 id, u16 qty^key};
-- key = u16 @ *gSaveBlock2Ptr+0xB0; Poke Ball = item id 1; Balls = pocket 2.
H.BAG_POCKETS = 0x0200B0B8
H.gSaveBlock1 = nil        -- resolved (deref'd) save block 1 base
-- CORRECTED 2026-07-16 (via Lazarus feedback loop — see docs/ROUTINE_MAP.md):
-- TRUE offsets, from static disasm of the flag/var primitives (found through
-- the script command table @0x0826D970) + live verification (61/61 FlagGet
-- return values predicted correctly via entry/exit breakpoints):
--   flags = SaveBlock1 + 0x13C0   (FlagGet 0x0810D35C, FlagSet 0x0810D254)
--   vars  = SaveBlock1 + 0x14EC   (GetVarPointer 0x0810D0C0)
-- The old values (FLAG_BLOCK=0x157E, VAR_BLOCK=0x156E) were WRONG: the
-- 2026-07-15 gate bisection's "flag 0x74 = byte +0x158C bit4" was actually
-- var 0x4050 |= 0x10 (0x158C = 0x14EC + 2*0x50). The Littleroot gate is a
-- coord trigger keyed on var 0x4050 (fires while ==0, runs an unconditional
-- push-back script @0x0827DC4A); flag 0x74 never gated it. Everything
-- downstream (starter, party find) remains valid — the var-poke legitimately
-- passed the gate.
H.VAR_BLOCK = 0x14EC       -- SaveBlock1-relative vars base; var N at +0x14EC+(N-0x4000)*2
H.FLAG_BLOCK = 0x13C0      -- SaveBlock1-relative base of the flags bitfield
function H.setVar(id, v)
    emu:write16(emu:read32(H.gSaveBlock1Ptr) + H.VAR_BLOCK + 2*(id - 0x4000), v)
end
function H.getVar(id)
    return emu:read16(emu:read32(H.gSaveBlock1Ptr) + H.VAR_BLOCK + 2*(id - 0x4000))
end
function H.setFlag(id)
    local a = emu:read32(H.gSaveBlock1Ptr) + H.FLAG_BLOCK + math.floor(id/8)
    emu:write8(a, emu:read8(a) | (1 << (id % 8)))
end
function H.getFlag(id)
    local a = emu:read32(H.gSaveBlock1Ptr) + H.FLAG_BLOCK + math.floor(id/8)
    return (emu:read8(a) >> (id % 8)) & 1
end
function H.clearFlag(id)
    local a = emu:read32(H.gSaveBlock1Ptr) + H.FLAG_BLOCK + math.floor(id/8)
    emu:write8(a, emu:read8(a) & (0xFF ~ (1 << (id % 8))))
end

-- ------------------------------------------------------------------- plumbing

local frame = 0
local frameHooks = {}
local passes, failures = 0, {}

function H.log(msg)
    console:log("HARNESS " .. tostring(msg))
end

function H.frame() return frame end

function H.onFrame(fn)
    table.insert(frameHooks, fn)
end

-- ------------------------------------------------------------------- memory

function H.rd8(a)  return emu:read8(a)  end
function H.rd16(a) return emu:read16(a) end
function H.rd32(a) return emu:read32(a) end

-- Writes are the "debug menu" half — give a Pokemon, set a var, flip a flag.
-- mGBA exposes write8/16/32 on the same emu object as the reads.
function H.wr8(a, v)  emu:write8(a, v)  end
function H.wr16(a, v) emu:write16(a, v) end
function H.wr32(a, v) emu:write32(a, v) end

function H.hex(v, width)
    return string.format("0x%0" .. (width or 8) .. "X", v)
end

-- Deref the save-block pointer trio (they're pointers, not the blocks).
function H.saveBlocks()
    local out = {}
    for i, p in ipairs(H.SAVEBLOCK_PTRS) do
        out[i] = emu:read32(p)
    end
    return out
end

-- ------------------------------------------------------------------ assertions

function H.assertEq(what, got, want)
    if got == want then
        passes = passes + 1
        H.log("PASS " .. what .. " = " .. tostring(got))
        return true
    end
    local msg = what .. ": got " .. tostring(got) .. ", want " .. tostring(want)
    table.insert(failures, msg)
    H.log("FAIL " .. msg)
    return false
end

function H.assertTrue(what, cond)
    return H.assertEq(what, cond and true or false, true)
end

function H.finish()
    -- ⚠️ 2026-08-20 (../game_plans/rowe_parity.md §1): until today this function
    -- emitted RESULT: PASS whenever #failures == 0, while `passes` was printed
    -- and never tested. A layer that asserted NOTHING -- because it
    -- mis-navigated, lost its savestate, wedged before reaching its checks, or
    -- had them edited away -- was indistinguishable from one that passed, and
    -- every runner in this repo greps only the RESULT line. ROWE had the
    -- identical hole: deleting 35 of its 36 Check() calls still reported
    -- ALL RUNS PASS.
    --
    -- Both guards live HERE rather than only in the runners, so an ad-hoc
    -- invocation cannot lie either:
    --   1. zero assertions is a FAIL, unconditionally.
    --   2. CM_EXPECT_CHECKS=<n> pins the tally. A changed tally is a
    --      regression even when every assertion that DID run passed -- that is
    --      how a probe list that generated fewer rows, or a loop that exited
    --      early, goes green while quietly checking less.
    local expected = nil
    if os and os.getenv then
        expected = tonumber(os.getenv("CM_EXPECT_CHECKS") or "")
    end
    -- Count assertions RUN, not assertions PASSED. Comparing against `passes`
    -- means a single genuine failure also trips the tally guard, which reports
    -- a structural change ("expected 3, ran 2") when nothing structural
    -- happened -- misleading on exactly the runs someone is already debugging.
    local ran = passes + #failures
    if ran == 0 then
        table.insert(failures,
            "ZERO assertions ran -- a run that asserts nothing is not a pass")
    elseif expected and ran ~= expected then
        table.insert(failures, string.format(
            "TALLY CHANGED: expected %d assertions, ran %d -- a changed tally is "
            .. "a regression even when the run says PASS. If the change is "
            .. "intentional, update the expected count in the runner.",
            expected, ran))
    end
    H.log("---- SUMMARY ----")
    H.log(string.format("PASSED %d, FAILED %d", passes, #failures))
    for _, f in ipairs(failures) do
        H.log("  FAILURE: " .. f)
    end
    if #failures == 0 then
        H.log("RESULT: PASS")
    else
        H.log("RESULT: FAIL")
    end
    -- Terminate the emulator so callers don't have to wait out their timeout.
    -- (os.exit flushes stdio; verified the RESULT line still reaches the log.)
    os.exit(#failures == 0 and 0 or 1)
end

-- ---------------------------------------------------------------------- input
--
-- Scripted controller input. This replaces ROWE's xdotool-driven manual
-- keypresses (their CLAUDE.md notes >=0.4s holds were needed for the real
-- GUI to register). Here we drive the emulated pad directly, so timing is
-- exact and deterministic in frames — no flakiness, no host focus stealing.

local pending = {}   -- queue of {key=, frames=} steps
local active = nil
local activeUntil = 0

-- Queue a keypress: hold `key` for `frames`, then release and wait `gap`.
function H.press(key, frames, gap)
    table.insert(pending, { key = key, frames = frames or 4, gap = gap or 6 })
end

-- Drop every queued press and release the held one (2026-12-05, Solo battle layer: a long walking route queued before a
-- battle would otherwise keep pressing through it).
function H.clearInput()
    pending = {}
    if active then emu:clearKey(active.key); active = nil end
end

-- Queue a whole sequence: {{KEY.A, 4}, {KEY.DOWN, 2}, ...}
function H.sequence(steps)
    for _, s in ipairs(steps) do
        H.press(s[1] or s.key, s[2] or s.frames, s[3] or s.gap)
    end
end

-- Mash a key every `every` frames from `fromFrame` to `toFrame`. Useful for
-- clicking through dialogue of unknown length (ROWE's tests had the same
-- problem and solved it by holding A repeatedly).
function H.mash(key, fromFrame, toFrame, every)
    every = every or 20
    local held = false
    H.onFrame(function(f)
        if f >= fromFrame and f <= toFrame and (f % every) == 0 then
            if held then emu:clearKey(key) else emu:addKey(key) end
            held = not held
        elseif f == toFrame + 1 and held then
            emu:clearKey(key)
            held = false
        end
    end)
end

local function pumpInput()
    if active then
        if frame >= activeUntil then
            emu:clearKey(active.key)
            activeUntil = frame + active.gap
            active = nil
        end
        return
    end
    if frame < activeUntil then return end  -- inter-press gap
    local step = table.remove(pending, 1)
    if step then
        emu:addKey(step.key)
        active = step
        activeUntil = frame + step.frames
    end
end

-- ------------------------------------------------------------------ breakpoints
--
-- Something ROWE's in-game debug menu could not do at all: halt on an
-- arbitrary ROM address and inspect CPU state. This is the core tool for
-- the Phase 1 routine-mapping work (see docs/ROUTINE_MAP.md).

function H.breakpoint(name, addr, fn)
    emu:setBreakpoint(function()
        local pc = emu:readRegister("pc")
        H.log(string.format("BP %-16s frame=%-5d pc=%s r0=%s r1=%s r2=%s",
            name, frame, H.hex(pc), H.hex(emu:readRegister("r0")),
            H.hex(emu:readRegister("r1")), H.hex(emu:readRegister("r2"))))
        if fn then fn(frame) end
    end, addr)
end

-- ---------------------------------------------------------------------- driver

callbacks:add("frame", function()
    frame = frame + 1
    pumpInput()
    for _, fn in ipairs(frameHooks) do
        fn(frame)
    end
end)

return H
