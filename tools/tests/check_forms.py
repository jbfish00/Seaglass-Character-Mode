#!/usr/bin/env python3
"""Static check of the Legacy form / Mega stat tier (2026-11-29) in build/<hack>_cm.gba, against the CM_NO_LEGACY_FORMS
control (built here, = the compat release). One file in Lazarus and Seaglass (constants from tools/legacy.py).

usage: python3 -I tools/tests/check_forms.py [--no-tamper]
Pass = legacypatch.verify_forms (each row of tools/character_mode/legacy_forms.json reads `from` in the control and `to` in
the build, no other stats-table byte changed), nothing else in the ROM differs from the control, row count = EXPECT.
Tampers (each must fail): a row put back, another byte of that slot's record changed, a byte outside the stats table,
the control ROM itself.
"""
import json, os, struct, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import legacy                 # noqa: E402
import legacypatch as LP     # noqa: E402

GBA = 0x08000000
HACK = legacy.CONTROL.name.split("_cm_")[0]
EXPECT = dict(lazarus=36, seaglass=6)[HACK]      # rows, pinned 2026-11-29 (= LEGACY_FORMS_MANIFEST.json)


def main():
    subprocess.run([sys.executable, "-I", str(ROOT / "tools/inject_character_mode.py")], cwd=ROOT,
                   env=dict(os.environ, CM_NO_LEGACY_FORMS="1"), check=True, capture_output=True)
    ctl = bytearray(legacy.CONTROL_FORMS.read_bytes())
    built = bytearray((ROOT / "build" / ("%s_cm.gba" % HACK)).read_bytes())
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_solo                          # Solo Mode (2026-12-05) is newer: the shipping ROM with Solo undone
    built = check_solo.solo_off_view(built)
    rows = legacy.forms_rows()
    g = legacy.geom(bytes(ctl))
    own = {o + k for o in LP._form_offsets(rows, g) for k in range(g["stats_width"])}

    def check(b):
        bad = LP.verify_forms(ctl, b, rows, g)
        stray = [o for o in range(len(b)) if b[o] != ctl[o] and o not in own]
        if stray:
            bad.append("bytes outside the form rows differ from the control at %s" % [hex(o + GBA) for o in stray[:5]])
        if len(rows) != EXPECT:
            bad.append("%d rows (want %d)" % (len(rows), EXPECT))
        return bad
    bad = check(built)
    for x in bad:
        print("FAIL", x)
    print("forms: %d rows on %d slots; %d failures (want 0)" % (len(rows), len({r["hack_id"] for r in rows}), len(bad)))
    rc = int(bool(bad))
    if "--no-tamper" in sys.argv:
        sys.exit(rc)
    r0 = rows[len(rows) // 2]
    o0 = LP._form_offsets([r0], g)[0]
    S, R = g["stats_at"] - GBA, g["stats_stride"]
    nb = next(S + R * r0["hack_id"] + k for k in range(R) if S + R * r0["hack_id"] + k not in own)
    tampers = [("a row put back (%s #%d %s)" % (r0["species"], r0["hack_id"], r0["field"]),
                lambda b: b.__setitem__(o0, r0["from"])),
               ("another byte of form slot #%d's record changed" % r0["hack_id"], lambda b: b.__setitem__(nb, (b[nb] + 1) & 0xFF)),
               ("a byte outside the stats table", lambda b: b.__setitem__(0x1000, b[0x1000] ^ 1)),
               ("the CM_NO_LEGACY_FORMS control build", None)]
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
