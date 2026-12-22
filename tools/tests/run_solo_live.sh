#!/bin/bash
# Solo Mode live layers (2026-12-05; src/solo_mode.c). BASH, not sh: the layers use arrays / env prefixes.
# Each layer runs on the shipping ROM and, as its negative control, on the CM_NO_SOLO build (= the previous release),
# where it must FAIL. Order matters: solo_pick saves tools/savestates/solo_active.ss, which the gift layer starts from.
# usage: bash tools/tests/run_solo_live.sh [layer ...]     (no argument = every layer)
# Reads each log's own "HARNESS RESULT" line; the wrapper's exit code is only "no layer misbehaved".
cd "$(dirname "$0")/../.."
MGBA="./tools/mgba_src/build/mgba-headless"
export MGBA_HEADLESS_DEBUGGER=1          # breakpoints need it in headless mGBA (without it a layer sees no hits and "fails" silently)
fail=0
want_layers=("$@")
run_layer() { [ ${#want_layers[@]} -eq 0 ] && return 0; for l in "${want_layers[@]}"; do [ "$l" = "$1" ] && return 0; done; return 1; }

python3 tools/inject_character_mode.py > build/solo_build_ship.log 2>&1 || { echo "[FAIL] Solo ship build"; exit 1; }
cp build/seaglass_cm.gba build/seaglass_cm_solo_ship.gba
CM_NO_SOLO=1 python3 tools/inject_character_mode.py > build/solo_build_ctl.log 2>&1 || { echo "[FAIL] Solo control build"; exit 1; }
python3 tools/inject_character_mode.py >> build/solo_build_ship.log 2>&1      # leave the shipping ROM as the last build
cmp -s build/seaglass_cm.gba build/seaglass_cm_solo_ship.gba || { echo "[FAIL] shipping ROM changed between builds"; exit 1; }
rm -f build/seaglass_cm_solo_ship.gba
python3 tools/tests/solo_layout.py > /dev/null

# case name want(PASS|FAIL) rom savestate script checks [VAR=value ...]
solo_case() {
    local n=$1 want=$2 rom=$3 ss=$4 sc=$5 ck=$6; shift 6
    env "$@" CM_EXPECT_CHECKS=$ck timeout 240 "$MGBA" -t "$ss" --script "$sc" "build/$rom.gba" 2>&1 | grep -a "HARNESS\|Scripting: .*lua" > "build/live_solo_$n.log"
    if grep -aq "HARNESS RESULT: $want" "build/live_solo_$n.log"; then
        echo "[PASS] solo $n is $want"
    else
        echo "[FAIL] solo $n want $want (see build/live_solo_$n.log)"; tail -4 "build/live_solo_$n.log"; fail=1
    fi
}
UI=tools/mgba_scripts/cm_solo_ui_test.lua
NAMING=tools/savestates/naming_open.ss
if run_layer pick; then
  # SOLO25 typed at the real code screen (letters, SELECT x2, digits) -> the form list -> Pikachu Lv5 alone; saves solo_active.ss
  solo_case pick_ctl FAIL seaglass_cm_nosolo $NAMING $UI 8 SOLO_CODE=SOLO25 SOLO_EXPECT=pick SOLO_NUM=25
  solo_case pick PASS seaglass_cm $NAMING $UI 8 SOLO_CODE=SOLO25 SOLO_EXPECT=pick SOLO_NUM=25 SOLO_SAVE=tools/savestates/solo_active.ss
fi
if run_layer refused; then
  # Character Mode on (preset) -> Solo refused, nothing changes, and Solo's matcher ran
  solo_case refused PASS seaglass_cm $NAMING $UI 6 SOLO_CODE=SOLO25 SOLO_EXPECT=refused SOLO_CM=1
  solo_case refused_ctl FAIL seaglass_cm_nosolo $NAMING $UI 6 SOLO_CODE=SOLO25 SOLO_EXPECT=refused SOLO_CM=1
fi
if run_layer invalid; then
  # SOLO387 (Turtwig) is not in the dex: the code is not Solo's, nothing changes
  solo_case invalid PASS seaglass_cm $NAMING $UI 6 SOLO_CODE=SOLO387 SOLO_EXPECT=invalid
  solo_case invalid_ctl FAIL seaglass_cm_nosolo $NAMING $UI 6 SOLO_CODE=SOLO387 SOLO_EXPECT=invalid
fi
if run_layer battle; then
  # [X, Pikachu] with VAR_SOLO = Pikachu -> a wild battle fields Pikachu alone; the party merges back
  solo_case battle PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 SOLO=25 CM_SHOT=build/live_solo_battle
  solo_case battle_off PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 4 SOLO=0
  solo_case battle_ctl FAIL seaglass_cm_nosolo tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 SOLO=25
fi
if run_layer white; then
  # blackout (2026-12-20): the battler at 1 HP, the foe made to hit first. Solo: the family (Pikachu) faints with X alive ->
  # a lost battle (gBattleOutcome 2), X never sent out, [X, Pikachu] back with Pikachu healed. Solo off: X faints, the
  # battle goes on (outcome 0). The CM_NO_SOLO build has no battle wrapper: FAILS.
  solo_case white PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 SOLO=25 WHITE=1
  solo_case white_off PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 3 SOLO=0 WHITE=1
  solo_case white_ctl FAIL seaglass_cm_nosolo tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 SOLO=25 WHITE=1
fi
if run_layer evo; then
  # evolution (2026-12-20): slot 1 re-encoded as Caterpie Lv6, 1 EXP short of Lv7; Solo Caterpie wins a wild battle alone and
  # the REAL slot 1 evolves into Metapod, X (slot 0) untouched (gLeveledUpInBattle remapped from battle to real slots).
  # Solo off: X fights, slot 1 is Metapod exactly when it reached Lv7. The CM_SOLO_OLD_EVO build (bits left on battle
  # slots) checks X instead: Caterpie stays Caterpie, FAILS.
  CM_SOLO_OLD_EVO=1 python3 tools/inject_character_mode.py > build/solo_oldevo_build.log 2>&1 \
    && python3 tools/tests/solo_layout.py _oldevo > /dev/null || { echo "[FAIL] Solo oldevo control build"; fail=1; }
  solo_case evo PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 8 SOLO=10 EVO=1
  solo_case evo_off PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 4 SOLO=0 EVO=1
  solo_case evo_ctl FAIL seaglass_cm_oldevo tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 8 \
      SOLO=10 EVO=1 SOLO_LAYOUT=build/solo_layout_oldevo.lua
fi
if run_layer catch; then
  # catching: CM off, VAR_SOLO set, wild Zigzagoon at full HP, seed 2 (its vanilla roll breaks out without the guarantee)
  solo_case catch PASS seaglass_cm tools/savestates/battle_menu2.ss tools/mgba_scripts/cm_sure_catch_test.lua 2 CM_ON=0 SOLO=25 SEED=2 EXPECT=sure
  solo_case catch_ctl FAIL seaglass_cm_nosolo tools/savestates/battle_menu2.ss tools/mgba_scripts/cm_sure_catch_test.lua 2 CM_ON=0 SOLO=25 SEED=2 EXPECT=sure
fi
if run_layer gift; then
  # gifts: a native give through a real give site's word, from solo_active.ss (Solo on as Pikachu); needs the pick layer's save
  python3 -I tools/tests/build_solo_gift_testrom.py > build/solo_gift_build.log 2>&1 \
    && python3 -I tools/tests/build_solo_gift_testrom.py --control >> build/solo_gift_build.log 2>&1 \
    || { echo "[FAIL] Solo gift test ROMs"; fail=1; }
  solo_case gift PASS seaglass_cm_sologift tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gift_test.lua 4 WANT=pc
  solo_case gift_off PASS seaglass_cm_sologift tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gift_test.lua 4 WANT=party SOLO_OFF=1
  solo_case gift_ctl FAIL seaglass_cm_sologift_ctl tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gift_test.lua 4 WANT=pc
fi
if run_layer gifts2; then
  # Solo gifts tier 2 (2026-12-11; ruling 2026-12-08): the Daycare egg and an in-game trade's Pokemon go to the PC; the
  # CM_SOLO_OLD_GIFTS build (the wrappers' moves dropped) must FAIL. A lone mon is never moved. Needs solo_active.ss.
  CM_SOLO_OLD_GIFTS=1 python3 tools/inject_character_mode.py > build/solo_oldgifts_build.log 2>&1 \
    && for m in egg trade; do python3 -I tools/tests/build_solo_gifts2_testrom.py $m seaglass_cm.gba seaglass_cm_solo$m.gba \
       && python3 -I tools/tests/build_solo_gifts2_testrom.py $m seaglass_cm_oldgifts.gba seaglass_cm_solo${m}_ctl.gba; done \
       > build/solo_gifts2_build.log 2>&1 || { echo "[FAIL] Solo gifts 2 test ROMs"; fail=1; }
  solo_case egg PASS seaglass_cm_soloegg tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 MODE=egg WANT=pc
  solo_case egg_off PASS seaglass_cm_soloegg tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 \
      MODE=egg WANT=party SOLO_OFF=1
  solo_case egg_ctl FAIL seaglass_cm_soloegg_ctl tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 MODE=egg WANT=pc
  solo_case trade PASS seaglass_cm_solotrade tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 MODE=trade WANT=pc
  solo_case trade_lone PASS seaglass_cm_solotrade tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 \
      MODE=trade LONE=1
  solo_case trade_ctl FAIL seaglass_cm_solotrade_ctl tools/savestates/solo_active.ss tools/mgba_scripts/cm_solo_gifts2_test.lua 2 MODE=trade WANT=pc
fi
if run_layer two; then
  # 1-vs-2 (2026-12-11; ruling 2026-12-08): two trainers vs one family member still get the family copy; CM_SOLO_OLD_TWO FAILS
  CM_SOLO_OLD_TWO=1 python3 tools/inject_character_mode.py > build/solo_oldtwo_build.log 2>&1 \
    && python3 tools/tests/solo_layout.py _oldtwo > /dev/null || { echo "[FAIL] Solo oldtwo control build"; fail=1; }
  solo_case two PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 SOLO=25 TWO=1
  solo_case two_ctl FAIL seaglass_cm_oldtwo tools/savestates/at_8_8.ss tools/mgba_scripts/cm_solo_battle_test.lua 9 \
      SOLO=25 TWO=1 SOLO_LAYOUT=build/solo_layout_oldtwo.lua
fi
if run_layer beh3; then
  # Behaviour round 3 (2026-12-11): Disable 4-7 / Encore 4-8 / Taunt 3-5 stubs, and Flail's own 48ths, run on the emulated CPU from
  # the real hook sites (cm_beh3_test.lua); the CM_NO_BEH3 build (the previous release) must FAIL.
  CM_NO_BEH3=1 python3 tools/inject_character_mode.py > build/beh3_ctl_build.log 2>&1 || { echo "[FAIL] CM_NO_BEH3 build"; fail=1; }
  solo_case beh3 PASS seaglass_cm tools/savestates/at_8_8.ss tools/mgba_scripts/cm_beh3_test.lua 5
  solo_case beh3_ctl FAIL seaglass_cm_nobeh3 tools/savestates/at_8_8.ss tools/mgba_scripts/cm_beh3_test.lua 5
fi
[ $fail -eq 0 ] && echo "SOLO LIVE: ALL PASS" || echo "SOLO LIVE: FAILURES"
exit $fail
