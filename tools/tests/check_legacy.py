#!/usr/bin/env python3
"""Static check of the Pokemon Legacy balance pass (2026-11-28) in build/seaglass_cm.gba.

usage: python3 tools/tests/check_legacy.py [--no-tamper]
Needs build/seaglass_cm_nolegacy.gba (CM_NO_LEGACY=1 python3 tools/inject_character_mode.py: the same build without Legacy).
Pass =
  - the build's legacy_report.json counts equal tools/legacy.py EXPECT;
  - legacypatch.verify(control, built) (move rows excluded: tools/tests/check_move_best.py composes them): every stats /
    ability row reads its new value and nothing else in the species records changed, every evolution list = control's
    list + the slice's rows, every touched learnset = control's list + the slice (cap applied), every untouched learnset
    reads the same, touched lists sorted by level;
  - built == control everywhere except the move table, the species table, the Legacy block and the evolution / learnset
    words Legacy edits in place.
Controls (each must fail): a stat reverted, an ability reverted, a lowered evolution put back, an added evolution's list
pointer put back, a learnset level changed in the block, a stray byte outside the spans, the control ROM itself."""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import legacy, legacypatch as LP
import inject_character_mode as inj

GBA = 0x08000000
SL = json.loads(legacy.SL_PATH.read_text())


def spans(g):
    mt = inj.MOVE_TABLE - GBA
    nm = max(r["hack_move_id"] for r in SL["moves"]) + 1
    st = g["stats_at"] - GBA
    return [(mt, mt + inj.MOVE_GEOM["stride"] * max(nm, 1000)), (st, st + g["stats_stride"] * g["n_species"]),
            (legacy.LEGACY_BLOCK - GBA, legacy.LEGACY_BLOCK_END - GBA)]


def inplace(ctl, g):
    out = set()
    S, R = g["stats_at"] - GBA, g["stats_stride"]
    EO, EN = g["evo_list"]["field_off"], g["evo_list"]["entry"]
    for r in SL["evo"]:
        if r["kind"] == "lower":
            p = struct.unpack_from("<I", ctl, S + R * r["hack_id"] + EO)[0]
            for k, e in enumerate(LP.read_evo_list(ctl, p, EN)[0]):
                if e[0] == SL["evo_methods"]["level"] and e[1] == r["from"]:
                    out.add((p - GBA + EN * k + 2) & ~3)
    for r in SL["learn_adds"] + SL["learn_earlier"]:
        p = struct.unpack_from("<I", ctl, g["learn_ptrs"] - GBA + R * r["hack_id"])[0]
        _, ln = LP.read_learnset(ctl, p, "u16u16")
        out.update(range((p - GBA) & ~3, p - GBA + ln + 4, 4))
    return out


def check(ctl, built, rep):
    if not rep:
        return ["no legacy report"]
    bad = []
    got = dict(moves=rep["moves"], stats=rep["stats"], abilities=rep["abilities"], evo_lower=rep["evo_lower"],
               evo_add=rep["evo_add"], learn_species=rep["learn_species"], capped=len(rep["learn_capped"]))
    if got != legacy.EXPECT:
        bad.append("report counts %s (want %s)" % (got, legacy.EXPECT))
    g = legacy.geom(ctl)
    bad += LP.verify(ctl, built, dict(SL, moves=[]), g)
    sp, ok = spans(g), inplace(ctl, g)
    d = [o for o in range(0, len(ctl), 4) if ctl[o:o + 4] != built[o:o + 4] and o not in ok
         and not any(a <= o < b for a, b in sp)]
    if d:
        bad.append("%d words differ outside the move table / species table / Legacy block (first %#x)" % (len(d), d[0] + GBA))
    return bad


def main():
    out = ROOT / "build"
    # the compat tier (2026-11-29, tools/tests/check_compat.py) stacks on Legacy: its bytes are put back to the
    # CM_NO_COMPAT control's values so this check sees the Legacy release's species records
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_solo                          # Solo Mode (2026-12-05) is newer: the shipping ROM with Solo undone
    _ship = check_solo.solo_off_view((out / "seaglass_cm.gba").read_bytes())
    built = legacy.compat_off_view(bytearray(_ship)) if legacy.CONTROL_COMPAT.exists() else bytearray(_ship)
    # the form tier (2026-11-29, check_forms.py): its stat bytes put back to their `from` (only where they read `to`)
    built = LP.forms_off_view(built, legacy.forms_rows(), legacy.geom(bytes(built)))
    ctl = bytes(legacy.CONTROL.read_bytes())
    # the move-effects tier (2026-12-03, check_effects.py owns it): a changed effect array lives in the move-array pool,
    # outside the move table; put the array the built record points at back to the control's bytes there
    fx = ROOT / "tools/character_mode/legacy_effects.json"
    if fx.exists():
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        from check_move_best import TABLE, GEOM
        for x in json.load(fx.open())["rows"]:
            if x["array_to"] != x["array_from"]:
                p = struct.unpack_from("<I", built, TABLE + GEOM["stride"] * x["hack_move_id"] + GEOM["effptr"])[0] - GBA
                if 0 <= p < len(built):
                    n = len(x["array_to"]) // 2
                    built[p:p + n] = ctl[p:p + n]
    rep = json.loads((out / "legacy_report.json").read_text())
    bad = check(ctl, built, rep)
    for b in bad[:20]:
        print("FAIL", b)
    print("legacy rows: %d stats, %d abilities, %d evolution rows, %d learnset species; %d failures (want 0)" % (
        len(SL["stats"]), len(SL["abilities"]), len(SL["evo"]), legacy.EXPECT["learn_species"], len(bad)))
    rc = 1 if bad else 0
    if "--no-tamper" in sys.argv:
        sys.exit(rc)
    g = legacy.geom(ctl)
    S, R = g["stats_at"] - GBA, g["stats_stride"]
    EO, EN = g["evo_list"]["field_off"], g["evo_list"]["entry"]
    st, ab = SL["stats"][len(SL["stats"]) // 2], SL["abilities"][len(SL["abilities"]) // 2]
    lo = next(r for r in SL["evo"] if r["kind"] == "lower")
    ad = next(r for r in SL["evo"] if r["kind"] == "add" and not any(r["species"] + " -> " in x for x in rep["evo_skipped"]))

    def t_stat(t):
        t[S + R * st["hack_id"] + LP.STAT_KEYS.index(st["field"])] = st["from"]

    def t_abil(t):
        struct.pack_into("<H", t, S + R * ab["hack_id"] + (28 if ab["slot"] == 3 else 24 + 2 * (ab["slot"] - 1)), ab["from_id"])

    def t_lower(t):
        p = struct.unpack_from("<I", t, S + R * lo["hack_id"] + EO)[0] - GBA
        k = 0
        while struct.unpack_from("<HH", t, p + EN * k) != (SL["evo_methods"]["level"], lo["to"]):
            k += 1
        struct.pack_into("<H", t, p + EN * k + 2, lo["from"])

    def t_add(t):
        o = S + R * ad["hack_id"] + EO
        t[o:o + 4] = ctl[o:o + 4]

    def t_learn(t):
        sp = next(r["hack_id"] for r in SL["learn_adds"])
        p = struct.unpack_from("<I", t, g["learn_ptrs"] - GBA + R * sp)[0] - GBA
        struct.pack_into("<H", t, p + 2, struct.unpack_from("<H", t, p + 2)[0] + 1)

    def t_stray(t):
        t[inj.MOVE_TABLE - GBA - 0x100] ^= 0x01

    ok = n = 0
    for name, fn in [("a stat reverted (%s %s)" % (st["species"], st["field"]), t_stat),
                     ("an ability reverted (%s slot %d)" % (ab["species"], ab["slot"]), t_abil),
                     ("a lowered evolution put back (%s -> %s)" % (lo["species"], lo["target"]), t_lower),
                     ("an added evolution's pointer put back (%s -> %s)" % (ad["species"], ad["target"]), t_add),
                     ("a learnset level changed in the block", t_learn), ("a stray byte outside the spans", t_stray),
                     ("the control ROM itself", None)]:
        t = bytearray(ctl) if fn is None else bytearray(built)
        if fn:
            fn(t)
        f = check(ctl, t, rep)
        print("caught" if f else "MISSED", name, len(f))
        ok += bool(f)
        n += 1
    print("negative controls: %d/%d" % (ok, n))
    sys.exit(rc | (ok != n))


if __name__ == "__main__":
    main()
