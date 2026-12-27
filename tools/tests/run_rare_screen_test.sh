#!/bin/bash
# LIVE layer (2026-12-26): the end credits' cyclist, the head on the Frontier Pass's map and the figure in the cable car are the
# character (tools/mgba_scripts/cm_rare_screen_test.lua, expected pictures from the SOURCE art: tools/tests/rare_screen_env.py).
# Both genders, a 32 and a 16 pixel wide character, Character Mode off = stock. NEGATIVE CONTROLS: the same ROM with only the two
# callbacks and the three picture numbers put back must FAIL.
set -u
[ -z "${BASH_VERSION:-}" ] && exec bash "$0" "$@"
cd "$(dirname "$0")/../.." || exit 1
MGBA="${MGBA_HEADLESS:-tools/mgba_src/build/mgba-headless}"; ROM=build/seaglass_cm.gba; SS=tools/savestates/at_8_8.ss
[ -x "$MGBA" ] && [ -f "$ROM" ] && [ -f $SS ] || { echo "need the headless mGBA, $ROM and $SS"; exit 1; }
OUT=$(mktemp -d)
python3 - "$ROM" "$OUT/nohook.gba" <<'PY' || exit 1
import struct, sys
sys.path.insert(0, "tools/character_mode")
import trainer_pics as t
c, d = t.cfg(), bytearray(open(sys.argv[1], "rb").read())
old = [(a, struct.pack("<I", v)) for a, v, n in c["pointers"] if n in ("CM_CreditsHero", "CM_PassHead")] + [(a, o) for a, o, _ in c["ids"]]
assert len(old) == 5
for a, o in old:
    assert d[a - t.ROM:a - t.ROM + len(o)] != o, "the shipped build has no hook"
    d[a - t.ROM:a - t.ROM + len(o)] = o
open(sys.argv[2], "wb").write(d)
PY
one() {  # label screen gender expect name rom want
    local log=/tmp/rare_$1.log n=3; [ $2 = credits ] && n=4
    eval "$(python3 tools/tests/rare_screen_env.py "$5" "$OUT/$1.bin")" || { echo "  FAIL env $5"; return; }
    CM_SCREEN=$2 CM_GENDER=$3 CM_EXPECT=$4 CM_SHOTS=/tmp/rare_$1 MGBA_HEADLESS_DEBUGGER=1 timeout 200 "$MGBA" \
        --script tools/mgba_scripts/cm_rare_screen_test.lua -t $SS "$6" > "$log" 2>&1
    if { [ "$7" = PASS ] && grep -aq "HARNESS PASSED $n, FAILED 0" "$log"; } || { [ "$7" = FAIL ] && grep -aq "HARNESS PASSED 1, FAILED $((n - 1))" "$log" \
        && grep -aq "HARNESS PASS the screen opened" "$log"; }; then echo "  PASS rare screen $1 (want $7)"
    else echo "  FAIL rare screen $1 (want $7, see $log)"; grep -a "HARNESS FAIL" "$log" | head -4; fi
}
N=0
run() { N=$((N + 1)); ( one "$@" ) > "$OUT/$(printf %02d $N).txt" 2>&1 & while [ "$(jobs -rp | wc -l)" -ge 4 ]; do wait -n; done; }
for s in credits pass cable; do
    run ${s}_boy    $s 0 on  Misty  "$ROM" PASS
    run ${s}_girl   $s 1 on  Misty  "$ROM" PASS
    run ${s}_steven $s 1 on  Steven "$ROM" PASS
    run ${s}_off    $s 0 off Misty  "$ROM" PASS
    run NEGATIVE_CONTROL_${s}_no_hook $s 0 on Misty "$OUT/nohook.gba" FAIL
done
wait
cat "$OUT"/*.txt
ok=$(cat "$OUT"/*.txt | grep -c "^  PASS "); rm -rf "$OUT"
[ "$N" -eq 15 ] && [ "$ok" -eq 15 ] || { echo "  rare screens: $ok of 15 passed"; exit 1; }
