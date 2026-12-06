#!/usr/bin/env python3
"""Static check of the Legacy move-effects tier (user ruling 2026-11-30) in build/<hack>_cm.gba, against the
CM_NO_LEGACY_EFFECTS control (built here, = the forms release). One file in Lazarus and Seaglass.

usage: python3 -I tools/tests/check_effects.py [--no-tamper]
Pass = every row of tools/character_mode/legacy_effects.json reads its `from` (effect, count, array) in the control and its `to`
in the build (effectspatch.problems), the rest of the count word is unchanged, nothing outside the rows' own record bytes and the
new arrays differs from the control anywhere in the ROM, and the row count equals EXPECT (pinned).
Tampers (each must fail): a row put back to its `from`, a byte outside the rows, a neighbouring byte of a changed record,
the control ROM itself.
"""
import json, os, re, struct, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import effectspatch as EP    # noqa: E402

GBA = 0x08000000
HACK = ROOT.name.split("-")[0].lower()
EXPECT = dict(lazarus=6, seaglass=7)[HACK]      # rows, pinned 2026-12-03 (= slices/effects_<hack>.json)
src = (ROOT / "tools/inject_character_mode.py").read_text()
MT = int(re.search(r"^MOVE_TABLE = (0x[0-9a-f]+)", src, re.M).group(1), 16)
_g = re.search(r"^MOVE_GEOM = dict\(stride=(\d+), pri=\(20, 0\), effptr=(\d+), neff=\((\d+), (\d+)\)", src, re.M)
G = dict(stride=int(_g.group(1)), effptr=int(_g.group(2)), neff=(int(_g.group(3)), int(_g.group(4))))


def main():
    mt = MT - GBA
    rows = json.loads((ROOT / "tools/character_mode/legacy_effects.json").read_text())["rows"]
    subprocess.run([sys.executable, "-I", str(ROOT / "tools/inject_character_mode.py")], cwd=ROOT,
                   env=dict(os.environ, CM_NO_LEGACY_EFFECTS="1"), check=True, capture_output=True)
    ctl = bytearray((ROOT / "build" / ("%s_cm_noeffects.gba" % HACK)).read_bytes())
    built = bytearray((ROOT / "build" / ("%s_cm.gba" % HACK)).read_bytes())
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_solo                          # Solo Mode (2026-12-05) is newer: the shipping ROM with Solo undone
    built = check_solo.solo_off_view(built)
    nb, nbit = G["neff"]

    def check(b):
        bad = ["control: " + x for x in EP.problems(ctl, mt, rows, G, "from")] + EP.problems(b, mt, rows, G, "to")
        own = EP.touched(mt, rows, G)
        for x in rows:
            r = mt + G["stride"] * x["hack_move_id"]
            p = struct.unpack_from("<I", b, r + G["effptr"])[0] - GBA
            if x["array_to"] != x["array_from"] and 0 <= p < len(b):
                own |= set(range(p, p + 4 * x["n_to"]))
            m = 3 << nbit
            if (struct.unpack_from("<I", b, r + nb)[0] & ~m) != (struct.unpack_from("<I", ctl, r + nb)[0] & ~m):
                bad.append("%s: bits of the count word other than numAdditionalEffects changed" % x["move"])
            if b[r + 10:r + 12] != ctl[r + 10:r + 12]:
                bad.append("%s: power/type word changed" % x["move"])
        stray = [o for o in range(len(b)) if b[o] != ctl[o] and o not in own]
        if stray:
            bad.append("bytes outside the effect rows differ from the control at %s" % [hex(o + GBA) for o in stray[:5]])
        if len(rows) != EXPECT:
            bad.append("%d rows (want %d)" % (len(rows), EXPECT))
        return bad
    bad = check(built)
    for x in bad:
        print("FAIL", x)
    print("effects: %d rows on %d moves; %d failures (want 0)" % (len(rows), len({r["hack_move_id"] for r in rows}), len(bad)))
    rc = int(bool(bad))
    if "--no-tamper" in sys.argv:
        sys.exit(rc)
    r0 = next(x for x in rows if x["effect_from"] != x["effect_to"])      # a row whose effect id really changes
    ro = mt + G["stride"] * r0["hack_move_id"]
    tampers = [("a row put back (%s effect)" % r0["move"], lambda b: b.__setitem__(slice(ro + 8, ro + 10), struct.pack("<H", r0["effect_from"]))),
               ("a byte outside the rows", lambda b: b.__setitem__(0x1000, b[0x1000] ^ 1)),
               ("a neighbouring byte of %s's record" % r0["move"], lambda b: b.__setitem__(ro + 14, (b[ro + 14] + 1) & 0xFF)),
               ("the CM_NO_LEGACY_EFFECTS control build", None)]
    ok = 0
    for name, fn in tampers:
        t = bytearray(ctl) if fn is None else bytearray(built)
        if fn:
            fn(t)
        f = check(t)
        print("caught" if f else "MISSED", name, len(f))
        ok += bool(f)
    print("negative controls: %d/%d" % (ok, len(tampers)))
    sys.exit(rc | (ok != len(tampers)))


if __name__ == "__main__":
    main()
