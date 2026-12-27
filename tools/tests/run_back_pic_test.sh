#!/bin/bash
# LIVE battle back sprite layer (2026-12-25). The same file in Seaglass and Lazarus.
#
# Each run walks into the grass from a savestate as one character and watches the real battle
# (tools/mgba_scripts/cm_back_pic_test.lua): video memory and palette against the SOURCE art (tools/tests/back_pic_env.py).
#   three drawn characters, one the game draws itself (its base-ROM bust), Character Mode off,
#   the Safari Zone's draw handler (a test ROM sends the normal draw command through it),
# and NEGATIVE CONTROLS: the same ROMs with the hooks put back must FAIL.
set -u
[ -z "${BASH_VERSION:-}" ] && exec bash "$0" "$@"
cd "$(dirname "$0")/../.." || exit 1
MGBA="${MGBA_HEADLESS:-tools/mgba_src/build/mgba-headless}"
if grep -q "seaglass" tools/inject_character_mode.py; then G=seaglass; SS=at_8_8.ss; NATIVE=May; else G=lazarus; SS=del_end.ss; NATIVE=Ethan; fi
ROM=build/${G}_cm.gba
[ -x "$MGBA" ] && [ -f "$ROM" ] && [ -f tools/savestates/$SS ] || { echo "need the headless mGBA, $ROM and tools/savestates/$SS"; exit 1; }
OUT=$(mktemp -d)
python3 - "$G" "$ROM" "$OUT" <<'PY' || exit 1
import struct, sys
sys.path.insert(0, "tools/character_mode")
import trainer_pics as t
g, rom, out = sys.argv[1:4]
c, d = t.cfg(), bytearray(open(rom, "rb").read())
def unhook(d):
    a, old, _ = c["entry"]
    assert d[a - t.ROM:a - t.ROM + 8] != old, "the shipped build has no hook"
    d[a - t.ROM:a - t.ROM + 8] = old
    for a, old, _ in c["pointers"]:
        struct.pack_into("<I", d, a - t.ROM, old)
# the player controller's "draw the trainer picture" entry, and the Safari controller's
draw, safari = {"seaglass": (0x084B9FC4, 0x084BAA80), "lazarus": (0x08569408, 0x085697C4)}[g]
def through_safari(d):
    d[draw - t.ROM:draw - t.ROM + 4] = d[safari - t.ROM:safari - t.ROM + 4]
no = bytearray(d); unhook(no); open(out + "/nohook.gba", "wb").write(no)
sa = bytearray(d); through_safari(sa); open(out + "/safari.gba", "wb").write(sa)
unhook(sa); through_safari(sa); open(out + "/safari_nohook.gba", "wb").write(sa)
PY
one() {  # label name expect checks rom want
    local log=/tmp/bp_${G}_$1.log
    eval "$(python3 tools/tests/back_pic_env.py "$2" "$OUT/$1.bin")" || { echo "  FAIL env $2"; return; }
    CM_EXPECT=$3 CM_SHOTS=/tmp/bp_${G}_$1 MGBA_HEADLESS_DEBUGGER=1 timeout 200 "$MGBA" --script tools/mgba_scripts/cm_back_pic_test.lua \
        -t tools/savestates/$SS "$5" > "$log" 2>&1
    if { [ "$6" = PASS ] && grep -aq "HARNESS PASSED $4, FAILED 0" "$log"; } || { [ "$6" = FAIL ] && grep -aq "HARNESS RESULT: FAIL" "$log" \
        && grep -aq "HARNESS PASS a wild battle started" "$log"; }; then echo "  PASS battle back sprite $1 (want $6)"
    else echo "  FAIL battle back sprite $1 (want $6, see $log)"; grep -a "HARNESS FAIL" "$log" | head -3; fi
}
N=0
run() { N=$((N + 1)); ( one "$@" ) > "$OUT/$(printf %02d $N).txt" 2>&1 & while [ "$(jobs -rp | wc -l)" -ge 4 ]; do wait -n; done; }
run misty   Misty   on 3 "$ROM" PASS
run cynthia Cynthia on 3 "$ROM" PASS
run paul    Paul    on 3 "$ROM" PASS
run steven  Steven  on 3 "$ROM" PASS          # two of his five pictures are the same
run native  $NATIVE on 3 "$ROM" PASS
run off     Misty   off 2 "$ROM" PASS
run safari  Misty   on 3 "$OUT/safari.gba" PASS
run NEGATIVE_CONTROL_no_hook Misty on 3 "$OUT/nohook.gba" FAIL
run NEGATIVE_CONTROL_safari_no_hook Misty on 3 "$OUT/safari_nohook.gba" FAIL
wait
cat "$OUT"/*.txt
ok=$(cat "$OUT"/*.txt | grep -c "^  PASS "); rm -rf "$OUT"
[ "$N" -eq 9 ] && [ "$ok" -eq 9 ] || { echo "  battle back sprite: $ok of 9 passed"; exit 1; }
