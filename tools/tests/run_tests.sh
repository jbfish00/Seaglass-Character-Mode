#!/bin/sh
# Seaglass Character Mode automated regression suite.
# Runs the layers that need no human input; see docs/TESTING.md for the full
# matrix (incl. the remaining real-UI activation e2e). Exit 0 = all green.
#
# ⭐ EVERY LAYER DECLARES THE NUMBER OF ASSERTIONS IT MUST RUN, as
# CM_EXPECT_CHECKS in its environment. H.finish() turns both "ran zero
# assertions" and "ran a different number than declared" into RESULT: FAIL, so
# the greps below catch them without further plumbing
# (../game_plans/rowe_parity.md §1; proved by tools/tests/harness_guard_test.sh).
#
# Why this exists: until 2026-08-20 a layer that asserted NOTHING printed
# RESULT: PASS and was counted green here. Layer 2 was exactly that -- it ran
# 200 frames, screenshotted, and checked nothing. If you change a layer's
# assertions, update its number here; a changed tally is a regression until a
# human says otherwise.
set -e
cd "$(dirname "$0")/../.."
ROM="build/seaglass_cm.gba"
MGBA="./tools/mgba_src/build/mgba-headless"
[ -f "$ROM" ] || { echo "build first: python3 tools/inject_character_mode.py"; exit 1; }

# The mugshot renderer moves whenever the sprite art grows into it (it was
# rebased 0x08F42000 -> 0x08F60000 on 2026-07-29). Derive it from the injector
# rather than letting cm_ui_activate.lua carry a literal, the same way
# CM_TRADECHECK_STORE is derived below -- a stale address there fails as
# "mugshot template not located", which reads like a broken renderer rather
# than a moved one.
CM_MUGSHOT_ADDR=$(sed -n 's/^CM_MUGSHOT_ADDR *= *\(0x[0-9A-Fa-f]*\).*/\1/p' \
    tools/inject_character_mode.py | head -1)
[ -n "$CM_MUGSHOT_ADDR" ] || { echo "  FAIL reading CM_MUGSHOT_ADDR from the injector"; exit 1; }
export CM_MUGSHOT_ADDR
echo "  (mugshot renderer @ $CM_MUGSHOT_ADDR)"

echo "=== Layer 3: static artifact verification ==="
python3 tools/tests/verify_artifacts.py

echo
echo "=== Layer 2: boot smoke (patched ROM) ==="
timeout 45 env CM_EXPECT_CHECKS=4 "$MGBA" --script tools/mgba_scripts/boot_test.lua "$ROM" > /tmp/sg_boot.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_boot.log && echo "  PASS boot smoke" \
    || { echo "  FAIL boot smoke (see /tmp/sg_boot.log)"; exit 1; }

echo
echo "=== Layer 4a: catch gate ON (char 1 Red: Zigzagoon is uncatchable) ==="
timeout 100 env CM_EXPECT_CHECKS=1 CM_ON=1 CM_CHAR=1 "$MGBA" --script tools/mgba_scripts/cm_catch_test.lua \
    -t tools/savestates/battle_menu2.ss "$ROM" > /tmp/sg_gate_on.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_gate_on.log && echo "  PASS catch gate ON" \
    || { echo "  FAIL catch gate ON (see /tmp/sg_gate_on.log)"; exit 1; }

echo
echo "=== Layer 4b: catch gate OFF (control: mon caught to party) ==="
timeout 100 env CM_EXPECT_CHECKS=1 CM_ON=0 "$MGBA" --script tools/mgba_scripts/cm_catch_test.lua \
    -t tools/savestates/battle_menu2.ss "$ROM" > /tmp/sg_gate_off.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_gate_off.log && echo "  PASS catch gate OFF" \
    || { echo "  FAIL catch gate OFF (see /tmp/sg_gate_off.log)"; exit 1; }

echo
echo "=== Layer 4c: real-UI activation e2e (type RED at the CODE screen) ==="
timeout 120 env CM_EXPECT_CHECKS=13 CM_CODE=RED CM_EXPECT_CHAR=1 "$MGBA" --script tools/mgba_scripts/cm_ui_activate.lua \
    -t tools/savestates/naming_open.ss "$ROM" > /tmp/sg_ui_red.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_ui_red.log && echo "  PASS activation (RED -> char 1 + starter)" \
    || { echo "  FAIL activation RED (see /tmp/sg_ui_red.log)"; exit 1; }

echo
echo "=== Layer 4d: activation discrimination (MISTY -> char 10) ==="
timeout 120 env CM_EXPECT_CHECKS=13 CM_CODE=MISTY CM_EXPECT_CHAR=10 "$MGBA" --script tools/mgba_scripts/cm_ui_activate.lua \
    -t tools/savestates/naming_open.ss "$ROM" > /tmp/sg_ui_misty.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_ui_misty.log && echo "  PASS activation (MISTY -> char 10 + starter)" \
    || { echo "  FAIL activation MISTY (see /tmp/sg_ui_misty.log)"; exit 1; }

echo
echo "=== Layer 4e: invalid code rejected (ZZZ -> no activation) ==="
timeout 120 env CM_EXPECT_CHECKS=4 CM_CODE=ZZZ CM_EXPECT=reject "$MGBA" --script tools/mgba_scripts/cm_ui_activate.lua \
    -t tools/savestates/naming_open.ss "$ROM" > /tmp/sg_ui_zzz.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_ui_zzz.log && echo "  PASS invalid code rejected" \
    || { echo "  FAIL invalid-code reject (see /tmp/sg_ui_zzz.log)"; exit 1; }

echo
# The threshold's live proof. Layer 4e shows an UNKNOWN code is refused; this
# shows a REAL character's code is refused because they are under the threshold.
# Without it, "hidden" is only ever asserted against bytes in the ROM, never
# against the running matcher -- and a gate that poisoned nobody would still
# pass every static check that reads the same table it was written from.
# Clay is deliberately chosen: he is under the threshold on the current data AND
# would stay under it if the sibling additions overlay were ported, so this layer
# does not silently become a no-op the next time the rosters move.
echo "=== Layer 4e2: hidden character refused (CLAY is under the threshold) ==="
timeout 120 env CM_EXPECT_CHECKS=4 CM_CODE=CLAY CM_EXPECT=reject "$MGBA" --script tools/mgba_scripts/cm_ui_activate.lua \
    -t tools/savestates/naming_open.ss "$ROM" > /tmp/sg_ui_hidden.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_ui_hidden.log && echo "  PASS hidden character refused (CLAY)" \
    || { echo "  FAIL hidden character NOT refused (see /tmp/sg_ui_hidden.log)"; exit 1; }

echo
echo "=== Layer 4f: deactivation (CMDBGOFF clears preset CM char 10) ==="
timeout 120 env CM_EXPECT_CHECKS=4 CM_CODE=CMDBGOFF CM_EXPECT=off CM_PRESET_CHAR=10 "$MGBA" --script tools/mgba_scripts/cm_ui_activate.lua \
    -t tools/savestates/naming_open.ss "$ROM" > /tmp/sg_ui_off.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_ui_off.log && echo "  PASS deactivation (CMDBGOFF)" \
    || { echo "  FAIL deactivation (see /tmp/sg_ui_off.log)"; exit 1; }

echo
echo "=== Layer 4g: in-situ trade gate (idx2 SEASOR/Horsea, real overlay wrapper) ==="
python3 tools/tests/build_trade_testrom.py 2 > /tmp/sg_trade_build.log 2>&1 \
    || { echo "  FAIL building trade test ROM (see /tmp/sg_trade_build.log)"; exit 1; }
TRADEROM=build/seaglass_cm_tradetest.gba
# CM_TradeCheck's VAR_RESULT store moves with every shim rebuild -- derive it.
CM_TRADECHECK_STORE=$(python3 tools/tests/find_shim_store.py) || {
    echo "  FAIL locating CM_TradeCheck's store instruction"; exit 1; }
export CM_TRADECHECK_STORE
echo "  (CM_TradeCheck store @ $CM_TRADECHECK_STORE)"
trade_case() {  # name  CM_ON  CM_CHAR  EXPECT  EXPECTED_CHECKS
    log=/tmp/sg_trade_$1.log
    timeout 150 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=$5 CM_ON=$2 CM_CHAR=$3 EXPECT=$4 "$MGBA" \
        --script tools/mgba_scripts/cm_trade_test.lua \
        -t tools/savestates/mart_inside.ss "$TRADEROM" > "$log" 2>&1 || true
    grep -q "HARNESS RESULT: PASS" "$log" && echo "  PASS trade $1" \
        || { echo "  FAIL trade $1 (see $log)"; grep -a "HARNESS.*FAIL" "$log"; exit 1; }
}
trade_case RED   1 1  0 3  # Horsea OFF Red's roster   -> refuse
trade_case MISTY 1 10 1 2  # Horsea ON  Misty's roster -> allow (discrimination)
trade_case CTRL  0 1  1 2  # CM off                    -> allow (control)

echo
# The LIVE egg-hatch e2e (../game_plans/rowe_parity.md §13.21 item 1). The hatch
# hook shipped 2026-09-04 verified statically (five checks in verify_artifacts,
# negative-tested 6/6) and by every pre-existing live layer -- but until this
# layer no hatch had ever been WALKED in an emulator here, so "the hatch calls
# the sweep" rested entirely on reading bytes.
#
# tools/tests/build_egg_testrom.py repoints the mart clipboard at
#   giveegg 116 ; setvar 0x8004,1 ; goto EventScript_EggHatch
# and everything from the goto onward is SHIPPED bytes. The egg is built by the
# ROM's own giveegg rather than synthesised from Lua, precisely because this
# repo has already been burned trusting the donor tree about this very script.
#
# Three positive runs plus a negative control, and the control is the point:
# with the splice reverted the same run must FAIL, or the layer is only ever
# testing that the sweep works when something calls it.
echo "=== Layer 4r: live relearner egg moves (QoL 2026-10-17; real ChooseMonForMoveRelearner -> VAR_0x8005) ==="
python3 tools/tests/build_relearn_testrom.py > /tmp/sg_rel_build.log 2>&1 \
    && python3 tools/tests/build_relearn_testrom.py --control >> /tmp/sg_rel_build.log 2>&1 \
    && python3 tools/tests/build_relearn_testrom.py --anylevel-control >> /tmp/sg_rel_build.log 2>&1 \
    || { echo "  FAIL building relearner test ROMs (see /tmp/sg_rel_build.log)"; exit 1; }
rel_case() {  # tag WANT
    log=/tmp/sg_rel_$1.log
    timeout 300 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=2 TAG=$1 WANT=$2 "$MGBA" \
        --script tools/mgba_scripts/cm_relearn_test.lua -t tools/savestates/mart_inside.ss build/seaglass_cm_$1.gba > "$log" 2>&1 || true
    grep -q "HARNESS RESULT: PASS" "$log" && echo "  PASS relearner $1 ($(grep -ao 'RELEARN count=[0-9]*' "$log" | tail -1))" \
        || { echo "  FAIL relearner $1 (see $log)"; grep -a "HARNESS.*FAIL" "$log"; exit 1; }
}
rel_case reltest     pos    # shipped hook: the lead's egg moves are relearnable
rel_case reltest_ctl zero   # CM_NO_EGGRELEARN: the vanilla count
SHIP=$(grep -ao 'RELEARN count=[0-9]*' /tmp/sg_rel_reltest.log | tail -1 | cut -d= -f2)
rel_case reltest_lv "less:$SHIP"   # QoL A2 control CM_NO_ANYLEVEL: egg moves only, fewer than the any-level list
echo

echo "=== Layer 4h: live egg hatch (giveegg 116 -> real hatch -> shipped sweep) ==="
python3 tools/tests/build_egg_testrom.py 116 1 > /tmp/sg_egg_build.log 2>&1 \
    || { echo "  FAIL building egg test ROM (see /tmp/sg_egg_build.log)"; exit 1; }
python3 tools/tests/build_egg_testrom.py 116 1 --no-hook >> /tmp/sg_egg_build.log 2>&1 \
    || { echo "  FAIL building egg negative-control ROM (see /tmp/sg_egg_build.log)"; exit 1; }
# CM_SweepPartyToPCNative moves on every shim rebuild; a stale literal here would
# report "the tail never reached the sweep" on a ROM where it plainly did.
CM_SWEEP_ADDR=$(arm-none-eabi-nm build/cm.elf \
    | awk '/ T CM_SweepPartyToPCNative$/{printf "0x%s\n", toupper($1)}')
[ -n "$CM_SWEEP_ADDR" ] || { echo "  FAIL locating CM_SweepPartyToPCNative in build/cm.elf"; exit 1; }
export CM_SWEEP_ADDR
echo "  (sweep @ $CM_SWEEP_ADDR)"
egg_case() {  # name  CM_ON  CM_CHAR  EXPECT  ROM
    log=/tmp/sg_egg_$1.log
    timeout 260 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=5 CM_ON=$2 CM_CHAR=$3 \
        EXPECT=$4 "$MGBA" --script tools/mgba_scripts/cm_egg_hatch_test.lua \
        -t tools/savestates/mart_inside.ss "$5" > "$log" 2>&1 || true
    grep -q "HARNESS RESULT: PASS" "$log" && echo "  PASS egg hatch $1" \
        || { echo "  FAIL egg hatch $1 (see $log)"; grep -a "HARNESS.*FAIL" "$log"; exit 1; }
}
EGGROM=build/seaglass_cm_eggtest.gba
egg_case RED   1 1  box   "$EGGROM"   # Horsea OFF Red's roster    -> boxed
egg_case MISTY 1 10 party "$EGGROM"   # Horsea ON  Misty's roster  -> kept
egg_case CTRL  0 1  party "$EGGROM"   # CM off                     -> kept
# ⭐ The negative control. No CM_EXPECT_CHECKS: the run must die on the missing
# sweep, not on a tally mismatch, or a future harness change could keep this
# "failing" for the wrong reason and the layer would stop discriminating.
timeout 260 env MGBA_HEADLESS_DEBUGGER=1 CM_ON=1 CM_CHAR=1 EXPECT=box "$MGBA" \
    --script tools/mgba_scripts/cm_egg_hatch_test.lua \
    -t tools/savestates/mart_inside.ss build/seaglass_cm_eggtest_nohook.gba \
    > /tmp/sg_egg_nohook.log 2>&1 || true
grep -q "HARNESS RESULT: FAIL" /tmp/sg_egg_nohook.log \
    && grep -q "reached the sweep (timeout)" /tmp/sg_egg_nohook.log \
    && echo "  PASS egg hatch NEGATIVE CONTROL (hook absent -> layer fails)" \
    || { echo "  FAIL negative control did not fail, or failed for another reason (see /tmp/sg_egg_nohook.log)"; exit 1; }

echo
# The LIVE PC-exit e2e (../game_plans/rowe_parity.md §13.31 item 2). The PC-exit
# hook shipped in four games on STATIC evidence alone -- no port had ever closed
# a PC in an emulator and watched the sweep run. §13.20 is why that matters:
# four live layers in three repos were found dead behind a green static suite.
#
# tools/tests/build_pc_testrom.py repoints the mart clipboard at
#   giveegg 116 ; goto 0x0830E1E1
# and everything from the goto onward is SHIPPED bytes: the overlay, the
# replayed special 0x3F + waitstate that opens the storage system, and the
# callnative into the sweep that runs when it closes.
#
# ⚠️ THE EGG IS LOAD-BEARING. The savestate party holds ONE mon and the sweep
# never empties the party, so without a second party member the starter survives
# for EVERY character and all four runs are identical. The egg is exempt AND
# counts as a keeper, which is what puts the starter's fate back on the roster.
#
# ⚠️ AND THE CHARACTERS WERE MEASURED, NOT INFERRED FROM LAYER 4h. The starter
# (Torchic) is off BOTH Red's and Misty's rosters -- 4h's "RED keeps it" is the
# never-empty rule, not a roster decision. Exactly 8 characters allow Torchic
# here; BRENDAN (39) is the offered one used as the discriminating control.
echo "=== Layer 4i: live PC exit (open the real PC -> close it -> shipped sweep) ==="
python3 tools/tests/build_pc_testrom.py 116 > /tmp/sg_pc_build.log 2>&1 \
    || { echo "  FAIL building PC test ROM (see /tmp/sg_pc_build.log)"; exit 1; }
python3 tools/tests/build_pc_testrom.py 116 --no-hook >> /tmp/sg_pc_build.log 2>&1 \
    || { echo "  FAIL building PC negative-control ROM (see /tmp/sg_pc_build.log)"; exit 1; }
# ⭐ The storage system's OWN handler, gSpecials[0x3F], read out of the built
# test ROM. Breakpointing it is what turns "the script ran" into "the PC
# opened" -- a no-op special would release its waitstate at once and the sweep
# would still fire, green, with no PC ever involved. pc_hook.specials_table()
# verifies the table address against the literal ScrCmd_special loads, so a
# wrong table fails here instead of yielding a breakpoint that never fires.
CM_PSS_ADDR=$(python3 -c "
import sys
sys.path.insert(0, 'tools/character_mode')
import pc_hook
print('0x%08X' % pc_hook.special_handler(
    open('build/seaglass_cm_pctest.gba','rb').read()))")
[ -n "$CM_PSS_ADDR" ] || { echo "  FAIL deriving the storage special handler"; exit 1; }
export CM_PSS_ADDR
echo "  (storage special @ $CM_PSS_ADDR)"
pc_case() {  # name  CM_ON  CM_CHAR  EXPECT
    log=/tmp/sg_pc_$1.log
    timeout 300 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=7 CM_ON=$2 CM_CHAR=$3 \
        EXPECT=$4 "$MGBA" --script tools/mgba_scripts/cm_pc_exit_test.lua \
        -t tools/savestates/mart_inside.ss build/seaglass_cm_pctest.gba > "$log" 2>&1 || true
    grep -q "HARNESS RESULT: PASS" "$log" && echo "  PASS PC exit $1" \
        || { echo "  FAIL PC exit $1 (see $log)"; grep -a "HARNESS.*FAIL" "$log"; exit 1; }
}
pc_case MISTY   1 10 box     # Torchic OFF Misty's roster   -> boxed on PC exit
pc_case BRENDAN 1 39 party   # Torchic ON  Brendan's roster -> kept (discrimination)
pc_case CTRL    0 1  party   # CM off                       -> kept (control)
# ⭐ The negative control. No CM_EXPECT_CHECKS: the run must die on the missing
# sweep, not on a tally mismatch, or a future harness change could keep this
# "failing" for the wrong reason and the layer would stop discriminating.
timeout 400 env MGBA_HEADLESS_DEBUGGER=1 CM_ON=1 CM_CHAR=10 EXPECT=box "$MGBA" \
    --script tools/mgba_scripts/cm_pc_exit_test.lua \
    -t tools/savestates/mart_inside.ss build/seaglass_cm_pctest_nohook.gba \
    > /tmp/sg_pc_nohook.log 2>&1 || true
grep -q "HARNESS RESULT: FAIL" /tmp/sg_pc_nohook.log \
    && grep -q "reached the shipped sweep (timeout)" /tmp/sg_pc_nohook.log \
    && echo "  PASS PC exit NEGATIVE CONTROL (hook absent -> layer fails)" \
    || { echo "  FAIL negative control did not fail, or failed for another reason (see /tmp/sg_pc_nohook.log)"; exit 1; }

echo
# The PC SECOND GUARD live (ROWE's IsRemovingLastAllowedPartyMon; src/
# character_mode.c CM_PSSLastMonGuard; verify_artifacts [22]). The fixture is
# built in-game: CM off, the clipboard hatches a real Horsea (party [Torchic,
# Horsea]); then CM on and the clipboard opens the SHIPPED PC script. Deposit
# Torchic. ⭐ With an alive Horsea beside it VANILLA ALLOWS that deposit, so
# only the guard can refuse it -- and only for a character who has Torchic but
# not Horsea. The swap is asserted (Torchic's personality), before the exit
# sweep runs.
echo "=== Layer 4j: live PC second guard (deposit the last on-roster mon) ==="
python3 tools/tests/build_pcguard_testrom.py > /tmp/sg_pcg_build.log 2>&1 \
    || { echo "  FAIL building PC-guard test ROM (see /tmp/sg_pcg_build.log)"; exit 1; }
python3 tools/tests/build_pcguard_testrom.py --no-guard >> /tmp/sg_pcg_build.log 2>&1 \
    || { echo "  FAIL building PC-guard negative-control ROM (see /tmp/sg_pcg_build.log)"; exit 1; }
CM_GUARD_ADDR=$(arm-none-eabi-nm build/cm.elf \
    | awk '/ T CM_PSSLastMonGuard$/{printf "0x%s\n", toupper($1)}')
[ -n "$CM_GUARD_ADDR" ] || { echo "  FAIL locating CM_PSSLastMonGuard in build/cm.elf"; exit 1; }
CM_PSS_ADDR=$(python3 -c "
import sys
sys.path.insert(0, 'tools/character_mode')
import pc_hook
print('0x%08X' % pc_hook.special_handler(
    open('build/seaglass_cm_pcguard.gba','rb').read()))")
export CM_GUARD_ADDR CM_PSS_ADDR
pcg_case() {  # name  CM_CHAR  EXPECT  CHECKS
    log=/tmp/sg_pcg_$1.log
    timeout 300 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=$4 CM_CHAR=$2 \
        EXPECT=$3 "$MGBA" --script tools/mgba_scripts/cm_pc_guard_test.lua \
        -t tools/savestates/mart_inside.ss build/seaglass_cm_pcguard.gba > "$log" 2>&1 || true
    grep -q "HARNESS RESULT: PASS" "$log" && echo "  PASS PC guard $1" \
        || { echo "  FAIL PC guard $1 (see $log)"; grep -a "HARNESS.*FAIL" "$log"; exit 1; }
}
pcg_case BRENDAN 39 refused   5   # Torchic ON, Horsea OFF -> "That's your last POKeMON!"
pcg_case MISTY   10 deposited 4   # Torchic OFF             -> deposited (discrimination)
pcg_case CTRL    0  deposited 4   # CM off                  -> deposited (control)
# ⭐ The negative control: guard sites restored to the base ROM. It must fail on
# the DEPOSIT (Torchic left the party), not on a timeout or a tally.
timeout 300 env MGBA_HEADLESS_DEBUGGER=1 CM_CHAR=39 EXPECT=refused "$MGBA" \
    --script tools/mgba_scripts/cm_pc_guard_test.lua \
    -t tools/savestates/mart_inside.ss build/seaglass_cm_pcguard_noguard.gba \
    > /tmp/sg_pcg_noguard.log 2>&1 || true
grep -q "HARNESS RESULT: FAIL" /tmp/sg_pcg_noguard.log \
    && grep -q "FAIL Torchic (the last on-roster mon) is still in the party" /tmp/sg_pcg_noguard.log \
    && echo "  PASS PC guard NEGATIVE CONTROL (guard absent -> the deposit goes through)" \
    || { echo "  FAIL negative control did not fail, or failed for another reason (see /tmp/sg_pcg_noguard.log)"; exit 1; }

echo
echo "=== Layer 5a: wild-encounter override inert with CM off ==="
timeout 60 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_ON=0 "$MGBA" --script tools/mgba_scripts/cm_wild_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_wild_off.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_wild_off.log && echo "  PASS wild override inert (CM off)" \
    || { echo "  FAIL wild override inert (see /tmp/sg_wild_off.log)"; exit 1; }

echo
echo "=== Layer 5b: wild-encounter stage-fit (forced high level -> evolved stage, char 1 Red) ==="
python3 tools/tests/verify_wild_override.py > /tmp/sg_wild_stage.log 2>&1
grep -q "RESULT: PASS" /tmp/sg_wild_stage.log && echo "  PASS wild stage-fit + rate + legendary exclusion" \
    || { echo "  FAIL wild stage-fit (see /tmp/sg_wild_stage.log)"; cat /tmp/sg_wild_stage.log; exit 1; }

echo
# Layer 5b proves the pool is read correctly for char 1 -- and char 1 CANNOT
# fail: its record starts at byte 0, so it reads correctly under any stride.
# This second run is the one that actually exercises the (charId-1)*STRIDE
# arithmetic. Glacia is one of only 13 characters whose pool is disjoint from
# what the shipped 104-stride bug read, so a misaligned slice shows up as a
# species that is simply not hers. See verify_wild_override.py's CHAR_ID note.
echo "=== Layer 5b2: wild-encounter pool indexing (char 45 Glacia -- NON-first character) ==="
CM_WILD_CHAR=45 python3 tools/tests/verify_wild_override.py > /tmp/sg_wild_stage45.log 2>&1
grep -q "RESULT: PASS" /tmp/sg_wild_stage45.log && echo "  PASS wild pool indexing (char 45 reads its OWN pool)" \
    || { echo "  FAIL wild pool indexing char 45 (see /tmp/sg_wild_stage45.log)"; cat /tmp/sg_wild_stage45.log; exit 1; }

echo
# The POSITIVE assertion the legendary spec demands. Every other wild assertion
# here is "no legendary appeared", which a completely dead feature satisfies just
# as well as a correct one. This proves the roll fires, at 1%, and -- the trap
# unique to Seaglass, which derives both decisions from one wildSeed() -- that a
# legendary hit is NOT nested inside the ordinary 10% override.
echo "=== Layer 5d: 1% legendary roll fires, at rate, independently (exhaustive) ==="
python3 tools/tests/verify_legendary_roll.py > /tmp/sg_legendary.log 2>&1
grep -q "RESULT: PASS" /tmp/sg_legendary.log && echo "  PASS legendary roll fires + rate + independence" \
    || { echo "  FAIL legendary roll (see /tmp/sg_legendary.log)"; cat /tmp/sg_legendary.log; exit 1; }

echo
# Layer 5d proves the arithmetic offline. These two prove the SHIPPED SHIM does
# it, in the running ROM. They are a differential pair on one forced roll --
# identical inputs, differing only in the caught flag -- because either half
# alone is the weak assertion the spec warns about.
# 🔴 2026-08-20: these two layers were DEAD from the day they were written.
# They set breakpoints on the wild trampoline, and mGBA's headless build only
# honours setBreakpoint when MGBA_HEADLESS_DEBUGGER=1 is in the environment --
# which every other breakpoint-using layer here sets and these two did not.
# Their breakpoints never fired, so "the encounter happened" was false and the
# shim was never observed. 5e2 then reported PASS on
# "already-caught legendary NOT offered (got nil)" -- nil because NOTHING
# RAN. That is exactly the weak assertion legendary_encounters.md warns about:
# a suppression check that a completely dead feature also satisfies. With the
# variable set, the pair is a real differential: uncaught -> 145 (Zapdos),
# already-caught -> 172 (an ordinary roster mon).
echo "=== Layer 5e: legendary OFFERED when uncaught (char 3 Blue -> Zapdos, live) ==="
timeout 200 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=3 EXPECT_SPECIES=145 "$MGBA" --script tools/mgba_scripts/cm_legendary_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_leg_on.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_leg_on.log && echo "  PASS legendary offered when uncaught" \
    || { echo "  FAIL legendary not offered (see /tmp/sg_leg_on.log)"; exit 1; }

echo
echo "=== Layer 5e2: same roll, already caught -> legendary WITHHELD ==="
timeout 200 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=3 EXPECT_SPECIES=145 CM_EXPECT=caught "$MGBA" --script tools/mgba_scripts/cm_legendary_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_leg_off.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_leg_off.log && echo "  PASS caught legendary withheld" \
    || { echo "  FAIL caught legendary still offered (see /tmp/sg_leg_off.log)"; exit 1; }

echo
# The encounter marker (../game_plans/rowe_parity.md §3). All three runs force
# the rolled species at the wild trampoline so the marker's precondition is
# deterministic rather than waiting on a 10% override.
#
# 6b is the control that matters, and it is a DIFFERENT CHARACTER, not merely
# "mode off": a shim that ignored charId and always returned the first
# character's string would pass 6a and 6c and only fail here. This repo has
# been bitten by exactly that before -- its wild-pool test could not see a
# broken stride because it only ever ran character 1.
echo "=== Layer 6a: encounter marker names the character (char 1 Red) ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=1 \
    CM_FORCE_SPECIES=1 CM_EXPECT_NAME=RED "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_marker_red.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_red.log && echo "  PASS marker names RED" \
    || { echo "  FAIL marker (see /tmp/sg_marker_red.log)"; exit 1; }

echo
echo "=== Layer 6b: marker indexes by character (char 10 Misty, NOT Red) ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=10 \
    CM_FORCE_SPECIES=116 CM_EXPECT_NAME=MISTY "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_marker_misty.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_misty.log && echo "  PASS marker names MISTY" \
    || { echo "  FAIL marker indexing (see /tmp/sg_marker_misty.log)"; exit 1; }

echo
echo "=== Layer 6c: marker inert with CM off (vanilla intro) ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_ON=0 \
    CM_FORCE_SPECIES=1 CM_EXPECT_NAME= "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_marker_off.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_off.log && echo "  PASS marker inert with CM off" \
    || { echo "  FAIL marker inert (see /tmp/sg_marker_off.log)"; exit 1; }

echo
# QoL B9 (2026-11-08): an off-roster mon's intro says "It is not on your roster."
# 6d is the positive; 6e runs the CM_NO_OFFROSTER build (made here, then the
# shipping build is restored) and must show the vanilla line; 6f asks that same
# control ROM for the off-roster line and must FAIL.
echo "=== Layer 6d: off-roster intro line (char 1 Red, Sandshrew 27) ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=1 \
    CM_FORCE_SPECIES=27 CM_EXPECT_NAME=OFFROSTER "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$ROM" > /tmp/sg_marker_offroster.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_offroster.log && echo "  PASS off-roster mon: 'It is not on your roster.'" \
    || { echo "  FAIL off-roster line (see /tmp/sg_marker_offroster.log)"; exit 1; }
SG_NOOFF=build/seaglass_cm_nooffroster.gba
cp "$ROM" /tmp/sg_rom_keep.gba
CM_NO_OFFROSTER=1 python3 tools/inject_character_mode.py >/dev/null 2>&1 \
    || { echo "  FAIL CM_NO_OFFROSTER build"; exit 1; }
cp build/seaglass_cm.gba "$SG_NOOFF"
python3 tools/inject_character_mode.py >/dev/null 2>&1 || { echo "  FAIL shipping rebuild"; exit 1; }
cmp -s /tmp/sg_rom_keep.gba "$ROM" || { echo "  FAIL the shipping rebuild differs from the ROM under test"; exit 1; }
echo "=== Layer 6e: CM_NO_OFFROSTER control: vanilla line for the same mon ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=1 \
    CM_FORCE_SPECIES=27 CM_EXPECT_NAME= "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$SG_NOOFF" > /tmp/sg_marker_nooff.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_nooff.log && echo "  PASS control shows the vanilla line" \
    || { echo "  FAIL control (see /tmp/sg_marker_nooff.log)"; exit 1; }
echo "=== Layer 6f: NEGATIVE CONTROL: the control ROM asked for the off-roster line ==="
timeout 250 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 CM_CHAR=1 \
    CM_FORCE_SPECIES=27 CM_EXPECT_NAME=OFFROSTER "$MGBA" \
    --script tools/mgba_scripts/cm_marker_test.lua \
    -t tools/savestates/at_8_8.ss "$SG_NOOFF" > /tmp/sg_marker_nooffneg.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_marker_nooffneg.log \
    && { echo "  FAIL NEGATIVE CONTROL: CM_NO_OFFROSTER passed 'OFFROSTER'"; exit 1; } \
    || echo "  PASS negative control fails as it must"

echo
echo "=== Layer 5c: wild-encounter choke-point proof (BL 0x0822BF36 is the sole land-path caller) ==="
# Proves, on a REACHABLE land encounter, that the exact BL we retarget is
# executed and is the ONLY caller of CreateMonWithIVs for the wild mon --
# so the surf/rock-smash/fishing coverage rests on "same proven choke point"
# (+ the ROM-wide single-caller BL-scan in verify_artifacts.py), not static
# analysis alone. See docs/ROUTINE_MAP.md's wild-encounter coverage note.
timeout 60 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=4 "$MGBA" --script tools/mgba_scripts/prove_wild_chokepoint.lua \
    -t tools/savestates/at_8_8.ss "rom/seaglass v3.0.gba" > /tmp/sg_wild_choke.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_wild_choke.log && echo "  PASS choke point empirically proven (land path)" \
    || { echo "  FAIL choke-point proof (see /tmp/sg_wild_choke.log)"; grep -a "HARNESS" /tmp/sg_wild_choke.log; exit 1; }

echo
echo "=== Layer 7a: roster display -- the RELOCATED dynmultichoice callback table is the one read ==="
# inject_character_mode.py moves sDynamicListMenuEventCollections to
# DYN_EVENT_TABLE_ADDR and repoints its 3 literals (verify_artifacts [20] pins
# the bytes). This proves the ENGINE reads it: a test-only ROM opens a
# dynmultichoice from the clipboard, and all four table loads must return the
# new address. Set 1 is the ROM's own item-icon set (its callbacks must run);
# set 2 is the reserved slot, still NULL (none may run, and the menu must still
# open and close). Against the un-relocated build every load reports 0x0895CC34.
DYN_EVENT_TABLE_ADDR=$(sed -n 's/^DYN_EVENT_TABLE_ADDR *= *\(0x[0-9A-Fa-f]*\).*/\1/p' \
    tools/inject_character_mode.py | head -1)
[ -n "$DYN_EVENT_TABLE_ADDR" ] || { echo "  FAIL reading DYN_EVENT_TABLE_ADDR from the injector"; exit 1; }
export DYN_EVENT_TABLE_ADDR
for set in 1 2; do
    python3 tools/tests/build_dynmenu_testrom.py $set > /tmp/sg_dyn_build.log 2>&1 \
        || { echo "  FAIL building dynmenu test ROM (see /tmp/sg_dyn_build.log)"; exit 1; }
    timeout 150 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=7 CB_SET=$set "$MGBA" \
        --script tools/mgba_scripts/cm_dynmenu_table_test.lua \
        -t tools/savestates/mart_inside.ss build/seaglass_cm_dyntest.gba > /tmp/sg_dyn_set$set.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_dyn_set$set.log && echo "  PASS callback table live, set $set" \
        || { echo "  FAIL callback table, set $set (see /tmp/sg_dyn_set$set.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_dyn_set$set.log; exit 1; }
done

echo
echo "=== Layer 7b: roster display -- the mon-icon path (party menu, Torchic) ==="
timeout 90 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=7 "$MGBA" \
    --script tools/mgba_scripts/mon_icon_path_probe.lua \
    -t tools/savestates/route101_party.ss "$ROM" > /tmp/sg_mon_icon.log 2>&1 || true
grep -q "HARNESS RESULT: PASS" /tmp/sg_mon_icon.log && echo "  PASS mon icon = gSpeciesInfo+120, palette +134" \
    || { echo "  FAIL mon-icon path (see /tmp/sg_mon_icon.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_mon_icon.log; exit 1; }

echo
echo "=== Layer 7c: roster display -- the clipboard's roster menu, live (shipped build) ==="
# CM on as Misty (char 10 -- discriminating, not #1): View roster pushes her
# family roots in order, set 2 draws the first root's icon, one DOWN hands the
# callback the SECOND root's species, B tears it all down. "Character code"
# reaches the unchanged activation path; with CM off the clipboard behaves as
# before. Rows are derived from characters_manifest.json, never from the blob.
eval "$(python3 tools/tests/roster_menu_env.py 10)" \
    || { echo "  FAIL deriving the roster test environment"; exit 1; }
roster_case() {  # mode expected_checks
    timeout 150 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=$2 MODE=$1 CM_CHAR=10 "$MGBA" \
        --script tools/mgba_scripts/cm_roster_menu_test.lua \
        -t tools/savestates/mart_inside.ss "$ROM" > /tmp/sg_roster_$1.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_roster_$1.log && echo "  PASS roster menu, mode $1" \
        || { echo "  FAIL roster menu, mode $1 (see /tmp/sg_roster_$1.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_roster_$1.log; exit 1; }
}
roster_case roster 10
roster_case code 3
roster_case off 3

echo
echo "=== Layer 8: overworld sprite follows the character (2026-10-03) ==="
# Real code entry, then VRAM/palette against the source art, walk and run in all
# four directions outside the mart; Seaglass's own May; CM off; and a copy with
# the GetObjectEventGraphicsInfo trampoline removed, which must FAIL.
bash tools/tests/run_ow_sprite_test.sh || { echo "  FAIL overworld sprite layer"; exit 1; }

echo
echo "=== Layer 9b: the battle back sprite is the character (draw, throw, Safari, + no-hook controls) ==="
bash tools/tests/run_back_pic_test.sh || { echo "  FAIL battle back sprite layer"; exit 1; }

echo
echo "=== Layer 9c: the front picture is the character (trainer card, Hall of Fame, Elite Four transition, call sites, + no-hook controls) ==="
bash tools/tests/run_front_pic_test.sh || { echo "  FAIL front picture layer"; exit 1; }

# --- 2026-12-26: the credits' cyclist, the Frontier Pass's head, the cable car
bash tools/tests/run_rare_screen_test.sh || { echo "  FAIL rare screens"; exit 1; }

echo
echo "=== Layer 9: reusable TMs (2026-10-09) ==="
# Teach TM06 through the real bag UI. The built ROM keeps it; the BASE ROM must
# consume it (the control that proves the driver really taught).
tm_case() {
    timeout 120 env CM_EXPECT_CHECKS=2 EXPECT=$2 "$MGBA" --script tools/mgba_scripts/cm_tm_reuse_test.lua \
        -t tools/savestates/have_starter.ss "$1" > /tmp/sg_tm_$2.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_tm_$2.log && echo "  PASS TM reuse ($2)" \
        || { echo "  FAIL TM reuse ($2) (see /tmp/sg_tm_$2.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_tm_$2.log; exit 1; }
}
tm_case "$ROM" keep
tm_case "rom/seaglass v3.0.gba" consumed
python3 tools/tests/reusable_tm_negative_test.py || { echo "  FAIL reusable TM negative test"; exit 1; }

echo
echo "=== Layer 10: 100% catch for on-roster species (2026-10-09) ==="
# Wild Zigzagoon at FULL HP, one Poke Ball. Norman (51) has it on his roster,
# Red (1) does not: his ball is refused. The odds are read at the bhi after the
# hooked compare. A copy of the ROM with the compare restored must FAIL "sure".
sure_case() {   # name rom cm char seed expect
    timeout 150 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=2 CM_ON=$3 CM_CHAR=$4 SEED=$5 EXPECT=$6 \
        "$MGBA" --script tools/mgba_scripts/cm_sure_catch_test.lua \
        -t tools/savestates/battle_menu2.ss "$2" > /tmp/sg_sure_$1.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_sure_$1.log
}
for seed in 1 2 3 4; do
    sure_case on$seed "$ROM" 1 51 $seed sure && echo "  PASS on-roster caught at full HP (seed $seed)" \
        || { echo "  FAIL on-roster sure catch, seed $seed (see /tmp/sg_sure_on$seed.log)"; exit 1; }
done
sure_case offroster "$ROM" 1 1 1 dodged && echo "  PASS off-roster (Red): the ball is refused, uncatchable" \
    || { echo "  FAIL off-roster refusal (see /tmp/sg_sure_offroster.log)"; exit 1; }
sure_case cmoff "$ROM" 0 51 2 miss && echo "  PASS CM off: vanilla odds, seed 2 breaks out" \
    || { echo "  FAIL CM off control (see /tmp/sg_sure_cmoff.log)"; exit 1; }
python3 - "$ROM" /tmp/sg_nosure.gba <<'PY'
import sys
d = bytearray(open(sys.argv[1], "rb").read())
d[0x0A6284:0x0A6288] = bytes.fromhex("4b46fe2b")   # the base ROM's mov r3,r9 ; cmp r3,#254
open(sys.argv[2], "wb").write(d)
PY
sure_case nohook /tmp/sg_nosure.gba 1 51 2 sure && { echo "  FAIL negative control: the no-hook ROM passed 'sure'"; exit 1; } \
    || echo "  PASS negative control: the no-hook ROM fails 'sure' (want FAIL)"
python3 tools/tests/sure_catch_negative_test.py || { echo "  FAIL sure-catch negative test"; exit 1; }

echo
echo "=== Layer 11: Exp. Share + battle animations off for every new game, CM on or off (2026-10-24/28) ==="
# Cold boot, no save, A-mash the real intro to the truck with Character Mode never
# on: flag 0x20 + item 461 must be granted by NewGameInitData's hooked last call.
# The control is the same ROM with only that BL restored: it must grant nothing.
python3 - "$ROM" /tmp/sg_nonewgame.gba <<'PY'
import sys
d = bytearray(open(sys.argv[1], "rb").read())
off = 0x080E83A8 - (0x08176F50 + 4)            # the base ROM's bl ResetContestLinkResults
d[0x176F50:0x176F54] = ((0xF000 | ((off >> 12) & 0x7FF)).to_bytes(2, "little")
                        + (0xF800 | ((off >> 1) & 0x7FF)).to_bytes(2, "little"))
open(sys.argv[2], "wb").write(d)
PY
ng_case() {   # name rom expect
    timeout 300 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=$([ $3 = granted ] && echo 10 || echo 9) EXPECT=$3 SHOT=/tmp/sg_ng_$1.png \
        "$MGBA" --script tools/mgba_scripts/cm_newgame_expshare_test.lua "$2" > /tmp/sg_ng_$1.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_ng_$1.log
}
ng_case granted "$ROM" granted && echo "  PASS new game, CM off: Exp. Share granted (flag 0x20 + item 461), battle animations off" \
    || { echo "  FAIL new-game Exp. Share (see /tmp/sg_ng_granted.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_ng_granted.log; exit 1; }
ng_case nohook /tmp/sg_nonewgame.gba none && echo "  PASS negative control: the BL-restored ROM grants nothing" \
    || { echo "  FAIL negative control (see /tmp/sg_ng_nohook.log)"; grep -a "HARNESS.*FAIL" /tmp/sg_ng_nohook.log; exit 1; }
ng_case nohook_as_granted /tmp/sg_nonewgame.gba granted && { echo "  FAIL negative control: the BL-restored ROM passed 'granted'"; exit 1; } \
    || echo "  PASS negative control: the BL-restored ROM fails 'granted' (want FAIL)"
python3 tools/tests/newgame_exp_share_negative_test.py || { echo "  FAIL new-game Exp. Share negative test"; exit 1; }

echo "=== Layer 12: instant HP bar (QoL A3, 2026-10-28): a full-HP foe KO'd by Scratch, frames per bar update ==="
CM_NO_INSTANTHP=1 python3 tools/inject_character_mode.py > /tmp/sg_hp_ctl_build.log 2>&1 \
    && python3 tools/inject_character_mode.py > /tmp/sg_hp_build.log 2>&1 || { echo "  FAIL instant HP builds"; exit 1; }
hp_case() {  # rom WANT_INSTANT
    timeout 200 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=2 WANT_INSTANT=$2 "$MGBA" -t tools/savestates/battle_menu2.ss \
        --script tools/mgba_scripts/cm_instant_hp_test.lua "$1" > /tmp/sg_hp_$(basename $1 .gba)_$2.log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_hp_$(basename $1 .gba)_$2.log
}
hp_case "$ROM" 1 && echo "  PASS shipped: the HP bar snaps" || { echo "  FAIL instant HP bar"; exit 1; }
hp_case build/seaglass_cm_nohp.gba 0 && echo "  PASS CM_NO_INSTANTHP: the HP bar animates (control)" || { echo "  FAIL HP control"; exit 1; }
hp_case build/seaglass_cm_nohp.gba 1 && { echo "  FAIL negative control: CM_NO_INSTANTHP passed 'instant'"; exit 1; } \
    || echo "  PASS negative control: CM_NO_INSTANTHP fails 'instant' (want FAIL)"
# 2026-11-14 (user: bars low and red at battle start): a low-max-HP foe that survives has its bar drawn at
# floor(hp*48/max) on the shipped ROM and on CM_NO_INSTANTHP; the 10-28 patch (CM_OLD_HPBAR) draws it short
CM_OLD_HPBAR=1 python3 tools/inject_character_mode.py > /tmp/sg_hp_old_build.log 2>&1 || { echo "  FAIL old HP-bar build"; exit 1; }
drawn_case() {  # rom WANT_DRAWN
    timeout 200 env MGBA_HEADLESS_DEBUGGER=1 CM_EXPECT_CHECKS=3 WANT_INSTANT=1 WANT_DRAWN=$2 "$MGBA" -t tools/savestates/battle_menu2.ss \
        --script tools/mgba_scripts/cm_instant_hp_test.lua "$1" > /tmp/sg_hpdrawn_$(basename $1 .gba).log 2>&1 || true
    grep -q "HARNESS RESULT: PASS" /tmp/sg_hpdrawn_$(basename $1 .gba).log
}
drawn_case "$ROM" 1 && echo "  PASS shipped: a low-max-HP bar is drawn at its HP" || { echo "  FAIL drawn bar (see /tmp/sg_hpdrawn_seaglass_cm.log)"; exit 1; }
drawn_case build/seaglass_cm_oldhp.gba 0 && echo "  PASS CM_OLD_HPBAR: the 10-28 patch draws it short (control)" || { echo "  FAIL old-patch control"; exit 1; }
drawn_case build/seaglass_cm_nohp.gba 1 && echo "  PASS CM_NO_INSTANTHP: vanilla draws it at its HP" || { echo "  FAIL vanilla drawn bar"; exit 1; }

echo "=== Layer 13: EXP rate (QoL, user 2026-10-29): START > EXP RATE, Cmd_getexp scales the award, every save ==="
# The Exp. Share battle (CM off) at every rate gives x1 * N / 2 to the battler and the bench mon (pinned below); the
# CM_NO_EXPRATE control ignores the rate, so asked for x2 it must FAIL, and its shim fails verify_artifacts'
# compiled-code check. START > EXP RATE: three chooser cases, and the same ROM with the input handler's original bytes
# back (it fades to black first) must FAIL the "opened over the field" check.
CM_NO_EXPRATE=1 python3 tools/inject_character_mode.py > /tmp/sg_er_ctl_build.log 2>&1 || { echo "  FAIL EXP rate control build"; exit 1; }
python3 tools/tests/verify_artifacts.py 2>&1 | grep -aq "FAIL compiled CM_ApplyExpMultipliers" \
    && echo "  PASS verify_artifacts' compiled-code check FAILS on the CM_NO_EXPRATE shim" \
    || { echo "  FAIL the compiled-code check did not fail on the control shim"; exit 1; }
python3 tools/inject_character_mode.py > /tmp/sg_er_build.log 2>&1 || { echo "  FAIL EXP rate build"; exit 1; }
for c in "seaglass_cm 0 25 12 PASS" "seaglass_cm 1 37 18 PASS" "seaglass_cm 2 50 24 PASS" "seaglass_cm 3 75 36 PASS" \
         "seaglass_cm 4 12 6 PASS" "seaglass_cm_noexprate 2 50 24 FAIL" "seaglass_cm_noexprate 2 25 12 PASS"; do
    set -- $c
    timeout 200 env RATE=$2 WANT0=$3 WANT1=$4 CM_EXPECT_CHECKS=4 "$MGBA" -t tools/savestates/battle_menu2.ss \
        --script tools/mgba_scripts/cm_exp_rate_test.lua build/$1.gba > /tmp/sg_er_$1_$2_$3.log 2>&1 || true
    grep -aq "HARNESS RESULT: $5" /tmp/sg_er_$1_$2_$3.log \
        && echo "  PASS $1 rate $2 -> +$3 / +$4 is $5 ($(grep -ao 'battler +[0-9]*, bench +[0-9]*' /tmp/sg_er_$1_$2_$3.log | tail -1))" \
        || { echo "  FAIL $1 rate $2 want +$3 / +$4 $5 (see /tmp/sg_er_$1_$2_$3.log)"; exit 1; }
done
python3 - <<'PY'
d = bytearray(open("build/seaglass_cm.gba", "rb").read())
o = 0x20002A
d[o:o + 58] = bytes.fromhex("264bcb1a5a1e9341254a8a1a501e82411a40234bcb1a581e83411340224a8a1a501e8241"
                            "1a42c0d0204b9942bdd00120002138f708fd0020cae7")
open("/tmp/sg_erfade.gba", "wb").write(d)
PY
for c in "build/seaglass_cm.gba DDA 2 PASS" "build/seaglass_cm.gba UA 4 PASS" "build/seaglass_cm.gba B 0 PASS" \
         "/tmp/sg_erfade.gba DDA 2 FAIL"; do
    set -- $c
    timeout 100 env KEYS=$2 WANT=$3 CM_EXPECT_CHECKS=4 "$MGBA" -t tools/savestates/route101_party.ss \
        --script tools/mgba_scripts/cm_exp_rate_ui_test.lua "$1" > /tmp/sg_erui_$(basename $1 .gba)_$2.log 2>&1 || true
    grep -aq "HARNESS RESULT: $4" /tmp/sg_erui_$(basename $1 .gba)_$2.log \
        && { [ "$4" = PASS ] || grep -aq "FAIL the chooser opened over the field" /tmp/sg_erui_$(basename $1 .gba)_$2.log; } \
        && echo "  PASS START row: $(basename $1) keys $2 -> $3 is $4" \
        || { echo "  FAIL START row: $(basename $1) keys $2 want $4 (see /tmp/sg_erui_$(basename $1 .gba)_$2.log)"; exit 1; }
done
python3 tools/tests/exprate_negative_test.py || { echo "  FAIL EXP rate negative test"; exit 1; }

echo "=== Layer 14: Extras (QoL round 2 item 3, 2026-11-11): START > EXTRAS = EXP RATE / HEAL PARTY / PC, every save ==="
# From route101_party.ss (a party, FLAG_SYS_POKEMON_GET set): heal (lead at 1 HP + poison -> full, no status), PC (the
# storage special runs once), cancel; with the flag cleared the row opens the rate chooser at once. The CM_NO_EXTRAS
# build (rate chooser only) asked for the heal must FAIL on the heal assert.
CM_NO_EXTRAS=1 python3 tools/inject_character_mode.py > /tmp/sg_ex_ctl_build.log 2>&1 && cp build/seaglass_cm.gba build/seaglass_cm_noextras.gba \
  && python3 tools/inject_character_mode.py > /tmp/sg_ex_build.log 2>&1 || { echo "  FAIL Extras builds"; exit 1; }
for c in "seaglass_cm heal DA 1 0 0 0 PASS" "seaglass_cm pc DDA 0 1 0 0 PASS" "seaglass_cm cancel B 0 0 0 0 PASS" \
         "seaglass_cm nomon DA 0 0 1 1 PASS" "seaglass_cm_noextras heal DA 1 0 1 0 FAIL"; do
    set -- $c
    timeout 110 env MGBA_HEADLESS_DEBUGGER=1 KEYS=$3 WANT_HEAL=$4 WANT_PC=$5 WANT_RATE=$6 NO_MON_FLAG=$7 CM_EXPECT_CHECKS=6 "$MGBA" -t tools/savestates/route101_party.ss \
        --script tools/mgba_scripts/cm_extras_test.lua build/$1.gba > /tmp/sg_extras_$1_$2.log 2>&1 || true
    grep -aq "HARNESS RESULT: $8" /tmp/sg_extras_$1_$2.log \
        && { [ "$8" = PASS ] || grep -aq "FAIL lead healed" /tmp/sg_extras_$1_$2.log; } \
        && echo "  PASS Extras: $1 $2 (keys $3) is $8" \
        || { echo "  FAIL Extras: $1 $2 (keys $3) want $8 (see /tmp/sg_extras_$1_$2.log)"; exit 1; }
done

echo "=== Layer 15: Solo Mode (2026-12-05): pick at the real code screen, refused (CM on), invalid, battle family-only + merge, sure catch, gift to the PC, Daycare egg + in-game trade to the PC, 1-vs-2 (2026-12-11) ==="
# tools/tests/run_solo_live.sh (bash) runs each layer on the shipping ROM and on the CM_NO_SOLO build, where it must FAIL;
# every layer asserts a Solo function was reached (breakpoints) so "nothing changed" cannot pass. docs/SOLO_MODE.md.
python3 tools/tests/check_solo.py > /tmp/sg_solo_static.log 2>&1; grep -aq "^solo checks: 14/14" /tmp/sg_solo_static.log \
    && grep -aq "negative controls: 12/12" /tmp/sg_solo_static.log && grep -aq "^PASS solo_off_view" /tmp/sg_solo_static.log \
    && echo "  PASS Solo static checks (14 + 12 tampers + off-view)" || { echo "  FAIL Solo static checks (see /tmp/sg_solo_static.log)"; exit 1; }
bash tools/tests/run_solo_live.sh > /tmp/sg_solo_live.log 2>&1 || true
grep -a "^\[" /tmp/sg_solo_live.log
grep -aq "^SOLO LIVE: ALL PASS" /tmp/sg_solo_live.log && [ "$(grep -ac '^\[PASS\]' /tmp/sg_solo_live.log)" = "30" ] \
    && echo "  PASS Solo live layers (30 cases: +3 evolution, +3 blackout 2026-12-20, +6 gifts 2 egg / trade, +2 1-vs-2, +2 behaviour round 3, 2026-12-11)" || { echo "  FAIL Solo live layers (see /tmp/sg_solo_live.log)"; exit 1; }

echo
echo "ALL AUTOMATED LAYERS GREEN (incl. real-UI activation + in-situ trade e2e + wild override + live egg hatch + live PC exit)."
echo "Remaining human-in-the-loop verify: full playthrough (docs/TESTING.md)."
