#!/bin/bash
# Proves cm_tally.assert_tally's two anti-vacuity guards actually fail.
#
# rowe_parity.md §1 hardened the LUA harness against a layer that asserts
# nothing, and §9 Finding 2 measured that the python/GDB layers -- which are
# most of the layers here -- still printed a tally nobody checked. This is the
# negative test for the guard that closed that.
#
# A guard nobody has broken on purpose is not a guard. Two halves:
#
#   1. the guard function itself, driven directly through all three branches
#   2. the real static checkers, run with a drifted CM_EXPECT_CHECKS, so the
#      wiring is proven and not just the helper
#
# The controls are the cases that matter. Without them a guard that failed
# EVERYTHING would pass every negative case and look correct.
set -u
cd "$(dirname "$0")/../.." || exit 1
fail=0
pass=0

unit() { # <label> <ran> <expect> <want-exit>
    local label=$1 ran=$2 expect=$3 want=$4 got
    CM_EXPECT_CHECKS="$expect" python3 -c '
import sys, os
sys.path.insert(0, "tools/tests")
from cm_tally import assert_tally
sys.exit(assert_tally(int(sys.argv[1]), int(sys.argv[1]), "unit"))
' "$ran" >/dev/null 2>&1
    got=$?
    if [ "$got" = "$want" ]; then printf '  ok    %-46s exit=%s\n' "$label" "$got"; pass=$((pass+1))
    else printf '  FAIL  %-46s got %s want %s\n' "$label" "$got" "$want"; fail=1; fi
}

# Per-case limit: CM_GUARD_TIMEOUT seconds (default 1800); raise it on a loaded host (2026-12-11: 1800 s expired at load ~25).
layer() { # <label> <script> <CM_EXPECT_CHECKS or ""> <want-exit>
    local label=$1 script=$2 expect=$3 want=$4 got
    [ -f "$script" ] || { printf '  skip  %-46s (absent)\n' "$label"; return; }
    if [ -n "$expect" ]; then
        CM_EXPECT_CHECKS="$expect" timeout "${CM_GUARD_TIMEOUT:-1800}" python3 "$script" >/dev/null 2>&1
    else
        timeout "${CM_GUARD_TIMEOUT:-1800}" python3 "$script" >/dev/null 2>&1
    fi
    got=$?
    if [ "$got" = "$want" ]; then printf '  ok    %-46s exit=%s\n' "$label" "$got"; pass=$((pass+1))
    else printf '  FAIL  %-46s got %s want %s\n' "$label" "$got" "$want"; fail=1; fi
}

# ⭐ ADDED 2026-09-17. The negative tests guard the checkers; until today
# NOTHING guarded the negative tests. Measured: deleting 3 of 7 tamper cases
# from check_repo_selfcontained_negative_test.py took it from "8/8 ALL PASS" to
# "5/5 ALL PASS", exit 0 -- every one of these files prints a tally computed
# from what it actually ran, so it agrees with itself by construction.
# cm_tally.assert_cases + an EXPECT_CASES literal closed it; this breaks that
# guard on purpose. Note the SEPARATE variable: these files spawn the checkers
# as subprocesses and CM_EXPECT_CHECKS would be inherited by the child.
negcase() { # <label> <script> <CM_EXPECT_CASES or ""> <want-exit>
    local label=$1 script=$2 expect=$3 want=$4 got
    [ -f "$script" ] || { printf '  skip  %-46s (absent)\n' "$label"; return; }
    if [ -n "$expect" ]; then
        CM_EXPECT_CASES="$expect" timeout "${CM_GUARD_TIMEOUT:-1800}" python3 "$script" >/dev/null 2>&1
    else
        timeout "${CM_GUARD_TIMEOUT:-1800}" python3 "$script" >/dev/null 2>&1
    fi
    got=$?
    if [ "$got" = "$want" ]; then printf '  ok    %-46s exit=%s\n' "$label" "$got"; pass=$((pass+1))
    else printf '  FAIL  %-46s got %s want %s\n' "$label" "$got" "$want"; fail=1; fi
}

echo "checker guard negative test"
echo "-- the guard function itself --"
unit "zero checks is never a pass"        0  0   1
unit "matching tally passes (control)"    7  7   0
unit "a large matching tally passes"    128 128  0

# drift: ran != expect. Driven through the env override so the literal in each
# layer stays untouched.
CM_EXPECT_CHECKS=99999 python3 -c '
import sys; sys.path.insert(0, "tools/tests")
from cm_tally import assert_tally
sys.exit(assert_tally(7, 7, "unit"))' >/dev/null 2>&1
if [ $? -eq 1 ]; then echo "  ok    drifted tally fails                          exit=1"; pass=$((pass+1))
else echo "  FAIL  drifted tally did not fail"; fail=1; fi

echo "-- the real static layers, wired --"
layer "verify_artifacts: control"      tools/tests/verify_artifacts.py ""      0
layer "verify_artifacts: drift fails"  tools/tests/verify_artifacts.py 99999   1
layer "check_gift_eggs: control"        tools/tests/check_gift_eggs.py  ""      0
layer "check_gift_eggs: drift fails"    tools/tests/check_gift_eggs.py  99999   1
layer "check_species_gates: control"     tools/tests/check_species_gates.py ""    0
layer "check_species_gates: drift fails" tools/tests/check_species_gates.py 99999 1

echo "-- the NEGATIVE TESTS' own case guard --"
negcase "species-gates negtest: control"      tools/tests/check_species_gates_negative_test.py     ""    0
negcase "species-gates negtest: drift fails"  tools/tests/check_species_gates_negative_test.py     99999 1
negcase "selfcontained negtest: control"      tools/tests/check_repo_selfcontained_negative_test.py ""    0
negcase "selfcontained negtest: drift fails"  tools/tests/check_repo_selfcontained_negative_test.py 99999 1
negcase "roster-roots negtest: control"       tools/tests/roster_roots_negative_test.py            ""    0
negcase "roster-roots negtest: drift fails"   tools/tests/roster_roots_negative_test.py            99999 1
negcase "dyn-event-table negtest: control"    tools/tests/dyn_event_table_negative_test.py         ""    0
negcase "dyn-event-table negtest: drift fails" tools/tests/dyn_event_table_negative_test.py        99999 1
negcase "roster-entry negtest: control"       tools/tests/roster_entry_negative_test.py            ""    0
negcase "roster-entry negtest: drift fails"   tools/tests/roster_entry_negative_test.py            99999 1
negcase "pc-guard negtest: control"           tools/tests/pc_guard_negative_test.py                ""    0
negcase "pc-guard negtest: drift fails"       tools/tests/pc_guard_negative_test.py                99999 1
negcase "ow-sprite negtest: control"          tools/tests/ow_sprite_negative_test.py               ""    0
negcase "ow-sprite negtest: drift fails"      tools/tests/ow_sprite_negative_test.py               99999 1
negcase "back-pic negtest: control"           tools/tests/back_pic_negative_test.py                 ""    0
negcase "back-pic negtest: drift fails"       tools/tests/back_pic_negative_test.py                 99999 1
negcase "front-pic negtest: control"          tools/tests/front_pic_negative_test.py                ""    0
negcase "front-pic negtest: drift fails"      tools/tests/front_pic_negative_test.py                99999 1
negcase "newgame-expshare negtest: control"   tools/tests/newgame_exp_share_negative_test.py       ""    0
negcase "newgame-expshare negtest: drift fails" tools/tests/newgame_exp_share_negative_test.py     99999 1

# ⚠⚠ THIS FILE'S OWN TALLY HAD THE HOLE IT EXISTS TO CLOSE.
# It printed "$pass/$pass PASS" -- a total computed from what it actually ran,
# so it agreed with itself by construction and deleting cases would have
# reported a smaller number, still green. That is verbatim the defect
# rowe_parity.md §13.46 found in the four repos' negative tests. Guarded now
# with a literal, the same way cm_tally.assert_cases guards them.
EXPECT_GUARD_CASES=${CM_EXPECT_GUARD_CASES:-30}   # +2: front-pic negtest (2026-12-26); +2: back-pic negtest (2026-12-25); +2: new-game Exp. Share negtest (2026-10-24); +2: ow-sprite negtest (2026-10-03); +2: pc-guard negtest (2026-09-29)
if [ "$pass" != "$EXPECT_GUARD_CASES" ]; then
    echo "checker guard test: ran $pass cases, expected $EXPECT_GUARD_CASES --" \
         "a case was added or silently dropped"
    fail=1
fi

[ $fail -eq 0 ] && echo "checker guard test: $pass/$pass PASS" \
                || echo "checker guard test: FAILURES"
exit $fail
