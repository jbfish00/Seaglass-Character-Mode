"""Pokemon Legacy balance pass (2026-11-28) for Seaglass: geometry, apply() for the injector, legacy_off_view() for the
older checkers. Rows: tools/character_mode/legacy_changes.json (= game_plans/legacy_balance_2026-11-26/slices/
legacy_seaglass.json). Tables via tools/legacypatch.py (shared with the vanilla GBA kits, ROWE 2 and expansion-kit):
pokeemerald-expansion gSpeciesInfo, 208 B records (base stats u8 at +0..+5, abilities u16 at +24/+26, hidden +28,
name at +44, levelUpLearnset pointer at +0x8C, evolutions pointer at +152 -> 8 B entries ending at method 0xFFFF);
learnsets {u16 move, u16 level} ending 0xFFFF. Every row asserts the value it replaces.
Learnset cap: no list grows past the hack's own longest (29 moves in the base ROM): the hack's bounded readers are
binary code we have not measured, and lists up to its own longest are what the hack already runs. Adds past it (the
highest-level added moves of that species) are left out and listed in the report (learn_capped).
New lists go into LEGACY_BLOCK (base ROM 0xFF; the injector's splice() asserts it). Move rows stack on the best-version
values (movepatch, their `from` = the best-version `to`). CM_NO_LEGACY=1: control build (seaglass_cm_nolegacy.gba)."""
import json, struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GBA = 0x08000000
SL_PATH = ROOT / "tools/character_mode/legacy_changes.json"
ROM_IN = ROOT / "rom" / "seaglass v3.0.gba"
CONTROL = ROOT / "build/seaglass_cm_nolegacy.gba"
TABLE, STRIDE, N_SPECIES = 0x088F0780, 208, 1525    # gSpeciesInfo; N_SPECIES = SPECIES_EGG + 1
LEARN_OFF, EVO_OFF, EVO_ENTRY, NAME_OFF = 0x8C, 152, 8, 44
LEGACY_BLOCK, LEGACY_BLOCK_END = 0x08F70000, 0x08F9F000
# Legacy TM / tutor compatibility + egg moves (2026-11-29): tools/exp_compat.py (= expansion-kit's file); new lists in
# COMPAT_BLOCK, the top of LEGACY_BLOCK below the move-patch page (Legacy's own lists stay below it: asserted).
# CM_NO_COMPAT=1 builds the control (seaglass_cm_nocompat.gba = the Legacy release).
COMPAT_BLOCK, COMPAT_BLOCK_END = 0x08F88000, 0x08F9E000
COMPAT_PATH = ROOT / "tools/character_mode/legacy_compat.json"
CONTROL_COMPAT = ROOT / "build/seaglass_cm_nocompat.gba"
# Legacy form / Mega stat rows (2026-11-29): tools/character_mode/legacy_forms.json, legacypatch.apply_forms after compat.
# CM_NO_LEGACY_FORMS=1 builds the control (seaglass_cm_noforms.gba = the compat release).
FORMS_PATH = ROOT / "tools/character_mode/legacy_forms.json"
CONTROL_FORMS = ROOT / "build/seaglass_cm_noforms.gba"
EFFECTS_PATH = ROOT / "tools/character_mode/legacy_effects.json"     # move-effect tier (2026-12-03)
CAP = 29
EXPECT = dict(moves=217, stats=300, abilities=123, evo_lower=10, evo_add=6, learn_species=410, capped=180)     # pinned 2026-11-28 (report counts)


def geom(rom):
    B = TABLE - GBA
    return dict(n_species=N_SPECIES, stats_at=TABLE, stats_stride=STRIDE, stats_width=1, abil_off=24, abil_width=2,
                hidden_off=28, learn_ptrs=TABLE + LEARN_OFF, learn_ptr_stride=STRIDE, learn_fmt="u16u16",
                evo_list=dict(field_off=EVO_OFF, entry=EVO_ENTRY), max_list=CAP,
                share_key=lambda sp: bytes(rom[B + STRIDE * sp + NAME_OFF:B + STRIDE * sp + NAME_OFF + 12]))


def apply(data, movepatch, move_table, move_geom, splice=None):
    """Write the Legacy pass into `data` (the injector's working ROM). splice(addr, bytes, label) places a new list
    (asserting 0xFF); without one the bytes are written directly (legacy_off_view's replay)."""
    import legacypatch
    sl = json.loads(SL_PATH.read_text())
    tm = json.loads((ROOT / "tools/character_mode/move_changes.json").read_text())["type_map"]
    mg = dict(move_geom, alloc=(LEGACY_BLOCK_END - 0x1000, 0x1000))
    lm = movepatch.apply(data, dict(changes=sl["moves"], type_map=tm), move_table - GBA, "exp", **mg)
    assert lm["applied"] + lm["deferred"] == sl["expect"]["moves"] and not lm["new_effect_arrays"], lm
    assert bytes(data).count(struct.pack("<I", TABLE)) >= 20, "gSpeciesInfo literal refs"
    nxt = [LEGACY_BLOCK]

    def alloc(b):
        a = nxt[0]
        assert a + len(b) <= COMPAT_BLOCK, "Legacy lists reach the compat block"
        if splice:
            splice(a, bytes(b), "Legacy list")
        else:
            data[a - GBA:a - GBA + len(b)] = b
        nxt[0] = (a + len(b) + 3) & ~3
        return a
    rep = legacypatch.apply(data, sl, geom(bytes(data)), alloc, None)
    e = sl["expect"]
    assert rep["stats"] == e["stats"] and rep["abilities"] == e["abilities"]
    assert rep["evo_lower"] + rep["evo_add"] + len(rep["evo_skipped"]) == e["evo"]
    assert rep["learn_adds"] == e["learn_adds"] and rep["learn_earlier"] == e["learn_earlier"]
    rep.update(moves=lm["applied"], block_used=nxt[0] - LEGACY_BLOCK, cap=CAP)
    got = dict(moves=rep["moves"], stats=rep["stats"], abilities=rep["abilities"], evo_lower=rep["evo_lower"],
               evo_add=rep["evo_add"], learn_species=rep["learn_species"], capped=len(rep["learn_capped"]))
    assert got == EXPECT, (got, EXPECT)
    return rep


def compat_geom():
    return dict(table=TABLE, stride=STRIDE, teach_off=LEARN_OFF + 4, egg_off=LEARN_OFF + 8, name_off=NAME_OFF,
                evo_off=EVO_OFF, evo_entry=EVO_ENTRY, n_species=N_SPECIES)


def compat_taught():
    import exp_compat
    return exp_compat.taught_moves(ROM_IN.read_bytes(), compat_geom())


def compat_apply(data, splice=None):
    """The compat tier on `data` (after apply()): teachable + egg adds, lists in COMPAT_BLOCK. Returns the report."""
    import exp_compat
    rows = json.loads(COMPAT_PATH.read_text())
    nxt = [COMPAT_BLOCK]

    def alloc(b):
        a = nxt[0]
        assert a + len(b) <= COMPAT_BLOCK_END, "compat lists overflow COMPAT_BLOCK"
        if splice:
            splice(a, bytes(b), "Legacy compat list")
        else:
            data[a - GBA:a - GBA + len(b)] = b
        nxt[0] = (a + len(b) + 3) & ~3
        return a
    rep = exp_compat.apply(data, rows, compat_geom(), alloc, compat_taught())
    rep.update(block=hex(COMPAT_BLOCK), block_used=nxt[0] - COMPAT_BLOCK)
    return rep


def forms_rows():
    return json.loads(FORMS_PATH.read_text())["rows"] if FORMS_PATH.exists() else []


def forms_apply(data):
    """The form tier on `data` (after compat): each row checked before the first write. Returns the row count."""
    import legacypatch
    return legacypatch.apply_forms(data, forms_rows(), geom(bytes(data)), json.loads(SL_PATH.read_text()))


def _replay(ctl, compat):
    import importlib, sys
    sys.path.insert(0, str(ROOT / "tools"))
    movepatch = importlib.import_module("movepatch")
    inj = importlib.import_module("inject_character_mode")
    work = bytearray(ctl)
    apply(work, movepatch, inj.MOVE_TABLE, {k: v for k, v in inj.MOVE_GEOM.items() if k != "alloc"})
    if compat:
        compat_apply(work)
    return work


def _diff(a, b):
    return [i for c in range(0, len(a), 4096) if a[c:c + 4096] != b[c:c + 4096]
            for i in range(c, min(c + 4096, len(a))) if a[i] != b[i]]


def compat_off_view(shipped):
    """check_legacy's view: the compat tier's bytes (replayed on the CM_NO_COMPAT control) put back to that control's
    values; a ROM without them is returned as is. A partly-applied tier is a SystemExit."""
    import importlib, sys
    sys.path.insert(0, str(ROOT / "tools"))
    ctl = CONTROL_COMPAT.read_bytes()
    work = bytearray(ctl)
    compat_apply(work)
    D = _diff(ctl, work)
    on = sum(shipped[i] == work[i] for i in D)
    if on == 0 and all(shipped[i] == ctl[i] for i in D):
        return bytearray(shipped)
    if on != len(D):
        bad = next(i for i in D if shipped[i] != work[i])
        raise SystemExit("FAIL compat: %d of %d compat bytes hold compat_apply()'s value, first wrong at %#x" % (on, len(D), GBA + bad))
    view = bytearray(shipped)
    for i in D:
        view[i] = ctl[i]
    return view


def effects_apply(rom):
    """The move-effect tier on a ROM that holds everything before it (same call as inject_character_mode.py)."""
    import importlib, sys
    sys.path.insert(0, str(ROOT / "tools"))
    effectspatch = importlib.import_module("effectspatch")
    inj = importlib.import_module("inject_character_mode")
    rows = json.loads(EFFECTS_PATH.read_text())["rows"]
    look, _ = effectspatch.pool(rom, inj.MOVE_TABLE - GBA, inj.MOVE_GEOM)
    effectspatch.apply(rom, inj.MOVE_TABLE - GBA, rows, inj.MOVE_GEOM, look)


def legacy_off_view(shipped):
    """For the older checkers (verify_artifacts, check_move_best, check_behaviour, ...), which pin every byte they know.
    D = the bytes apply() changes on the CM_NO_LEGACY build. The ROM must hold apply()'s value at every byte of D (else
    SystemExit); the view puts the control's value back at D and passes every other byte through, so a tamper outside the
    Legacy bytes still reaches the checker. A ROM holding the control's value at every byte of D is returned as is.
    (Same contract as cfru-kit/tools/cfru_legacy.legacy_off_view.)"""
    import importlib, sys
    sys.path.insert(0, str(ROOT / "tools"))
    movepatch = importlib.import_module("movepatch")
    inj = importlib.import_module("inject_character_mode")
    ctl = CONTROL.read_bytes()
    work = bytearray(ctl)
    apply(work, movepatch, inj.MOVE_TABLE, {k: v for k, v in inj.MOVE_GEOM.items() if k != "alloc"})
    # the compat tier (2026-11-29) stacks on Legacy: a ROM with it is checked with both tiers' bytes put back
    if COMPAT_PATH.exists():
        wc = bytearray(work)
        compat_apply(wc)
        Dc = _diff(work, wc)
        if Dc and all(shipped[i] == wc[i] for i in Dc):
            work = wc
            if FORMS_PATH.exists():          # the form tier (2026-11-29) stacks on compat the same way
                wf = bytearray(work)
                forms_apply(wf)
                Df = _diff(work, wf)
                if Df and all(shipped[i] == wf[i] for i in Df):
                    work = wf
                    if EFFECTS_PATH.exists():        # the move-effect tier (2026-12-03) stacks on the form tier
                        we = bytearray(work)
                        effects_apply(we)
                        De = _diff(work, we)
                        if De and all(shipped[i] == we[i] for i in De):
                            work = we
    D = [i for c in range(0, len(ctl), 4096) if ctl[c:c + 4096] != work[c:c + 4096]
         for i in range(c, min(c + 4096, len(ctl))) if ctl[i] != work[i]]
    on = sum(shipped[i] == work[i] for i in D)
    if on == 0 and all(shipped[i] == ctl[i] for i in D):
        print("Legacy: no Legacy bytes in this ROM (%d checked), checked as is" % len(D))
        return bytearray(shipped)
    if on != len(D):
        bad = next(i for i in D if shipped[i] != work[i])
        raise SystemExit("FAIL Legacy: %d of %d Legacy bytes hold apply()'s value, first wrong at %#x" % (on, len(D), GBA + bad))
    view = bytearray(shipped)
    for i in D:
        view[i] = ctl[i]
    print("Legacy: all %d Legacy bytes = apply(%s); checking the ROM with them put back" % (len(D), CONTROL.name))
    return view
