"""Pokemon Legacy balance pass for Gen III-derived binary hacks (vanilla FR / EM / RS kits, ROWE 2).

Source: game_plans/legacy_balance_2026-11-26 (RULES.md, FINAL_DECISIONS.json). Each hack repo keeps its slice as
tools/character_mode/legacy_changes.json (= slices/legacy_<hack>.json) so the build doesn't depend on the workspace folder.
This file is shared: the same copy lives in vanilla-fr-kit, vanilla-em-kit, vanilla-rs-kit, ROWE2, expansion-kit,
Lazarus and Seaglass (diff before editing; 2026-11-28: + the pokeemerald-expansion layout, record-embedded pointers).

apply(rom, slice_, geom, alloc, item_usable=None) -> report. Every edit asserts the value it replaces (the slice's `from`),
so a wrong table address or a stale slice fails the build instead of writing garbage. Move rows are NOT handled here: they
use movepatch.apply (same row schema as move_changes.json, applied after it so the `from` values stack).

geom keys
  n_species
  stats_at, stats_stride, stats_width (1: u8, 2: u16)  stat order HP Atk Def Spe SpA SpD at the record start
  abil_off, abil_width, hidden_off (None for a 2-slot engine)  ability slots inside the same record
  learn_ptrs (CPU address of the per-species pointer array), learn_fmt ('packed' u16 lvl<<9|move, or 'u16u16' {move,lvl})
  evo_at, evo_slots (entries per species), evo entry = {u16 method, u16 param, u16 target, u16 0}
  kit_evo (optional): [(species, method, param, target)] the kit itself wrote into the evolution table before this call
  learn_ptr_stride (optional, default 4): bytes between consecutive species' learnset pointers. pokeemerald-expansion keeps
    the pointer inside the species record: learn_ptrs = record table + the field's offset, learn_ptr_stride = the record
    stride. A species whose pointer is not a ROM address (an unused slot) is skipped everywhere.
  share_key (optional): sp -> key (the species name). When a changed species' old list is shared, the sharers with the
    same key (cosmetic forms) are pointed at the new list too; other sharers keep the old one.
  evo_list (optional): dict(field_off, entry) for engines whose evolutions are per-species lists behind a pointer in the
    species record (pokeemerald-expansion): entries {u16 method, u16 param, u16 target, ...} of `entry` bytes, ending at
    method 0xFFFF. 'lower' edits the entry in place; 'add' copies the list + the new entry (rest zero, e.g. a NULL params
    pointer) + the old terminator to `alloc` and repoints. evo_at / evo_slots are not used then.
  in_place (optional, default True): False = every rewritten list goes to `alloc` (ROWE 2 copies only its table spans
    and the tail into the shipped ROM, so an in-place rewrite would be lost)
  max_list (optional): longest learnset the hack is known to handle (ROWE 2: 45, its own longest). A list that would grow
    past it drops its highest-level ADDED moves (never the hack's own) and reports them in learn_capped.
alloc(bytes) -> CPU address of a copy placed in a verified-free window (the kit's own allocator).
item_usable(item_id) -> bool: whether the hack lets the player use that item on a party mon as an evolution item. An
  `item` (use-item) evolution add whose item is not usable would be a dead route, so it is skipped and reported, never written
  (every hack here already has a solo route for its trade evolutions: game_plans memory trade-evo-alternates).

Learnsets (pokefirered/pokeemerald/pokeruby, checked 2026-11-28): every reader walks to the terminator except the relearner
helpers (GetMoveRelearnerMoves, GetNumberOfRelearnableMoves, GetLevelUpMovesBySpecies), which stop after 20 entries and so
can't overflow; the kits' CM_RelearnerMoves replaces them with a walker capped at its buffer. GiveBoxMonInitialMoveset stops at
the first entry above the mon's level, so every rewritten list is stably sorted by level. Lists that keep their length are
rewritten in place when no other species shares the pointer; longer ones are copied to `alloc` and the pointer repointed.
"""
import struct

GBA = 0x08000000
STAT_KEYS = ['hp', 'attack', 'defense', 'speed', 'specialAttack', 'specialDefense']
PACKED_MAX_MOVE, PACKED_MAX_LEVEL = 0x1FF, 0x7F


def _u16(rom, o):
    return struct.unpack_from('<H', rom, o)[0]


def _u32(rom, o):
    return struct.unpack_from('<I', rom, o)[0]


SCAN = 80         # the extractor's bound (learn_gba.py parse maxn): no terminator within it = a damaged list


def _damaged_prefix(words):
    """Valid prefix of a packed list with no terminator: up to the first word with a 0xFF byte (a half-overwritten
    terminator, e.g. SWSHENG Slowking `ff c2`), a move id 0, or a return to level <= 1 after higher levels (the next
    structure, e.g. SWSHENG Accelgor)."""
    out, top = [], 0
    for w in words:
        lv, m = w >> 9, w & 0x1FF
        if (w & 0xFF) == 0xFF or (w >> 8) == 0xFF or m == 0 or (top > 1 and lv <= 1):
            break
        out.append((lv, m))
        top = max(top, lv)
    return out


def read_learnset(rom, ptr, fmt, with_broken=False):
    """[(level, move)] in ROM order + the byte length incl. the terminator (the prefix length for a damaged list).
    A list with no terminator within SCAN entries (SWSHENG ships several: the game reads junk past their end) is returned
    as _damaged_prefix; with_broken=True adds a third value, True for those."""
    o = ptr - GBA
    if fmt == 'packed':
        words = [_u16(rom, o + 2 * i) for i in range(SCAN + 1)]
        if 0xFFFF in words:
            n = words.index(0xFFFF)
            out, ln, br = [(w >> 9, w & 0x1FF) for w in words[:n]], 2 * n + 2, False
        else:
            out = _damaged_prefix(words)
            ln, br = 2 * len(out), True
    elif fmt == 'u16u16':
        out = []
        for i in range(SCAN + 1):
            m, lv = struct.unpack_from('<HH', rom, o + 4 * i)
            if m == 0xFFFF:
                break
            out.append((lv, m))
        else:
            raise AssertionError("u16u16 learnset at %#x: no terminator in %d entries" % (ptr, SCAN))
        ln, br = 4 * len(out) + 4, False
    else:
        raise ValueError(fmt)
    return (out, ln, br) if with_broken else (out, ln)


def _lp(geom, sp):
    """File offset of species sp's learnset pointer."""
    return geom['learn_ptrs'] - GBA + geom.get('learn_ptr_stride', 4) * sp


def _isptr(v):
    return GBA <= v < GBA + 0x2000000


def read_evo_list(rom, ptr, entry):
    """[(method, param, target, raw entry bytes)] up to (not incl.) the 0xFFFF terminator, + the terminator's raw bytes."""
    o, out = ptr - GBA, []
    while True:
        m, pa, t = struct.unpack_from('<HHH', rom, o + entry * len(out))
        raw = bytes(rom[o + entry * len(out):o + entry * (len(out) + 1)])
        if m == 0xFFFF:
            return out, raw
        out.append((m, pa, t, raw))
        assert len(out) < 32, "evolution list at %#x: no terminator" % ptr


def _evo_ok(rom, ptr, entry):
    try:
        read_evo_list(rom, ptr, entry)
        return True
    except (AssertionError, struct.error):
        return False


def encode_learnset(lst, fmt):
    if fmt == 'packed':
        for lv, m in lst:
            assert m <= PACKED_MAX_MOVE and lv <= PACKED_MAX_LEVEL, (lv, m)
        return b''.join(struct.pack('<H', lv << 9 | m) for lv, m in lst) + b'\xFF\xFF'
    return b''.join(struct.pack('<HH', m, lv) for lv, m in lst) + b'\xFF\xFF\x00\x00'


def new_learnsets(rom, slice_, geom, with_broken=False):
    """species -> new [(level, move)] list (only species the slice touches), after `earlier` then `adds`, stably sorted."""
    fmt = geom['learn_fmt']
    by = {}
    for r in slice_['learn_earlier'] + slice_['learn_adds']:
        by.setdefault(r['hack_id'], None)
    out, broken, added = {}, set(), set()
    for sp in by:
        lst, _, br = read_learnset(rom, _u32(rom, _lp(geom, sp)), fmt, with_broken=True)
        out[sp] = list(lst)
        if br:
            broken.add(sp)
    for r in slice_['learn_earlier']:
        lst = out[r['hack_id']]
        hit = [i for i, (lv, m) in enumerate(lst) if m == r['move_id'] and lv == r['from']]
        assert hit, "learnset %s (%d): no %s at L%d (stale slice or wrong table)" % (
            r['species'], r['hack_id'], r['move'], r['from'])
        lv, m = lst[hit[0]]
        lst[hit[0]] = (r['to'], m)
    for r in slice_['learn_adds']:
        lst = out[r['hack_id']]
        have = [i for i, (lv, m) in enumerate(lst) if m == r['move_id']]
        if have:
            # only a damaged list can disagree with the slice (the extractor saw it as empty): keep the earlier level
            assert r['hack_id'] in broken, "learnset %s: %s is already listed (slice says add)" % (r['species'], r['move'])
            i = have[0]
            lst[i] = (min(lst[i][0], r['level']), r['move_id'])
            continue
        lst.append((r['level'], r['move_id']))
        added.add((r['hack_id'], r['move_id']))
    capped = []
    for sp, lst in out.items():
        lst.sort(key=lambda e: e[0])      # stable: same-level moves keep their order, adds after the hack's own
        cap = geom.get('max_list')
        while cap and len(lst) > cap:
            i = max(k for k, (lv, m) in enumerate(lst) if (sp, m) in added)
            capped.append((sp, lst[i][1], lst[i][0]))
            del lst[i]
    if with_broken:
        return out, broken, capped
    return out


def _add_skip(r, es, item_usable, level_id=None):
    """Why an evolution `add` row is not written (None = write it). es = [(method, param, target)] as they stand.
    The manifest already dropped adds the BASE game makes redundant; this also drops those a kit's own earlier edit made
    redundant (Light Platinum's trade alternates: Kadabra -> Alakazam at Lv36 beats Legacy's Lv42; King's Rock as a stone)."""
    for m, p, t in es:
        if t == r['target_id'] and m == r['method_id'] and (p == r['param'] or (m == level_id and p <= r['param'])):
            return "an equal-or-easier route is already there (method %d param %d)" % (m, p)
    if r['method'] == 'item' and item_usable is not None and not item_usable(r['param']):
        return "item %d not usable from the bag here" % r['param']
    if not any(e[0] == 0 for e in es):
        return "all %d evolution entries used (fixed per-species stride)" % len(es)
    return None


ALL_PARTS = ('stats', 'abilities', 'evo', 'learn')


def apply(rom, slice_, geom, alloc, item_usable=None, parts=ALL_PARTS):
    """parts: which table groups to write in this call (a kit whose own edits must come between them calls twice)."""
    rep = dict(stats=0, abilities=0, abilities_zeroed=0, evo_lower=0, evo_add=0, evo_skipped=[],
               learn_species=0, learn_in_place=0, learn_moved=0, learn_adds=0, learn_earlier=0, learn_bytes=0,
               evo_added_rows=[])
    ns = geom['n_species']
    if 'stats' not in parts:
        slice_ = dict(slice_, stats=[])
    if 'abilities' not in parts:
        slice_ = dict(slice_, abilities=[])
    if 'evo' not in parts:
        slice_ = dict(slice_, evo=[])

    # ---- base stats
    S, W = geom['stats_at'] - GBA, geom['stats_width']
    fmt = '<B' if W == 1 else '<H'
    for r in slice_['stats']:
        o = S + geom['stats_stride'] * r['hack_id'] + W * STAT_KEYS.index(r['field'])
        cur = struct.unpack_from(fmt, rom, o)[0]
        assert cur == r['from'], "stats %s %s: ROM %d, slice %d" % (r['species'], r['field'], cur, r['from'])
        assert 0 < r['to'] < (256 if W == 1 else 65536)
        struct.pack_into(fmt, rom, o, r['to'])
        rep['stats'] += 1

    # ---- abilities (slot 1/2 = abil_off + (slot-1)*width, slot 3 = hidden_off)
    AW = geom['abil_width']
    afmt = '<B' if AW == 1 else '<H'
    for r in slice_['abilities']:
        rec = S + geom['stats_stride'] * r['hack_id']
        if r['slot'] == 3:
            assert geom.get('hidden_off') is not None, "hidden-slot row in a 2-slot engine: %r" % r
            o = rec + geom['hidden_off']
        else:
            o = rec + geom['abil_off'] + AW * (r['slot'] - 1)
        cur = struct.unpack_from(afmt, rom, o)[0]
        assert cur == r['from_id'], "ability %s slot %d: ROM %d, slice %d (%s)" % (
            r['species'], r['slot'], cur, r['from_id'], r['from'])
        to = r['to_id']
        slot1 = struct.unpack_from(afmt, rom, rec + geom['abil_off'])[0]
        if r['slot'] == 2 and geom.get('hidden_off') is None and to == slot1:
            to = 0      # a single-ability species stores 0 in slot 2 (2-slot engines)
            rep['abilities_zeroed'] += 1
        struct.pack_into(afmt, rom, o, to)
        rep['abilities'] += 1

    # ---- evolutions
    E, NS = geom.get('evo_at', GBA) - GBA, geom.get('evo_slots', 0)
    level_id = slice_['evo_methods']['level']

    def ents(sp):
        b = E + sp * NS * 8
        return [(b + 8 * k,) + struct.unpack_from('<HHH', rom, b + 8 * k) for k in range(NS)]

    EL = geom.get('evo_list')
    for r in slice_['evo'] if EL else ():
        fo = S + geom['stats_stride'] * r['hack_id'] + EL['field_off']
        ptr = _u32(rom, fo)
        es, end = read_evo_list(rom, ptr, EL['entry'])
        if r['kind'] == 'lower':
            hit = [k for k, e in enumerate(es) if e[0] == level_id and e[1] == r['from']]
            assert len(hit) == 1, "evo %s -> %s: %d level-%d entries (want 1)" % (
                r['species'], r['target'], len(hit), r['from'])
            struct.pack_into('<H', rom, ptr - GBA + EL['entry'] * hit[0] + 2, r['to'])
            rep['evo_lower'] += 1
        elif r['kind'] == 'add':
            want = (r['slots_used'] + sum(1 for x in rep['evo_added_rows'] if x == r['hack_id'])
                    + sum(1 for e in geom.get('kit_evo', ()) if e[0] == r['hack_id']))
            assert len(es) == want, "evo %s: %d entries, want %d (slice %d + added + the kit's own)" % (
                r['species'], len(es), want, r['slots_used'])
            why = _add_skip(r, [e[:3] for e in es] + [(0, 0, 0)], item_usable, level_id)
            if why:
                rep['evo_skipped'].append("%s -> %s by %s (%s)" % (r['species'], r['target'], r['param_name'], why))
                continue
            assert r['target_id'] < ns
            new = struct.pack('<HHHH', r['method_id'], r['param'], r['target_id'], 0) + bytes(EL['entry'] - 8)
            a = alloc(b''.join(e[3] for e in es) + new + end)
            struct.pack_into('<I', rom, fo, a)
            rep['evo_add'] += 1
            rep['evo_added_rows'].append(r['hack_id'])
        else:
            raise ValueError(r['kind'])
    for r in slice_['evo'] if not EL else ():
        es = ents(r['hack_id'])
        if r['kind'] == 'lower':
            hit = [e for e in es if e[1] == level_id and e[2] == r['from']]
            assert len(hit) == 1, "evo %s -> %s: %d level-%d entries (want 1)" % (
                r['species'], r['target'], len(hit), r['from'])
            struct.pack_into('<H', rom, hit[0][0] + 2, r['to'])
            rep['evo_lower'] += 1
        elif r['kind'] == 'add':
            used = sum(1 for e in es if e[1])
            want = (r['slots_used'] + sum(1 for x in rep['evo_added_rows'] if x == r['hack_id'])
                    + sum(1 for e in geom.get('kit_evo', ()) if e[0] == r['hack_id']))
            assert used == want, "evo %s: %d entries used, want %d (slice %d + added + the kit's own)" % (
                r['species'], used, want, r['slots_used'])
            why = _add_skip(r, [e[1:] for e in es], item_usable, level_id)
            if why:
                rep['evo_skipped'].append("%s -> %s by %s (%s)" % (r['species'], r['target'], r['param_name'], why))
                continue
            free = [e for e in es if e[1] == 0]
            assert r['target_id'] < ns
            struct.pack_into('<HHHH', rom, free[0][0], r['method_id'], r['param'], r['target_id'], 0)
            rep['evo_add'] += 1
            rep['evo_added_rows'].append(r['hack_id'])
        else:
            raise ValueError(r['kind'])

    # ---- learnsets
    if 'learn' not in parts:
        del rep['evo_added_rows']
        return rep
    lf = geom['learn_fmt']
    ptr_users = {}
    for sp in range(ns):
        v = _u32(rom, _lp(geom, sp))
        if _isptr(v):
            ptr_users.setdefault(v, []).append(sp)
    key = geom.get('share_key')
    rep['learn_shared'] = 0
    new, broken, capped = new_learnsets(rom, slice_, geom, with_broken=True)
    rep['learn_repaired'] = sorted(broken)
    rep['learn_capped'] = capped
    for sp in sorted(new):
        ptr = _u32(rom, _lp(geom, sp))
        _, oldlen = read_learnset(rom, ptr, lf)
        b = encode_learnset(new[sp], lf)
        if len(b) == oldlen and len(ptr_users[ptr]) == 1 and sp not in broken and geom.get('in_place', True):
            rom[ptr - GBA:ptr - GBA + len(b)] = b
            rep['learn_in_place'] += 1
        else:
            a = alloc(b)
            struct.pack_into('<I', rom, _lp(geom, sp), a)
            if key:
                for o_sp in ptr_users[ptr]:
                    if o_sp != sp and o_sp not in new and key(o_sp) == key(sp):
                        struct.pack_into('<I', rom, _lp(geom, o_sp), a)
                        rep['learn_shared'] += 1
            rep['learn_moved'] += 1
            rep['learn_bytes'] += len(b)
        rep['learn_species'] += 1
    rep['learn_adds'] = len(slice_['learn_adds'])
    rep['learn_earlier'] = len(slice_['learn_earlier'])
    rep['learn_max_len'] = max((len(v) for v in new.values()), default=0)
    del rep['evo_added_rows']
    return rep


def verify(base, built, slice_, geom, item_usable=None, kit_evo=()):
    """Static check of a built ROM against its base: every stats / ability / evo row reads its new value, every touched
    learnset equals the expected list (from the BASE + slice), untouched species' learnsets and evo entries are unchanged,
    and every learnset is sorted by level. Returns a list of failures (empty = pass)."""
    bad = []
    ns, S, W = geom['n_species'], geom['stats_at'] - GBA, geom['stats_width']
    fmt = '<B' if W == 1 else '<H'
    for r in slice_['stats']:
        o = S + geom['stats_stride'] * r['hack_id'] + W * STAT_KEYS.index(r['field'])
        if struct.unpack_from(fmt, built, o)[0] != r['to']:
            bad.append("stats %s %s" % (r['species'], r['field']))
    AW = geom['abil_width']
    afmt = '<B' if AW == 1 else '<H'
    for r in slice_['abilities']:
        rec = S + geom['stats_stride'] * r['hack_id']
        o = rec + (geom['hidden_off'] if r['slot'] == 3 else geom['abil_off'] + AW * (r['slot'] - 1))
        v = struct.unpack_from(afmt, built, o)[0]
        slot1 = struct.unpack_from(afmt, built, rec + geom['abil_off'])[0]
        ok = v == r['to_id'] or (v == 0 and r['slot'] == 2 and geom.get('hidden_off') is None and slot1 == r['to_id'])
        if not ok:
            bad.append("ability %s slot %d" % (r['species'], r['slot']))
    # stats records: only the slice's bytes may differ
    allowed = set()
    for r in slice_['stats']:
        o = S + geom['stats_stride'] * r['hack_id'] + W * STAT_KEYS.index(r['field'])
        allowed.update(range(o, o + W))
    for r in slice_['abilities']:
        rec = S + geom['stats_stride'] * r['hack_id']
        o = rec + (geom['hidden_off'] if r['slot'] == 3 else geom['abil_off'] + AW * (r['slot'] - 1))
        allowed.update(range(o, o + AW))
    if geom.get('learn_ptr_stride', 4) == geom['stats_stride'] or geom.get('evo_list'):
        # record-embedded pointers (expansion): checked by the learnset / evolution parts below
        for sp in range(ns):
            if geom.get('learn_ptr_stride', 4) == geom['stats_stride']:
                allowed.update(range(_lp(geom, sp), _lp(geom, sp) + 4))
            if geom.get('evo_list'):
                o = S + geom['stats_stride'] * sp + geom['evo_list']['field_off']
                allowed.update(range(o, o + 4))
    span = range(S, S + geom['stats_stride'] * ns)
    diff = [o for o in span if base[o] != built[o] and o not in allowed]
    if diff:
        bad.append("stats table: %d bytes changed outside the slice (first %#x)" % (len(diff), diff[0] + GBA))
    level_id = slice_['evo_methods']['level']
    EL = geom.get('evo_list')
    if EL:
        # expected list per species = base list + the kit's own adds + slice rows (skipped adds excluded); every other
        # species' list must read the same as in the base (its pointer may differ only if the kit moved it)
        want = {}
        for sp_, m_, p_, t_ in kit_evo:
            want.setdefault(sp_, None)
        for r in slice_['evo']:
            want.setdefault(r['hack_id'], None)
        for sp in want:
            es, _ = read_evo_list(base, _u32(base, S + geom['stats_stride'] * sp + EL['field_off']), EL['entry'])
            want[sp] = [e[:3] for e in es]
        for sp_, m_, p_, t_ in kit_evo:
            want[sp_].append((m_, p_, t_))
        for r in slice_['evo']:
            es = want[r['hack_id']]
            if r['kind'] == 'lower':
                k = [i for i, e in enumerate(es) if e[0] == level_id and e[1] == r['from']][0]
                es[k] = (es[k][0], r['to'], es[k][2])
            elif not _add_skip(r, es + [(0, 0, 0)], item_usable, level_id):
                es.append((r['method_id'], r['param'], r['target_id']))
        nbad = 0
        for sp in range(ns):
            fo = S + geom['stats_stride'] * sp + EL['field_off']
            pb, pn = _u32(base, fo), _u32(built, fo)
            if not _isptr(pb) or (sp not in want and not _evo_ok(base, pb, EL['entry'])):
                nbad += pb != pn        # an unused slot (no pointer, or one at data with no terminator): untouched
                continue
            got = [e[:3] for e in read_evo_list(built, pn, EL['entry'])[0]]
            exp_ = want.get(sp) or [e[:3] for e in read_evo_list(base, pb, EL['entry'])[0]]
            nbad += got != exp_
        if nbad:
            bad.append("evolution lists: %d species differ from base + kit + slice" % nbad)
    E, NS = geom.get('evo_at', GBA) - GBA, geom.get('evo_slots', 0)
    exp = bytearray(base[E:E + ns * NS * 8])
    for sp_, m_, p_, t_ in kit_evo:          # (species, method, param, target) the kit writes first (first empty entry)
        k = [i for i in range(NS) if struct.unpack_from('<H', exp, sp_ * NS * 8 + 8 * i)[0] == 0][0]
        struct.pack_into('<HHHH', exp, sp_ * NS * 8 + 8 * k, m_, p_, t_, 0)
    for r in slice_['evo'] if not EL else ():
        b = r['hack_id'] * NS * 8
        es = [struct.unpack_from('<HHH', exp, b + 8 * k) for k in range(NS)]
        if r['kind'] == 'lower':
            k = [i for i, e in enumerate(es) if e[0] == level_id and e[1] == r['from']][0]
            struct.pack_into('<H', exp, b + 8 * k + 2, r['to'])
        elif not _add_skip(r, es, item_usable, level_id):
            k = [i for i, e in enumerate(es) if e[0] == 0][0]
            struct.pack_into('<HHHH', exp, b + 8 * k, r['method_id'], r['param'], r['target_id'], 0)
    if bytes(exp) != built[E:E + ns * NS * 8]:
        n = sum(1 for a, c in zip(exp, built[E:E + ns * NS * 8]) if a != c)
        bad.append("evolution table differs from base + slice in %d bytes" % n)
    # learnsets
    lf = geom['learn_fmt']
    want = new_learnsets(base, slice_, geom)
    key = geom.get('share_key')
    if key:     # same-name sharers of a changed species' old list follow it (apply's share_key rule)
        for sp in range(ns):
            pb = _u32(base, _lp(geom, sp))
            if sp in want or not _isptr(pb):
                continue
            for c in want:
                if _u32(base, _lp(geom, c)) == pb and key(c) == key(sp) and c != sp:
                    want[sp] = want[c]
                    break
    for sp in range(ns):
        pb, pn = _u32(base, _lp(geom, sp)), _u32(built, _lp(geom, sp))
        if not _isptr(pb):
            if pb != pn:
                bad.append("learnset pointer of unused species %d changed" % sp)
            continue
        got, _ = read_learnset(built, pn, lf)
        if sp in want:
            if got != want[sp]:
                bad.append("learnset %d differs from base + slice" % sp)
        else:
            orig, _ = read_learnset(base, pb, lf)
            if got != orig:
                bad.append("learnset %d changed but the slice doesn't touch it" % sp)
        if any(got[i][0] > got[i + 1][0] for i in range(len(got) - 1)) and sp in want:
            bad.append("learnset %d not sorted by level" % sp)
    return bad


# ---- Legacy form / Mega stat rows (2026-11-29): LEGACY_FORMS_MANIFEST.json[hack]["rows"], same {hack_id, field, from, to}
# shape as the base tier's stats rows, on the form's own species slot.
def _form_offsets(rows, geom):
    S, W = geom['stats_at'] - GBA, geom['stats_width']
    return [S + geom['stats_stride'] * r['hack_id'] + W * STAT_KEYS.index(r['field']) for r in rows]


def apply_forms(rom, rows, geom, base_slice=None):
    """Check every row before the first write (its `from` reads in the ROM, no (slot, field) twice, not a byte the base
    tier's stats rows write, a slot below n_species), then write the `to` values. Returns the row count."""
    W = geom['stats_width']
    fmt = '<B' if W == 1 else '<H'
    offs = _form_offsets(rows, geom)
    assert len(set(offs)) == len(offs), "a form (slot, field) appears twice"
    base = set(_form_offsets(base_slice['stats'], geom)) if base_slice else set()
    for r, o in zip(rows, offs):
        assert 0 < r['hack_id'] < geom['n_species'], "form row slot %d out of range" % r['hack_id']
        assert o not in base, "form row %s #%d %s is a base-tier byte" % (r['species'], r['hack_id'], r['field'])
        cur = struct.unpack_from(fmt, rom, o)[0]
        assert cur == r['from'], "form %s #%d %s: ROM %d, row %d" % (r['species'], r['hack_id'], r['field'], cur, r['from'])
        assert 0 < r['to'] < (256 if W == 1 else 65536) and r['to'] != r['from'], r   # a card 'apply' may lower (base tier)
    for r, o in zip(rows, offs):
        struct.pack_into(fmt, rom, o, r['to'])
    return len(rows)


def verify_forms(control, built, rows, geom):
    """Failures: each row reads `from` in the control and `to` in the build; no other byte of the stats table differs."""
    bad = []
    W = geom['stats_width']
    fmt = '<B' if W == 1 else '<H'
    offs = _form_offsets(rows, geom)
    for r, o in zip(rows, offs):
        c, b = struct.unpack_from(fmt, control, o)[0], struct.unpack_from(fmt, built, o)[0]
        if c != r['from'] or b != r['to']:
            bad.append("form %s #%d %s: control %d / built %d (want %d -> %d)" % (r['species'], r['hack_id'], r['field'], c, b,
                                                                                   r['from'], r['to']))
    own = {o + k for o in offs for k in range(W)}
    S = geom['stats_at'] - GBA
    for o in range(S, S + geom['stats_stride'] * geom['n_species']):
        if control[o] != built[o] and o not in own:
            bad.append("stats table byte %#x changed outside the form rows" % (o + GBA))
            break
    return bad


def forms_off_view(built, rows, geom):
    """For the checkers written before the form tier: a copy of `built` with every form row's byte(s) put back to its
    `from`, only where the ROM holds the row's `to` (a ROM without the tier passes through; a wrong value stays visible)."""
    W = geom['stats_width']
    fmt = '<B' if W == 1 else '<H'
    view = bytearray(built)
    for r, o in zip(rows, _form_offsets(rows, geom)):
        if struct.unpack_from(fmt, view, o)[0] == r['to']:
            struct.pack_into(fmt, view, o, r['from'])
    return view
