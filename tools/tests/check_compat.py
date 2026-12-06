#!/usr/bin/env python3
"""Static check of the Legacy TM / tutor compatibility + egg-move tier (2026-11-29) in build/<hack>_cm.gba, read back
through the built ROM's gSpeciesInfo pointers (one file in Lazarus and Seaglass: constants come from tools/legacy.py).

usage: python3 tools/tests/check_compat.py [--no-tamper]
Needs build/<hack>_cm_nocompat.gba (CM_NO_COMPAT=1 python3 tools/inject_character_mode.py: the same build without it).
Pass = exp_compat.verify(control, built): every species' teachable and egg list = control's + the rows' plan (taught
moves only; egg rows on the hatch species, cap 19), every rewritten list in legacy.COMPAT_BLOCK, every other pointer
unchanged; every byte that differs from the control is one of those pointer fields or in the block; the build's
compat_report.json counts equal EXPECT (pinned from the first build).
Tampers (each must fail): an added teachable move dropped, a control teachable move dropped, an untouched species'
teachable pointer moved, an added egg move dropped, an egg list grown past 19, a form sharer left on the old egg list
(where one exists), a stray byte, the control ROM itself."""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import legacy, exp_compat as EC

GBA = 0x08000000
HACK = legacy.CONTROL.name.split("_cm_")[0]
EXPECT = {      # pinned 2026-11-29 from the first build
    "lazarus": dict(teach_set=222, teach_present=142, teach_untaught=170, egg_add=813, egg_present=15, egg_capped=89,
                    egg_remapped=12, egg_new_species=5, teach_lists=137, egg_lists=135, pointers=307),
    "seaglass": dict(teach_set=235, teach_present=195, teach_untaught=260, egg_add=875, egg_present=25, egg_capped=134,
                     egg_remapped=53, egg_new_species=10, teach_lists=155, egg_lists=169, pointers=347),
}[HACK]
BLOCK, BLOCK_END = legacy.COMPAT_BLOCK, legacy.COMPAT_BLOCK_END


def check(ctl, built, rep, rows, g, taught):
    bad = EC.verify(ctl, built, rows, g, BLOCK, BLOCK_END, taught)
    fields = {EC.rec(g, sp) + g[f] - GBA + k for sp in range(g["n_species"]) for f in ("teach_off", "egg_off") for k in range(4)}
    stray = [o for o in range(len(built)) if built[o] != ctl[o] and o not in fields and not (BLOCK - GBA <= o < BLOCK_END - GBA)]
    if stray:
        bad.append("bytes outside the compat edits differ from control at %s" % [hex(o + GBA) for o in stray[:5]])
    got = {k: (rep or {}).get(k) for k in EXPECT}
    if got != EXPECT:
        bad.append("report counts %s (want %s)" % (got, EXPECT))
    return bad


def main():
    built = bytearray((ROOT / "build" / ("%s_cm.gba" % HACK)).read_bytes())
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_solo                          # Solo Mode (2026-12-05) is newer: the shipping ROM with Solo undone
    built = check_solo.solo_off_view(built)
    bp_ = ROOT / "build" / ("%s_cm.gba" % HACK)
    if not legacy.CONTROL_COMPAT.exists() or legacy.CONTROL_COMPAT.stat().st_mtime < bp_.stat().st_mtime:
        # a control older than the build is another tree (2026-11-29: the form tier landed after it): rebuild it
        import os, subprocess
        subprocess.run([sys.executable, "-I", str(ROOT / "tools/inject_character_mode.py")], cwd=ROOT,
                       env=dict(os.environ, CM_NO_COMPAT="1"), check=True, capture_output=True)
    ctl = bytearray(legacy.CONTROL_COMPAT.read_bytes())
    rep = json.loads((ROOT / "build/compat_report.json").read_text())
    rows = json.loads(legacy.COMPAT_PATH.read_text())
    g = legacy.compat_geom()
    taught = legacy.compat_taught()
    bad = check(ctl, built, rep, rows, g, taught)
    for b in bad:
        print("FAIL", b)
    print("compat: %s teachable adds, %s egg moves added (%s capped), %s pointers; %d failures (want 0)" % (
        rep.get("teach_set"), rep.get("egg_add"), rep.get("egg_capped"), rep.get("pointers"), len(bad)))
    rc = int(bool(bad))
    if "--no-tamper" in sys.argv:
        sys.exit(rc)
    new, _ = EC.plan(ctl, rows, g, taught)
    ts = min(new["teach_off"])
    tp = EC.ptr(built, g, ts, "teach_off")
    tl = EC.read_list(built, tp)
    e1 = min(new["egg_off"])
    ep = EC.ptr(built, g, e1, "egg_off")
    el = EC.read_list(built, ep)
    sharers = [s for s in sorted(new["egg_off"]) if len(EC.followers(ctl, g, s, "egg_off")) > 1]
    untouched = next(s for s in range(1, g["n_species"]) if s not in new["teach_off"] and EC.isptr(EC.ptr(ctl, g, s, "teach_off"))
                     and all(s not in EC.followers(ctl, g, t, "teach_off") for t in new["teach_off"]))

    def setp(r, sp, f, v):
        struct.pack_into("<I", r, EC.rec(g, sp) + g[f] - GBA, v)

    def t_moved(r):
        q = EC.ptr(r, g, untouched, "teach_off")
        lst = EC.read_list(r, q)
        dst = BLOCK_END - 0x100 - 2 * len(lst) & ~3
        r[dst - GBA:dst - GBA + 2 * len(lst) + 2] = struct.pack("<%dH" % (len(lst) + 1), *lst, EC.END)
        setp(r, untouched, "teach_off", dst)

    def t_grow(r):
        lst = el + [1] * (EC.EGG_CAP + 1 - len(el))
        dst = BLOCK_END - 0x400
        r[dst - GBA:dst - GBA + 2 * len(lst) + 2] = struct.pack("<%dH" % (len(lst) + 1), *lst, EC.END)
        setp(r, e1, "egg_off", dst)

    tampers = [("an added teachable move dropped (species %d)" % ts,
                lambda r: struct.pack_into("<H", r, tp - GBA + 2 * (len(tl) - 1), EC.END)),
               ("a control teachable move dropped (species %d)" % ts, lambda r: struct.pack_into("<H", r, tp - GBA, tl[-1])),
               ("an untouched species' teachable pointer moved (species %d)" % untouched, t_moved),
               ("an added egg move dropped (species %d)" % e1,
                lambda r: struct.pack_into("<H", r, ep - GBA + 2 * (len(el) - 1), EC.END)),
               ("an egg list grown past %d (species %d)" % (EC.EGG_CAP, e1), t_grow)]
    if sharers:
        es = sharers[0]
        f2 = [t for t in EC.followers(ctl, g, es, "egg_off") if t != es][0]
        tampers.append(("a form sharer's egg pointer left on the old list (species %d of %d)" % (f2, es),
                        lambda r: setp(r, f2, "egg_off", EC.ptr(ctl, g, f2, "egg_off"))))
    tampers += [("a stray byte outside the compat edits", lambda r: r.__setitem__(0x1000, r[0x1000] ^ 1)),
                ("the CM_NO_COMPAT control build", None)]
    ok = 0
    for name, fn in tampers:
        t = bytearray(ctl) if fn is None else bytearray(built)
        if fn:
            fn(t)
        f = check(ctl, t, rep, rows, g, taught)
        print("caught" if f else "MISSED", name, len(f))
        ok += bool(f)
    print("negative controls: %d/%d" % (ok, len(tampers)))
    sys.exit(rc | (ok != len(tampers)))


if __name__ == "__main__":
    main()
