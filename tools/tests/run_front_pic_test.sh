#!/bin/bash
# LIVE front picture layer (2026-12-26). The same file in Seaglass and Lazarus.
#
# Opens the game's real screens as one character (tools/mgba_scripts/cm_front_pic_test.lua) and compares video memory and palette
# with the SOURCE art (tools/tests/front_pic_env.py):
#   the trainer card, the Hall of Fame, the Elite Four / Champion transition, Lazarus's Continue screen, for a drawn character;
#   the card of one the game draws itself; Character Mode off (stock on every screen); a link partner's card (stock);
#   and every call site of the picture functions on the emulated CPU (tools/mgba_scripts/cm_front_calls_test.lua),
# and NEGATIVE CONTROLS: the same ROM with only the hooks put back must FAIL each screen.
set -u
[ -z "${BASH_VERSION:-}" ] && exec bash "$0" "$@"
cd "$(dirname "$0")/../.." || exit 1
MGBA="${MGBA_HEADLESS:-tools/mgba_src/build/mgba-headless}"
if grep -q "seaglass" tools/inject_character_mode.py; then G=seaglass; SS=at_8_8.ss; NATIVE=Wallace; WANT=14; else G=lazarus; SS=del_end.ss; NATIVE=Serena; WANT=17; fi
ROM=build/${G}_cm.gba
[ -x "$MGBA" ] && [ -f "$ROM" ] && [ -f tools/savestates/$SS ] || { echo "need the headless mGBA, $ROM and tools/savestates/$SS"; exit 1; }
OUT=$(mktemp -d)
python3 - "$ROM" "$OUT" <<'PY' || exit 1
import sys
sys.path.insert(0, "tools/character_mode")
import trainer_pics as t
rom, out = sys.argv[1:3]
c, d = t.cfg(), bytearray(open(rom, "rb").read())
sites = [(a, old) for a, old, _ in (c["entry"], *c["front_entries"])] + ([t.MUGSHOT[:2]] if c["define"] == "GAME_LAZARUS" else [])
for a, old in sites:
    assert d[a - t.ROM:a - t.ROM + len(old)] != old, "the shipped build has no hook"
    d[a - t.ROM:a - t.ROM + len(old)] = old
open(out + "/nohook.gba", "wb").write(d)
PY
one() {  # label screen name expect rom savestate want
    local log=/tmp/fp_${G}_$1.log
    eval "$(python3 tools/tests/front_pic_env.py "$3" "$OUT/$1.bin")" || { echo "  FAIL env $3"; return; }
    CM_SCREEN=$2 CM_EXPECT=$4 CM_SHOTS=/tmp/fp_${G}_$1 MGBA_HEADLESS_DEBUGGER=1 timeout 200 "$MGBA" --script tools/mgba_scripts/cm_front_pic_test.lua \
        -t tools/savestates/$6 "$5" > "$log" 2>&1
    if { [ "$7" = PASS ] && grep -aq "HARNESS PASSED 3, FAILED 0" "$log"; } || { [ "$7" = FAIL ] && grep -aq "HARNESS PASSED 1, FAILED 2" "$log" \
        && grep -aq "HARNESS PASS the screen opened" "$log"; }; then echo "  PASS front picture $1 (want $7)"
    else echo "  FAIL front picture $1 (want $7, see $log)"; grep -a "HARNESS FAIL" "$log" | head -3; fi
}
calls() {  # label rom want
    local log=/tmp/fp_${G}_$1.log
    eval "$(python3 tools/tests/front_pic_env.py Misty "$OUT/$1.bin")" || { echo "  FAIL env"; return; }
    MGBA_HEADLESS_DEBUGGER=1 timeout 200 "$MGBA" --script tools/mgba_scripts/cm_front_calls_test.lua -t tools/savestates/$SS "$2" > "$log" 2>&1
    if { [ "$3" = PASS ] && grep -aq "HARNESS PASSED 3, FAILED 0" "$log"; } || { [ "$3" = FAIL ] && grep -aq "HARNESS PASSED 1, FAILED 2" "$log" \
        && grep -aq "HARNESS PASS every call site was run" "$log"; }; then echo "  PASS front picture $1 (want $3)"
    else echo "  FAIL front picture $1 (want $3, see $log)"; grep -a "HARNESS FAIL\|HARNESS WRONG" "$log" | head -5; fi
}
N=0
run() { N=$((N + 1)); ( one "$@" ) > "$OUT/$(printf %02d $N).txt" 2>&1 & while [ "$(jobs -rp | wc -l)" -ge 4 ]; do wait -n; done; }
for s in card hof mugshot; do
    run $s      $s Misty on  "$ROM" $SS PASS
    run ${s}_off $s Misty off "$ROM" $SS PASS
    run NEGATIVE_CONTROL_${s}_no_hook $s Misty on "$OUT/nohook.gba" $SS FAIL
done
run card_paul    card    Paul    on "$ROM" $SS PASS
run card_native  card    $NATIVE on "$ROM" $SS PASS
run partner      partner Misty   on "$ROM" $SS PASS
if [ $G = lazarus ]; then
    run continue     continue Misty on  "$ROM" cm_red_active.ss PASS
    run continue_off continue Misty off "$ROM" cm_red_active.ss PASS
    run NEGATIVE_CONTROL_continue_no_hook continue Misty on "$OUT/nohook.gba" cm_red_active.ss FAIL
fi
calls call_sites "$ROM" PASS > "$OUT/90.txt" 2>&1 &
calls NEGATIVE_CONTROL_call_sites_no_hook "$OUT/nohook.gba" FAIL > "$OUT/91.txt" 2>&1 &
N=$((N + 2))
wait
cat "$OUT"/*.txt
ok=$(cat "$OUT"/*.txt | grep -c "^  PASS "); rm -rf "$OUT"
[ "$N" -eq "$WANT" ] && [ "$ok" -eq "$WANT" ] || { echo "  front picture: $ok of $WANT passed"; exit 1; }
