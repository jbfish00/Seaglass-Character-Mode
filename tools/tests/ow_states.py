"""The player's own look in every state (bike / ride, surf, underwater, field move, fishing, watering...), 2026-12-25.

Used by verify_artifacts.py. Expected values are LITERALS (the stock player's graphics ids, read off the base ROM once by
../game_plans/art_gaps_2026-12-25/gbc_style/mapscan.py) and the vendored art, never the builder's own tables."""
import struct

DIVE_TAG, NO_TAG = 0x1115, 0x11FF
STATE_NAMES = ("foot", "ride", "mach", "surf", "under", "field", "fish", "water", "deco")
FRAMES = dict(ride=27, mach=9, surf=12, under=9, field=5, fish=12, water=9, deco=1)
BRENDAN = (0, 63, 1, 2, 111, 3, 137, 191, 193)
MAY = (89, 91, 90, 92, 112, 93, 138, 192, 194)
IDS = [(i, k) for k in range(9) for i in (BRENDAN[k], MAY[k])]
NATIVES = {"Brendan": BRENDAN, "May": MAY}


def check(orig, patched, owp, chars, sheets, table, natives):
    """[(label, ok, detail)]: the id list, then every state's info / frames / palette for every character."""
    R = lambda a: a - 0x08000000
    u32 = lambda rom, a: struct.unpack_from("<I", rom, R(a))[0]
    n = len(chars)
    ids = IDS
    want = b"".join(struct.pack("<HH", i, k) for i, k in ids) + b"\xFF" * 4
    out = []
    lits = {struct.unpack_from("<I", patched, R(owp.OW_CODE_ADDR) + o)[0] for o in range(0, 0x140, 4)}
    hits = [v for v in lits if 0x08000000 <= v < 0x08000000 + len(patched) - len(want)
            and bytes(patched[R(v):R(v) + len(want)]) == want]
    out.append((f"player states: the hook's id list is the {len(ids)} stock player ids, each with its state", len(hits) == 1, f"{hits}"))
    bad, seen = [], 0
    for ci, c in enumerate(chars):
        name = c["character"]
        foot = u32(patched, table + 4 * ci)
        if foot == 0 and not c.get("hidden") and (name in natives or name in sheets):
            bad.append(f"{name}/foot")       # nothing to compare the other states with
            continue
        for k, st in enumerate(STATE_NAMES):
            p = u32(patched, table + 4 * (n * k + ci))
            if c.get("hidden") or (name not in natives and name not in sheets):
                ok = p == 0
            elif name in natives:
                ok = p == u32(orig, owp.INFO_TABLE + 4 * natives[name][k])
            elif st == "foot":
                ok = p != 0
            else:
                e = sheets[name]
                a, cnt = e.get("actions", {}).get(st, (0, 0))
                raw = (owp.SHEETS / f"{e['stem']}_act.4bpp").read_bytes()
                stock = u32(orig, owp.INFO_TABLE + 4 * next(i for i, s in ids if s == k))
                ok = p != 0 and cnt == FRAMES[st]
                if ok:
                    tag, refl, size, w, h = struct.unpack_from("<HHHhh", patched, R(p) + 2)
                    ok = ((size, w, h) == (512, 32, 32) and u32(patched, p + 0x18) == u32(orig, stock + 0x18)
                          and tag == (DIVE_TAG if st == "under" else struct.unpack_from("<H", patched, R(foot) + 2)[0])
                          and (refl == NO_TAG) == (struct.unpack_from("<H", orig, R(stock) + 4)[0] == NO_TAG))
                    im = u32(patched, p + 0x1C)
                    for f in range(cnt):
                        d, sz = struct.unpack_from("<II", patched, R(im) + 8 * f)
                        ok = ok and sz == 512 and bytes(patched[R(d):R(d) + 512]) == raw[(a + f) * 512:(a + f + 1) * 512]
                        seen += 1
            if not ok:
                bad.append(f"{name}/{st}")
    out.append((f"player states: every offered character's ride, surf, dive, field-move, fishing and watering frames are its own "
                f"sheet, in its own palette ({seen} frames)", not bad and seen > 0, ", ".join(bad[:5])))
    return out
