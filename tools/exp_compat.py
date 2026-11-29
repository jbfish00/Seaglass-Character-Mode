#!/usr/bin/env python3
"""Pokemon Legacy TM / tutor compatibility + egg moves (user rulings 2026-11-28, 1 + 2) for pokeemerald-expansion binaries
(expansion-kit: Spirits 1.13.1, Dreamstone 1.11.2; Lazarus 1.9.4 and Seaglass 1.9.2 carry a copy: keep them identical).
Add-only: a move is only ever appended to a species' teachable / egg list.

Every expansion 1.9-1.13 gSpeciesInfo record holds three list pointers back to back (include/pokemon.h): levelUpLearnset,
teachableLearnset (u16 moves ended by MOVE_UNAVAILABLE 0xFFFF; what CanLearnTeachableMove reads for TMs, HMs and tutors)
and eggMoveLearnset (same format; GetEggMovesBySpecies copies it unbounded into its callers' EGG_MOVES_ARRAY_COUNT = 19
buffers, so EGG_CAP = 19 and a list already that long gets nothing more).
- teachable: the move must be one the hack teaches at all; a binary has no TM / tutor table to read, so "taught" = the
  move is in at least one species' teachable list in the base ROM (the rule d9 used for Soul Gold). Untaught rows: counted.
- egg: a row goes to its species' hatch species (GetEggSpecies: up to 5 passes of 'the smallest species with an evolution
  into this one', read from the ROM being patched, i.e. after Legacy).
Lists are shared (forms, the None lists): every edited list is a new copy; species sharing the old pointer AND the same
name (the form sharers, as legacypatch's share_key) follow the new copy, nobody else does.

geom = dict(table, stride, teach_off, egg_off, name_off, evo_off, evo_entry, n_species)."""
import struct

GBA = 0x08000000
END = 0xFFFF
EGG_CAP = 19


def u32(rom, a):
    return struct.unpack_from("<I", rom, a - GBA)[0]


def isptr(p):
    return GBA <= p < 0x0A000000


def read_list(rom, p, limit=4000):
    out = []
    while True:
        m = struct.unpack_from("<H", rom, p - GBA + 2 * len(out))[0]
        if m == END:
            return out
        out.append(m)
        assert len(out) < limit, "list at %#x has no end" % p


def rec(g, sp):
    return g["table"] + g["stride"] * sp


def name(rom, g, sp):
    a = rec(g, sp) + g["name_off"] - GBA
    return bytes(rom[a:a + 12])


def ptr(rom, g, sp, field):
    return u32(rom, rec(g, sp) + g[field])


def taught_moves(rom, g):
    out = set()
    seen = set()
    for sp in range(g["n_species"]):
        p = ptr(rom, g, sp, "teach_off")
        if isptr(p) and p not in seen:
            seen.add(p)
            out.update(read_list(rom, p))
    return out


def hatch_fn(rom, g):
    pre = {}
    for j in range(1, g["n_species"]):
        p = ptr(rom, g, j, "evo_off")
        if not isptr(p):
            continue
        k = 0
        while True:
            m, _, t = struct.unpack_from("<HHH", rom, p - GBA + g["evo_entry"] * k)
            if m == END or k > 32:
                break
            pre.setdefault(t, j)
            k += 1

    def f(s):
        for _ in range(5):
            if s not in pre:
                break
            s = pre[s]
        return s
    return f


def plan(rom, rows, g, taught=None):
    """{field: {species: new list}} + report. `taught` = the base ROM's taught set (computed here if None)."""
    taught = taught_moves(rom, g) if taught is None else taught
    hatch = hatch_fn(rom, g)
    new = {"teach_off": {}, "egg_off": {}}
    rep = dict(teach_set=0, teach_present=0, teach_untaught=0, egg_add=0, egg_present=0, egg_capped=0, egg_remapped=0,
               egg_new_species=0, untaught_moves={}, egg_capped_rows=[])
    for c in rows["teachable"]:
        if c["move_id"] not in taught:
            rep["teach_untaught"] += 1
            rep["untaught_moves"][c["move"]] = rep["untaught_moves"].get(c["move"], 0) + 1
            continue
        s = c["hack_id"]
        cur = new["teach_off"].get(s)
        if cur is None:
            p = ptr(rom, g, s, "teach_off")
            cur = new["teach_off"][s] = read_list(rom, p) if isptr(p) else []
        if c["move_id"] in cur:
            rep["teach_present"] += 1
        else:
            cur.append(c["move_id"])
            rep["teach_set"] += 1
    for c in rows["egg"]:
        s = hatch(c["hack_id"])
        rep["egg_remapped"] += s != c["hack_id"]
        cur = new["egg_off"].get(s)
        if cur is None:
            p = ptr(rom, g, s, "egg_off")
            cur = new["egg_off"][s] = read_list(rom, p) if isptr(p) else []
            rep["egg_new_species"] += not cur
        if c["move_id"] in cur:
            rep["egg_present"] += 1
        elif len(cur) >= EGG_CAP:
            rep["egg_capped"] += 1
            rep["egg_capped_rows"].append("%s %s" % (c["species"], c["move"]))
        else:
            cur.append(c["move_id"])
            rep["egg_add"] += 1
    # drop species whose list did not change (all rows present / capped)
    for f in new:
        for s in [s for s, l in new[f].items() if isptr(ptr(rom, g, s, f)) and l == read_list(rom, ptr(rom, g, s, f))]:
            del new[f][s]
    rep["untaught_moves"] = sorted(rep["untaught_moves"].items(), key=lambda kv: -kv[1])
    return new, rep


def followers(rom, g, s, field):
    """s plus every species sharing s's old pointer under the same name (its form sharers)."""
    p, nm = ptr(rom, g, s, field), name(rom, g, s)
    return [s] + [t for t in range(g["n_species"]) if t != s and ptr(rom, g, t, field) == p and name(rom, g, t) == nm]


def apply(rom, rows, g, alloc, taught=None):
    """Writes the new lists through alloc(bytes) -> address and repoints; returns the report (+ per-field counts)."""
    new, rep = plan(rom, rows, g, taught)
    writes = []
    for f, per in new.items():
        for s in sorted(per):
            a = alloc(struct.pack("<%dH" % (len(per[s]) + 1), *per[s], END))
            for t in followers(rom, g, s, f):
                writes.append((rec(g, t) + g[f], a))
    for at, a in writes:
        struct.pack_into("<I", rom, at - GBA, a)
    rep.update(teach_lists=len(new["teach_off"]), egg_lists=len(new["egg_off"]), pointers=len(writes))
    return rep


def verify(control, built, rows, g, block, block_end, taught):
    """Failures: every species' teachable / egg list in the built ROM = control's + the plan (read through its pointers);
    a changed pointer points into [block, block_end); an unchanged list keeps its pointer; no egg list past EGG_CAP unless
    it is the hack's own."""
    bad = []
    new, _ = plan(control, rows, g, taught)
    want_ptr = {}
    for f, per in new.items():
        for s in per:
            for t in followers(control, g, s, f):
                want_ptr[(f, t)] = per[s]
    for f in ("teach_off", "egg_off"):
        for sp in range(g["n_species"]):
            pc, pb = ptr(control, g, sp, f), ptr(built, g, sp, f)
            if (f, sp) in want_ptr:
                if not (block <= pb < block_end):
                    bad.append("%s species %d: pointer %#x not in the compat block" % (f, sp, pb))
                elif read_list(built, pb) != want_ptr[(f, sp)]:
                    bad.append("%s species %d: list %s.. (want %s..)" % (f, sp, read_list(built, pb)[-3:], want_ptr[(f, sp)][-3:]))
            elif pb != pc:
                bad.append("%s species %d: pointer moved with no change (%#x -> %#x)" % (f, sp, pc, pb))
            if f == "egg_off" and isptr(pb) and len(read_list(built, pb)) > EGG_CAP and pb != pc:
                bad.append("egg species %d: a rewritten list longer than %d" % (sp, EGG_CAP))
            if len(bad) > 20:
                return bad
    return bad
