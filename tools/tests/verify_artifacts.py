#!/usr/bin/env python3
"""Independent static verification of the built Seaglass Character Mode artifacts.

Re-derives everything from the finished ROM/BPS (shares no code with
tools/inject_character_mode.py's own build-time asserts), so an injector
bookkeeping bug can't hide itself. Run: verify_artifacts.py (exit 0 = all pass).

Layers:
  1. rom/seaglass v3.0.gba matches rom.sha1.
  2. BPS round-trip: flips-apply build/seaglass_cm.bps -> byte-identical to
     build/seaglass_cm.gba.
  3. Patched ROM differs from the original ONLY inside intended windows
     (shim/bitmaps/codes/starters/scripts/trade wrappers, trampoline, 2 BLs,
     BG-event ptr, 49 callnative give ptrs, 4 five-byte trade junctions).
  4. GiveMonToPlayer BL exhaustion: original has exactly 3 callers
     {catch, egg-hatch, script-gift}; patched leaves ONLY the exempt egg-hatch
     caller -> every party-add funnel is gated by construction.
  5. Trampoline decodes to ldr/bx into the gate shim; both patched BLs decode
     to the trampoline; their originals decoded to GiveMonToPlayer.
  6. Bitmaps in-ROM == rosters_expanded.bin; every character's manifest roster
     ids + starter are set in that character's own bitmap.
  7. Codes decode (charmap) to independently recomputed codes; all unique.
  8. All 49 callnative give sites (found in the ORIGINAL by the 0x23+ptr idiom)
     now point at CM_NativeGiveGated; none un-retargeted (except our own give,
     which points at the same wrapper by design).
  9. BG-event ptr repointed from 0x08311CCB to our entry script; the entry +
     confirm scripts decode with the expected hook targets and pointers.
 10. Trade junctions: original 17-byte junctions present, overlaid gotos ->
     wrappers that decode (copyvars, callnative CM_TradeCheck, refuse path,
     resume goto == junction+17); received-species fields sane.
"""
import hashlib
import json
import os
import re
import struct
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'character_mode'))
import seaglass_ow_player as owp  # noqa: E402
from cm_tally import assert_tally  # noqa: E402

HERE = Path(__file__).parent
ROOT = HERE.parent.parent
ROM_IN = ROOT / "rom" / "seaglass v3.0.gba"
ROM_OUT = ROOT / "build" / "seaglass_cm.gba"
BPS = ROOT / "build" / "seaglass_cm.bps"
FLIPS = ROOT / "tools" / "bin" / "flips"
CM = ROOT / "tools" / "character_mode"

def _resolve_charmap():
    """Path to this repo's vendored game-text charmap (tools/charmap.txt).

    This was a hardcoded absolute path into the unrelated "Pokemon Rowe
    Alteration" working tree, which made this repo unbuildable and
    unverifiable from a fresh clone. The charmap is now vendored here
    (byte-identical, md5 b31d142ca98103d64d707f9894fa42e3). Resolution is
    anchored to this file's own location, never the cwd.

    Override with the CM_CHARMAP environment variable.
    """
    import os
    from pathlib import Path
    override = os.environ.get("CM_CHARMAP")
    if override:
        p = Path(override)
        if not p.is_file():
            raise SystemExit("CM_CHARMAP=%s is not a file" % override)
        return p
    # Walk up to the REPO ROOT only. An unbounded walk would keep climbing past
    # the repo into ~ and could silently pick up an unrelated tools/charmap.txt
    # -- reading the wrong charmap presents as "this game encodes text
    # differently", not as a missing file. Bound it at the .git directory.
    for parent in Path(__file__).resolve().parents:
        cand = parent / "tools" / "charmap.txt"
        if cand.is_file():
            return cand
        if (parent / ".git").exists():
            break
    raise SystemExit(
        "charmap.txt not found. Expected it vendored at <repo>/tools/charmap.txt; "
        "set CM_CHARMAP to override.")

CHARMAP = _resolve_charmap()

ROM_SHA1 = "b9f4d332d30fc88c379f9e037f9eae3b2755ead4"
# Derived, not hardcoded. Roster growth used to mean hand-editing this AND the
# three injection addresses below, and a stale value fails as an unrelated-looking
# "stray bytes"/"size mismatch" error rather than as a count mismatch (Volo,
# 2026-07-25). Read the count from the manifest and the layout from the injector
# so this file can never disagree with the build it is verifying.
NUM_CHARACTERS = len(json.loads(
    (ROOT / "tools" / "character_mode" / "characters_manifest.json").read_text())["characters"])

def _injector_addr(name):
    m = re.search(rf"^{name}\s*=\s*(0x[0-9A-Fa-f]+)", 
                  (ROOT / "tools" / "inject_character_mode.py").read_text(), re.M)
    if not m:
        raise SystemExit(f"verify_artifacts: cannot find {name} in inject_character_mode.py")
    return int(m.group(1), 16)

BITMAPS_ADDR  = _injector_addr("BITMAPS_ADDR")
CODES_ADDR    = _injector_addr("CODES_ADDR")
STARTERS_ADDR = _injector_addr("STARTERS_ADDR")
BITMAP_STRIDE = 187
CODE_LEN = 11

GIVEMON_ADDR = 0x081AA5AC
BL_CATCH = 0x0A6A46
BL_GIFT  = 0x1F18DE
BL_EGG   = 0x188514              # egg-hatch caller (exempt, stays original)
# Near-hook trampolines: one block over the DEAD standalone
# IsRemovingLastPartyMon (injector TRAMPOLINE_BLOCK). NOT 0x08470200: that is a
# referenced 64-byte sprite frame the old trampolines overwrote ([23]).
TRAMPOLINE_BLOCK = 0x081C3430
TRAMPOLINE_BLOCK_LEN = 36
TRAMPOLINE_ADDR = TRAMPOLINE_BLOCK + 8
OLD_SPRITE_FRAME = (0x08470200, 0x40)
GIVE_NATIVE = 0x081F2175
BG_EVENT_PTR_OFF = 0x123ACC
# Second activation point (2026-09-19): the bedroom cheat device, map 1.1 BG
# event 3 at tile (3,1). See inject_character_mode.BEDROOM_BG_PTR_OFF.
BEDROOM_BG_PTR_OFF = 0xA89A98
ORIG_CHEAT_DEVICE  = 0x0830FBC9
ORIG_CLIPBOARD = 0x08311CCB
TRADE_JUNCTIONS = (0x29CFF5, 0x2AF873, 0x2B01EF, 0x30129E)
TRADE_JUNCTION_BYTES = bytes([0x19,0x04,0x80,0x08,0x80, 0x19,0x05,0x80,0x0A,0x80,
                              0x25,0x00,0x01, 0x25,0x01,0x01, 0x27])
TRADE_TABLE = 0xA3DB30

# Wild-encounter species override (task #5, docs/ROUTINE_MAP.md).
WILD_BL_SITE = 0x22BF36
# PC second guard ([22]; injector PSS_*). Restated, as everywhere here.
PSS_COUNT_ALIVE_EXCEPT = 0x081BADEC
PSS_GUARD_BL_SITES = (0x1BC576, 0x1BC62C, 0x1BCB04, 0x1BCB3C, 0x1BCB6E)
PSS_CANSHIFT_BL = 0x1C352C
# 100% catch for on-roster species ([26], 2026-10-09; injector CATCH_*). Restated.
CATCH_ODDS_SITE = 0x0A6284           # Cmd_handleballthrow: mov r3,r9 ; cmp r3,#254 ; bhi
CATCH_VENEER_ADDR = 0x081C3458       # the dead IsRemovingLastPartyMon's tail
# Exp. Share for every new game ([29], 2026-10-24; injector NEWGAME_*). Restated.
NEWGAME_VENEER_ADDR = 0x081C3460     # the dead function's literal pool, after the catch veneer
NEWGAME_BL_SITE     = 0x176F50       # NewGameInitData: bl ResetContestLinkResults (its last call)
NEWGAME_FN          = 0x08176DF4
RESET_CONTEST_LINK  = 0x080E83A8
PSS_CANSHIFT_TAIL = 0x1C3530
PSS_GUARD_TRAMPOLINE_ADDR = TRAMPOLINE_BLOCK   # +0 of the block
PSS_SPECIAL_ANCHOR = 0x88   # CountPartyAliveNonEggMons_IgnoreVar0x8004Slot
CREATE_MON_WITH_IVS = 0x081A7504
WILD_TRAMPOLINE_ADDR = 0x08FA8000   # the wild long-call veneer
WILD_STUB_ADDR = TRAMPOLINE_BLOCK + 24   # its 12-byte entry stub (the BL target)
WILD_RET_LABEL = 0x08FA8014          # the veneer's return label (Lua breakpoints)
WILDPOOL_ADDR = 0x08EE5000
# Phase 3. ⚠️ These three were hardcoded with a "keep in sync with the injector"
# comment -- the exact arrangement check [16] exists to stop. On 2026-07-29 four
# more portraits grew the art blob past the renderer, CM_MUGSHOT_ADDR was rebased
# 0x08F42000 -> 0x08F60000 in the injector, and this file kept verifying the old
# address: SIX checks failed, including "all diffs inside intended windows",
# which reported 299 stray bytes and looked like a corrupt build rather than a
# stale constant. Derived now, like NUM_CHARACTERS and WILDPOOL_STRIDE.
CM_SPRITE_PTRS_ADDR  = _injector_addr("CM_SPRITE_PTRS_ADDR")
CM_MUGSHOT_ADDR      = _injector_addr("CM_MUGSHOT_ADDR")
CM_SPRITE_BLOBS_ADDR = _injector_addr("CM_SPRITE_BLOBS_ADDR")
# Derived, like NUM_CHARACTERS above and for the same reason. emit_wildpool.py's
# POOL_STRIDE is authoritative and publishes itself here; restating it was how
# this file agreed with the injector while both disagreed with the compiled shim
# for four days (see check [16]).
WILDPOOL_STRIDE = json.loads(
    (ROOT / "tools" / "character_mode" / "wildpool_manifest.json").read_text())["pool_stride"]

# Build fingerprint exported by src/character_mode.c (check [16]).
CM_FINGERPRINT_MAGIC = 0x4D435346
SHIM_ADDR = 0x08ED2200
SCRIPT_REGION_LO = 0x08EE3800 - 0x08000000   # SCRIPT_ADDR (kept fixed)
SCRIPT_REGION_HI = SCRIPT_REGION_LO + 0x800
SHIM_REGION = 0x2000

# 1% legendary wild encounters (check [17]). Derived from the injector and the
# emitter's manifest, never restated -- an unregistered data region surfaces as
# "stray bytes in diff containment", never as a missing table, which is exactly
# how this one first failed.
LEGENDARY_ADDR = _injector_addr("LEGENDARY_ADDR")
_LEG = json.loads((ROOT / "tools" / "character_mode"
                   / "legendaries_manifest.json").read_text())
LEGENDARY_COUNT = _LEG["count"]

# In-game roster display (check [18]). Same rule as the legendary table above,
# and it paid off the same way: this blob's first build reported 4,005 stray
# bytes in diff containment, which is the ONLY symptom an unregistered region
# produces.
ROSTER_ROOTS_ADDR = _injector_addr("ROSTER_ROOTS_ADDR")
_ROOTS = json.loads((ROOT / "tools" / "character_mode"
                     / "roster_roots_manifest.json").read_text())

# The relocated dynamic multichoice callback table (inject_character_mode.py,
# "dynamic multichoice callback table"). The new address is read from the
# injector; the ORIGINAL address, the three literal offsets and the four loads
# are restated here on purpose -- they are facts about the base ROM that the
# injector must agree with, not layout the injector chooses.
DYN_EVENT_TABLE_ADDR = _injector_addr("DYN_EVENT_TABLE_ADDR")
DYN_EVENT_TABLE_ORIG = 0x0895CC34
DYN_EVENT_TABLE_REFS = (0x1EFFF4, 0x1F02B0, 0x1F05C4)
# (instruction address, literal it loads): every PC-relative load of the table
DYN_EVENT_TABLE_LOADS = ((0x081EFFB4, 0x081EFFF4), (0x081F0116, 0x081F02B0),
                         (0x081F01CC, 0x081F02B0), (0x081F04DA, 0x081F05C4))
DYN_EVENT_ENTRY_SIZE = 12
DYN_EVENT_ORIG_ENTRIES = 2
DYN_EVENT_SLOTS = 3

# The roster display's code unit (src/roster_display.c) and entry scripts.
ROSTER_MENU_ADDR = _injector_addr("ROSTER_MENU_ADDR")
# The header's names (2026-10-02): NUM_CHARACTERS x stride, by table index.
ROSTER_NAMES_ADDR = _injector_addr("ROSTER_NAMES_ADDR")
ROSTER_NAME_STRIDE = int(re.search(r"^ROSTER_NAME_STRIDE\s*=\s*(\d+)", (ROOT / "tools"
    / "inject_character_mode.py").read_text(), re.M).group(1))
ROSTER_LIST_TOP = int(re.search(r"^ROSTER_LIST_TOP\s*=\s*(\d+)", (ROOT / "tools"
    / "inject_character_mode.py").read_text(), re.M).group(1))
ROSTER_CB_SET = int(re.search(r"^ROSTER_CB_SET\s*=\s*(\d+)", (ROOT / "tools"
    / "inject_character_mode.py").read_text(), re.M).group(1))
PRE_ROSTER_SCRIPT_LEN = int(re.search(r"^PRE_ROSTER_SCRIPT_LEN\s*=\s*(\d+)",
    (ROOT / "tools" / "inject_character_mode.py").read_text(), re.M).group(1))
ORIG_CM_ENTRY = 0x08EE3800          # SCRIPT_ADDR, pinned by naming_open.ss
FLAG_CHARACTER_MODE = 0x2B0


def _elf_syms(elf):
    out = subprocess.run(["arm-none-eabi-nm", str(ROOT / "build" / elf)],
                         check=True, capture_output=True, text=True).stdout
    return {m.group(2): int(m.group(1), 16)
            for m in re.finditer(r"^([0-9a-f]+) [Tt] (\w+)$", out, re.M)}
# The flags array is SB1+0x13C0..0x14EB (vars start at 0x14EC), so flags above
# 0x95F do not exist at all.
FLAG_SPACE_END = 0x95F

# Engine flag/var bookkeeping (check [13], added 2026-07-24 with the 0x945 fix).
SB1_FLAGS_OFF = 0x13C0           # SaveBlock1.flags (docs/ROUTINE_MAP.md)
TEMP_FLAGS_START, TEMP_FLAGS_END = 0x000, 0x01F
DAILY_FLAGS_START, DAILY_FLAGS_END = 0x920, 0x95F
SCR_SETFLAG, SCR_CLEARFLAG, SCR_CHECKFLAG = 0x29, 0x2A, 0x2B

_p = _f = 0

# How many checks this layer must run. A deliberate LITERAL, never a total
# recomputed from the data the checks iterate: such a total drifts in lockstep
# with what it is meant to pin and therefore cannot fail. Bump it in the same
# commit that adds or removes a check. See tools/tests/cm_tally.py.
# The egg-hatch hook's own constants, read from the module the injector uses,
# so the two cannot drift apart. EGG_TAIL_ADDR is duplicated from the injector
# on purpose: this file shares no code with it.
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "..", "character_mode"))
import egg_hook  # noqa: E402
import pc_hook  # noqa: E402

EGG_TAIL_ADDR = 0x08FA0000
PC_TAIL_ADDR = 0x08FA1000
PC_TAIL_SPACING = 0x20

EXPECT_CHECKS = 209  # +5 front picture (2026-12-26); +4: [24] battle back sprite (2026-12-25); +2: [24] every player state (2026-12-25); +2: [31] the Extras script, heal + PC branches (2026-11-11); +2: [18] off-roster intro record (QoL B9, 2026-11-08); +7: [31] EXP rate (2026-10-29); +1: [30] instant HP bar (2026-10-28); +1: [29] battle animations off on new games (2026-10-28); +4: [29] new-game Exp. Share (2026-10-24); +3: [28] free tutors + egg relearner (2026-10-17); +1: [26] off-roster refused (2026-10-09); +3: [27] early party-wide Exp. Share (2026-10-09); +6: [26] 100% roster catch (2026-10-09); +4: [25] reusable TMs (2026-10-09); +8: [24] the overworld sprite (2026-10-03); +3: [21] the roster header + hint (2026-10-02); +1: [11] the wild stub; +4: [23] the trampolines out of the sprite frame (2026-09-29)
# 147: +7: [22] the PC second guard (2026-09-29)
# was 140  # +7: [21] the roster display's entry scripts + code (2026-09-27)
                     # +8: [20] the relocated dynmultichoice callback table (2026-09-27)
                     # +10: the PC-exit sweep, 5 checks x 2 sites (2026-09-07);
                     # +1: the COMPILED Battle Pyramid guard literal (2026-09-19)
                     # +9: [19] the roster display's family-roots blob (2026-09-20)


def _pre_entry_target(rom, ptr):
    """The CM-off target of a roster pre-entry at `ptr`, or None if `ptr` does
    not start with `checkflag 0x2B0 (2B B0 02); goto_if 0 (06 00) <u32>`."""
    o = ptr & 0x01FFFFFF
    if not (0x08000000 <= ptr < 0x0A000000) or o + 9 > len(rom):
        return None
    if rom[o:o + 5] != bytes([0x2B, 0xB0, 0x02, 0x06, 0x00]):
        return None
    return struct.unpack_from("<I", rom, o + 5)[0]


def _tm_importance_bytes(orig):
    """Offsets of the importance byte of every TM record, found from the BASE
    ROM's own item names (no injector constants): TM01's inline name, the
    stride from TM02, then TM03..TM100 must sit on that stride. Importance is
    name+0x2C, the byte HM01-08 carry as 0x01 in the base ROM."""
    def enc(t):
        return bytes(0xBB + ord(c) - 65 if c.isupper() else 0xA1 + ord(c) - 48 for c in t) + b"\xff"
    t1 = orig.find(enc("TM01"))
    t2 = orig.find(enc("TM02"), t1)
    stride = t2 - t1
    names = []
    for k in range(1, 101):
        o = t1 + (k - 1) * stride
        names.append(o if bytes(orig[o:o + 5 + (k == 100)]) == enc("TM%02d" % k) else None)
    h1 = t1 + 100 * stride
    hms = [h1 + j * stride for j in range(8)]
    return stride, names, hms


def ok(cond, msg):
    global _p, _f
    if cond:
        _p += 1
        print(f"  PASS {msg}")
    else:
        _f += 1
        print(f"  FAIL {msg}")


def load_charmap():
    t = {}
    pat = re.compile(r"^'(.)'\s*=\s*([0-9A-Fa-f]{2})\s*$")
    for line in open(CHARMAP, encoding="utf-8"):
        m = pat.match(line.rstrip("\n"))
        if m and m.group(1) not in t:
            t[m.group(1)] = int(m.group(2), 16)
    return t


def enc(s, cm):
    return bytes(cm[c] for c in s) + b"\xFF"


def code_for(display):
    n = unicodedata.normalize("NFKD", display)
    n = "".join(c for c in n if not unicodedata.combining(c))
    return "".join(c for c in n if c.isalnum())[:10]


def decode_bl(rom, at):
    hw1, hw2 = struct.unpack_from("<HH", rom, at)
    if (hw1 & 0xF800) != 0xF000 or (hw2 & 0xF800) != 0xF800:
        return None
    d = ((hw1 & 0x7FF) << 12) | ((hw2 & 0x7FF) << 1)
    if d & 0x400000:
        d -= 0x800000
    return 0x08000000 + at + 4 + d


_BL_PAIR = re.compile(rb"(?=.[\xf0-\xf7].[\xf8-\xff])", re.S)      # every place a Thumb BL's two halfwords could be


def bl_callers(rom, target):
    return [m.start() for m in _BL_PAIR.finditer(rom, 0, len(rom) - 1)
            if not m.start() & 1 and m.start() < len(rom) - 4 and decode_bl(rom, m.start()) == target]


def main():
    orig = bytearray(ROM_IN.read_bytes())
    patched = bytearray(ROM_OUT.read_bytes())
    cm = load_charmap()
    manifest = json.loads((CM / "characters_manifest.json").read_text())["characters"]
    bitmaps = (CM / "rosters_expanded.bin").read_bytes()

    print("[1] source ROM sha1")
    ok(hashlib.sha1(orig).hexdigest() == ROM_SHA1, "rom.sha1 pin")
    orig = bytearray(owp.grow(orig))       # the built ROM is 32 MB (2026-12-25): compare with the base + an erased half

    print("[2] BPS round-trip")
    tmp = ROOT / "build" / "_verify_rt.gba"
    subprocess.run([str(FLIPS), "--apply", str(BPS), str(ROM_IN), str(tmp)],
                   capture_output=True)
    rt = tmp.read_bytes()
    ok(hashlib.sha1(rt).digest() == hashlib.sha1(patched).digest(),
       "flips-apply == built ROM byte-identical")
    tmp.unlink(missing_ok=True)
    sys.path.insert(0, str(ROOT / "tools"))   # Pokemon Legacy (2026-11-28): the checks below pin every CM byte; Legacy's
    import legacy                              # are checked by tools/tests/check_legacy.py, so check the Legacy-off view
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import check_solo                          # Solo Mode (2026-12-05) is newer: its words / blobs are pinned by check_solo.py
    patched = legacy.legacy_off_view(bytes(check_solo.solo_off_view(patched, orig)))


    _spr_blobs = (ROOT / "tools" / "character_mode" / "cm_sprite_blobs.bin").read_bytes() if (ROOT / "tools" / "character_mode" / "cm_sprite_blobs.bin").is_file() else b""
    _spr_offs = (ROOT / "tools" / "character_mode" / "cm_sprite_offsets.bin").read_bytes() if (ROOT / "tools" / "character_mode" / "cm_sprite_offsets.bin").is_file() else b""
    _spr_ptrs = bytearray()
    for _i in range(len(_spr_offs) // 8):
        _gof, _pof = struct.unpack_from("<II", _spr_offs, _i * 8)
        _spr_ptrs += (struct.pack("<II", 0, 0) if _gof == 0xFFFFFFFF else
                      # from 0x08000000 up: a picture the game draws itself, referenced where it is (2026-12-26)
                      struct.pack("<II", *(_v if _v >= 0x08000000 else CM_SPRITE_BLOBS_ADDR + _v for _v in (_gof, _pof))))

    # renderer blob length: scan from its base to the next 0xFF run
    _m = CM_MUGSHOT_ADDR & 0x01FFFFFF
    _mend = _m
    while not all(b == 0xFF for b in patched[_mend:_mend + 32]):
        _mend += 32
    _mugshot_len = _mend - _m

    print("[3] diff containment")
    windows = [(BL_CATCH, 4), (BL_GIFT, 4), (BG_EVENT_PTR_OFF, 4),
               (BEDROOM_BG_PTR_OFF, 4),
               (TRAMPOLINE_BLOCK & 0x01FFFFFF, TRAMPOLINE_BLOCK_LEN),
               (WILD_BL_SITE, 4),
               (WILD_TRAMPOLINE_ADDR & 0x01FFFFFF,
                len((ROOT / "build" / "wtramp.bin").read_bytes())),
               (0xED2200, 0x2000), (BITMAPS_ADDR & 0x01FFFFFF, NUM_CHARACTERS * BITMAP_STRIDE),
               (CODES_ADDR & 0x01FFFFFF, NUM_CHARACTERS * CODE_LEN),
               (STARTERS_ADDR & 0x01FFFFFF, NUM_CHARACTERS * 2),
               (0xEE3800, 0x300), (0xEE3B00, 0x400),
               (WILDPOOL_ADDR & 0x01FFFFFF, NUM_CHARACTERS * WILDPOOL_STRIDE * 4),
               (LEGENDARY_ADDR & 0x01FFFFFF,
                LEGENDARY_COUNT * 4 + NUM_CHARACTERS * 4),
               # roster display roots: entry table + one u16 per root. Sized
               # from the manifest and NUM_CHARACTERS, not from the .bin's own
               # length, so a short blob cannot widen its own window.
               (ROSTER_ROOTS_ADDR & 0x01FFFFFF,
                NUM_CHARACTERS * _ROOTS["entry_size_bytes"]
                + _ROOTS["total_roots"] * 2),
               # relocated dynmultichoice callback table + its 3 literals
               (DYN_EVENT_TABLE_ADDR & 0x01FFFFFF,
                DYN_EVENT_SLOTS * DYN_EVENT_ENTRY_SIZE),
               *[(r, 4) for r in DYN_EVENT_TABLE_REFS],
               # roster display code (its .bin length; [21] asserts the
               # ROM holds exactly that .bin, so it cannot widen itself)
               (ROSTER_MENU_ADDR & 0x01FFFFFF,
                len((ROOT / "build" / "roster_display.bin").read_bytes())),
               # the header's display names ([21] checks every record)
               (ROSTER_NAMES_ADDR & 0x01FFFFFF, NUM_CHARACTERS * ROSTER_NAME_STRIDE),
               (CM_SPRITE_BLOBS_ADDR & 0x01FFFFFF, len(_spr_blobs)),
               (CM_SPRITE_PTRS_ADDR & 0x01FFFFFF, len(_spr_ptrs)),
               (CM_MUGSHOT_ADDR & 0x01FFFFFF, _mugshot_len),
               # encounter marker: the per-character intro strings. Its
               # trampoline needs no window of its own -- it lives inside the
               # 64-byte scavenge run already covered above.
               (0xF12000, (NUM_CHARACTERS + 1) * 64),   # + the QoL B9 off-roster record
               (0x086EAA, 4),
               # PC second guard: six retargeted BLs, CanShiftMon's tail, and
               # the 8-byte trampoline over the dead IsRemovingLastPartyMon.
               *[(_s, 4) for _s in PSS_GUARD_BL_SITES + (PSS_CANSHIFT_BL,
                                                          PSS_CANSHIFT_TAIL)],
               # egg-hatch sweep: the 11-byte replayed tail, and the 6-byte
               # overlay on the hatch script that jumps to it
               (EGG_TAIL_ADDR & 0x01FFFFFF, 11),
               (egg_hook.SPLICE_FILE_OFF, len(egg_hook.SPLICE_ORIG)),
               # PC-exit sweep: two 14-byte replayed tails and two 9-byte
               # overlays, one per PC access script.
               (PC_TAIL_ADDR & 0x01FFFFFF,
                PC_TAIL_SPACING + pc_hook.TAIL_LEN),
               (pc_hook.SITES[0][1], len(pc_hook.SITES[0][2])),
               (pc_hook.SITES[1][1], len(pc_hook.SITES[1][2]))]
    # overworld sprite (2026-10-03): the hook unit, the planner's data (replayed
    # against the base ROM; [24] checks the CONTENT against the source art),
    # the 12 palette-table literals and the 8-byte entry trampoline.
    _ow_code_len = len((ROOT / "build" / "ow_sprite.bin").read_bytes())
    _OW = owp.build(bytes(orig), json.loads(owp.CHAR_MANIFEST.read_text())["characters"])
    windows += [(owp.OW_CODE_ADDR & 0x01FFFFFF, _ow_code_len)]
    windows += [(_o, len(_b)) for _o, _b in _OW[0]]
    windows += [(_o, 4) for _o, _old, _new in _OW[1]]
    windows += [(owp.R(owp.GET_INFO), 8)]
    import back_checks   # battle back sprite (2026-12-25): tables, art, code, readers, hooks
    windows += back_checks.windows(orig, json.loads(owp.CHAR_MANIFEST.read_text())["characters"], ROOT / "build")
    give_sites = [i for i in range(len(orig))
                  if orig[i - 1] == 0x23 and orig[i:i + 4] == struct.pack("<I", GIVE_NATIVE)]
    windows += [(s, 4) for s in give_sites]
    windows += [(j, 5) for j in TRADE_JUNCTIONS]
    # 100% roster catch ([26]): the 4-byte compare and the 8-byte veneer
    windows += [(CATCH_ODDS_SITE, 4), (CATCH_VENEER_ADDR - 0x08000000, 8)]
    # Exp. Share for every new game ([29], 2026-10-24): NewGameInitData's last BL and its 8-byte veneer
    windows += [(NEWGAME_BL_SITE, 4), (NEWGAME_VENEER_ADDR - 0x08000000, 8)]
    # instant HP bar ([30], 2026-10-28): toAdd 255 + the branch, scale 0
    windows += [(0x7CB10, 6), (0x7CEAE, 4)]   # instant HP bar: toAdd 255 + branch; the fixed-point step (2026-11-14)
    # EXP rate ([31], 2026-10-29): veneer, getexp BL, data block (table + strings, script at +0x100), the two
    # sStartMenuItems literals, the builder tail and the input handler's compare block (both rewritten in place)
    windows += [(0x1FF724, 8), (0x9441E, 4), (0xFA9000, 0x200), (0x1FFD98, 4), (0x2000B8, 4), (0x1FF7A2, 24),
                (0x20002A, 58)]
    # reusable TMs (2026-10-09): one importance byte per TM record ([25])
    windows += [(o + 0x2C, 1) for o in _tm_importance_bytes(orig)[1] if o is not None]
    # QoL free tutors + egg relearner (2026-10-17, [28]): relearner gate / payment / three text pointers + texts,
    # the 20 Frontier price operands, GetNumberOfRelearnableMoves' entry + veneer, the list-site BL
    _fg = 0x0829A72B - 0x08000000
    _pm = re.search(rb"\x21\x04\x80\x00\x00\x06\x01(.{4})(?:\x28\x02\x00)?(\x0f\x00.{4}\x09\x04\x45\x98\x00\x01\x00)",
                    bytes(orig[_fg:_fg + 0x100]), re.S)
    windows += [(_fg, 16), (_fg + _pm.start(2), 13), (0x08F1D000 - 0x08000000, 0x100), (0x081AD818 - 0x08000000, 20),
                (0x0816F4E4 - 0x08000000, 4)]
    windows += [(i + 2, 4) for i in range(_fg - 0x40, _fg + 0x100) if orig[i] == 0x0F and orig[i + 1] == 0]
    _bye = struct.unpack_from("<I", orig, _fg + 12)[0] - 0x08000000
    windows += [(i + 2, 4) for i in range(_bye, _bye + 8) if orig[i] == 0x0F and orig[i + 1] == 0]
    windows += [(m.start() + 3, 2) for m in re.finditer(rb"\x16\x08\x80..(?:\x16\x05\x80..)?\x05"
                                                      + re.escape(struct.pack("<I", 0x08301904)), bytes(orig), re.S)]
    # move best-version (2026-11-23): the exact bytes of each applied move_changes.json row (literal geometry, not the
    # injector's) + the new effect-array block after the free-tutor text; tools/tests/check_move_best.py checks values
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    import movepatch
    _mg = dict(stride=56, pri=(20, 0), effptr=36, neff=(20, 18))
    _sl = json.load(open(Path(__file__).resolve().parents[1] / "character_mode" / "move_changes.json"))
    _mb = [movepatch.touched_bytes("exp", 0x6D29E0, _c["hack_move_id"], _c["field"], movepatch.slice_geom(_sl, _mg))
           for _c in movepatch.plan(_sl, "exp")[0]]   # medium tier: the slice carries flagbits / tgt
    windows += [(_r.start, len(_r)) for _r in _mb] + [(0x08F1D100 - 0x08000000, 0x300)]
    # behaviour cards (2026-11-25): the exact bytes of each tools/character_mode/behaviour_cards.json edit;
    # tools/tests/check_behaviour.py checks their values against the CM_NO_BEHAVIOUR control and decodes their meaning
    _bc = json.load(open(Path(__file__).resolve().parents[1] / "character_mode" / "behaviour_cards.json"))["edits"]
    windows += [(int(_e["addr"], 16) - 0x08000000, len(_e["to"]) // 2) for _e in _bc]
    allowed = bytearray(len(orig))         # 1 = inside an intended window (a map: there are thousands of windows)
    for _w, _n in windows:
        allowed[_w:_w + _n] = b"\x01" * _n
    assert len(allowed) == len(orig)
    ok(len(orig) == len(patched), f"the built ROM is {len(orig) >> 20} MB")
    bad = [b for a in range(0, len(orig), 4096) if orig[a:a + 4096] != patched[a:a + 4096]      # block by block: 32 MB
           for b in range(a, a + 4096) if orig[b] != patched[b] and not allowed[b]]
    ok(not bad, f"all diffs inside {len(windows)} intended windows (stray bytes: {len(bad)})")

    print("[4] GiveMonToPlayer BL exhaustion")
    oc = set(bl_callers(orig, GIVEMON_ADDR))
    pc = set(bl_callers(patched, GIVEMON_ADDR))
    ok(oc == {BL_CATCH, BL_GIFT, BL_EGG}, f"original callers == 3 known {sorted(hex(x) for x in oc)}")
    ok(pc == {BL_EGG}, f"patched leaves only egg-hatch {sorted(hex(x) for x in pc)}")

    print("[5] trampoline + BL retargets")
    ok(decode_bl(patched, BL_CATCH) == TRAMPOLINE_ADDR, "catch BL -> trampoline")
    ok(decode_bl(patched, BL_GIFT) == TRAMPOLINE_ADDR, "gift BL -> trampoline")
    ok(decode_bl(orig, BL_CATCH) == GIVEMON_ADDR, "catch BL originally -> GiveMonToPlayer")
    ok(decode_bl(orig, BL_GIFT) == GIVEMON_ADDR, "gift BL originally -> GiveMonToPlayer")
    t = TRAMPOLINE_ADDR & 0x01FFFFFF
    tw = struct.unpack_from("<HHI", patched, t)
    gate = tw[2] & ~1
    ok(tw[0] == 0x4B00 and tw[1] == 0x4718 and 0x08ED2200 <= gate < 0x08EDA000,
       f"trampoline = ldr/bx into shim (gate {gate:#x})")

    print("[6] bitmaps + roster/starter invariants")
    bbase = BITMAPS_ADDR & 0x01FFFFFF
    ok(patched[bbase:bbase + len(bitmaps)] == bitmaps, "bitmaps in-ROM == rosters_expanded.bin")
    def onbm(ci, sp):
        bm = bitmaps[ci * BITMAP_STRIDE:(ci + 1) * BITMAP_STRIDE]
        return sp == 0 or sp >= 1489 or (bm[sp >> 3] >> (sp & 7)) & 1
    all_in = True
    empty_slots = []
    for ci, c in enumerate(manifest):
        for sp in c["roster_species_ids"]:
            if not onbm(ci, sp):
                all_in = False
        # ⚠️ Empty rosters need an explicit branch in EVERY consumer -- this is
        # the second place that bit (the injector was the first). Since
        # 2026-08-20 a character whose roster empties keeps its slot as a hidden
        # record instead of being dropped, because a save stores the character
        # INDEX. Those records have no roster and therefore no starter.
        ids = c["roster_species_ids"]
        if c.get("has_signature") and c.get("signature_id"):
            starter = c["signature_id"]
        elif ids:
            starter = ids[0]
        else:
            empty_slots.append(c["character"])
            continue
        if not onbm(ci, starter):
            all_in = False
    ok(all_in, "every roster id + starter is set in its character's own bitmap")
    # An empty roster is only acceptable on a HIDDEN record. If one were ever
    # offered, selecting it would grant SPECIES_NONE and the player could catch
    # nothing for the entire run -- the exact failure the threshold exists to
    # prevent.
    _offered_empty = [c["character"] for c in manifest
                      if not c["roster_species_ids"] and not c.get("hidden")]
    ok(not _offered_empty,
       "no OFFERED character has an empty roster (%d empty, all hidden)"
       % len(empty_slots))

    print("[7] codes table + playability threshold")
    cbase = CODES_ADDR & 0x01FFFFFF
    codes_rom = patched[cbase:cbase + NUM_CHARACTERS * CODE_LEN]
    seen = set(); good = True
    # The threshold is enforced by POISONING the code slot of every hidden
    # character (see the injector). Checked in BOTH directions below: an offered
    # character whose code stopped working, and a hidden character whose code
    # still works, must each fail. A one-directional check would pass just as
    # happily if the gate poisoned everybody or nobody.
    hidden_bad_offered = []      # offered but unmatchable  -> lost a character
    hidden_bad_gated = []        # hidden but matchable     -> gate did not bite
    for ci, c in enumerate(manifest):
        want = enc(code_for(c["character"]), cm)
        got = codes_rom[ci * CODE_LEN:ci * CODE_LEN + CODE_LEN]
        # A slot is matchable iff it contains a 0xFF terminator: the entered
        # buffer is pre-cleared to 0xFF and the screen caps at CODE_LEN-1
        # characters, so entered[CODE_LEN-1] is always 0xFF and codeEq() can
        # only return a match on a simultaneous terminator.
        matchable = 0xFF in got
        if c.get("hidden"):
            if matchable:
                hidden_bad_gated.append(c["character"])
        else:
            if got[:len(want)] != want:
                good = False
            if not matchable:
                hidden_bad_offered.append(c["character"])
            seen.add(code_for(c["character"]).upper())
    n_hidden = sum(1 for c in manifest if c.get("hidden"))
    n_offered = NUM_CHARACTERS - n_hidden
    ok(good, f"all {n_offered} offered codes in-ROM == recomputed from names")
    ok(len(seen) == n_offered, f"offered codes case-fold-unique ({len(seen)})")

    drops = json.loads((CM / "character_drops.json").read_text())["unselectable"]
    manifest_hidden = {c["character"] for c in manifest if c.get("hidden")}
    emitted_names = {c["character"] for c in manifest}
    ok(manifest_hidden == set(drops) & emitted_names,
       f"manifest hidden set == character_drops.json ∩ emitted ({n_hidden})")
    ok(not hidden_bad_gated,
       f"every hidden character's code slot is unmatchable "
       f"({len(hidden_bad_gated)} still selectable: {hidden_bad_gated[:5]})")
    ok(not hidden_bad_offered,
       f"every offered character's code slot is still matchable "
       f"({len(hidden_bad_offered)} wrongly gated: {hidden_bad_offered[:5]})")
    ok(n_hidden > 0 and n_offered > 0,
       f"the threshold gates SOME characters and spares others "
       f"({n_offered} offered / {n_hidden} hidden) -- neither all nor nothing")

    print("[8] callnative give exhaustion")
    ok(len(give_sites) == 49, f"49 give sites in original ({len(give_sites)})")
    still = [s for s in give_sites if patched[s:s + 4] == struct.pack("<I", GIVE_NATIVE)]
    ok(not still, f"no original callnative-give site left un-retargeted ({len(still)})")
    targets = {struct.unpack_from("<I", patched, s)[0] & ~1 for s in give_sites}
    ok(len(targets) == 1 and 0x08ED2200 <= next(iter(targets)) < 0x08EDA000,
       f"all give sites share one shim ptr {[hex(x) for x in targets]}")

    print("[9] BG-event ptr + entry script")
    ok(struct.unpack_from("<I", orig, BG_EVENT_PTR_OFF)[0] == ORIG_CLIPBOARD,
       "BG ptr originally -> clipboard script")
    # Since 2026-09-27 each BG pointer lands on a roster-display PRE-ENTRY
    # ([21]), whose first instruction is `checkflag FLAG_CHARACTER_MODE;
    # goto_if unset, <entry>`. Follow that CM-off branch: everything below then
    # checks the unchanged entry exactly as before.
    _clip_pre = struct.unpack_from("<I", patched, BG_EVENT_PTR_OFF)[0]
    entry = _pre_entry_target(patched, _clip_pre)
    ok(entry == 0x08EE3800,
       f"BG ptr -> pre-entry {_clip_pre:#x}, whose CM-off branch -> entry script {entry}")
    entry = entry or 0x08EE3800
    o = entry & 0x01FFFFFF
    # lockall; loadword; callstd 5; compare 0x800D,1; goto_if !=,ORIG; callnative; waitstate; callnative; goto
    ok(patched[o] == 0x69, "entry starts lockall")
    # lockall(1) + loadword(6) + callstd 5(2) + compare 0x800D,1(5) = offset 14
    ok(patched[o + 14:o + 20] == bytes([0x06, 0x05]) + struct.pack("<I", ORIG_CLIPBOARD),
       "decline branch -> original clipboard preserved")

    # [9a] the SECOND activation point: the bedroom cheat device. Same three
    # properties, because a second entry that silently stopped working -- or
    # that swallowed the object's own script -- would be invisible otherwise.
    ok(struct.unpack_from("<I", orig, BEDROOM_BG_PTR_OFF)[0] == ORIG_CHEAT_DEVICE,
       "bedroom BG ptr originally -> stock cheat-device script")
    _bed_pre = struct.unpack_from("<I", patched, BEDROOM_BG_PTR_OFF)[0]
    bed = _pre_entry_target(patched, _bed_pre)
    ok(bed is not None and 0x08EE3800 <= bed < 0x08EE3B00,
       f"bedroom BG ptr -> pre-entry {_bed_pre:#x}, whose CM-off branch lands "
       f"in the entry-script block ({bed})")
    bed = bed or 0x08EE3800
    bo = bed & 0x01FFFFFF
    ok(patched[bo] == 0x69, "bedroom stub starts lockall")
    ok(patched[bo + 14:bo + 20]
       == bytes([0x06, 0x05]) + struct.pack("<I", ORIG_CHEAT_DEVICE),
       "bedroom decline branch -> stock cheat device preserved")
    # ...and its accept path must jump INTO the clipboard entry's accepted
    # path, so the two share one implementation rather than drifting apart.
    ok(patched[bo + 20] == 0x05, "bedroom stub then gotos")
    _acc = struct.unpack_from("<I", patched, bo + 21)[0]
    ok(0x08EE3800 < _acc < bed,
       f"bedroom accept -> inside the clipboard entry's accepted path ({_acc:#x})")
    ok(patched[_acc & 0x01FFFFFF] == 0x23,
       "and that target is the CM_OpenCodeEntry callnative")

    print("[9b] activation party sweep -- present, and AFTER the give")
    # The give idiom is callnative <CM_NativeGiveGated> + 10 inline arg bytes.
    # The sweep must be the callnative immediately after those args, and the
    # block must then end releaseall; end. Decoding it POSITIONALLY is the
    # point: an edit that moved the sweep before the give -- where a party of
    # one off-roster mon hits the never-empty rule and nothing is boxed --
    # fails here rather than becoming a silent no-op.
    # The wrapper's address is the single target check [8] just derived from
    # the 49 retargeted sites -- not restated here, so the two cannot disagree.
    cm_native_give = next(iter(targets)) | 1
    give_idiom = bytes([0x23]) + struct.pack("<I", cm_native_give) \
        + struct.pack("<HHHHH", 0x0600, 0x8000, 5, 0, 0)
    gi = bytes(patched).find(give_idiom, SCRIPT_REGION_LO, SCRIPT_REGION_HI)
    ok(gi > 0, "confirm script: the starter give idiom is present")
    if gi > 0:
        after = gi + len(give_idiom)
        ok(patched[after] == 0x23, "a callnative follows the give")
        sweep = struct.unpack_from("<I", patched, after + 1)[0]
        # Since 2026-10-03 that callnative is src/ow_sprite.c's
        # CM_SweepThenRefresh, which calls the sweep and then refreshes the
        # player's sprite. The sweep is the ONE shim routine its compiled code
        # carries; everything below keeps checking against that.
        _wo = (sweep & ~1) - 0x08000000
        _wcode = bytes(patched[_wo:_wo + 0x60])
        _wl = {struct.unpack_from("<I", _wcode, k)[0] for k in range(0, len(_wcode) - 3, 4)}
        _shim_l = sorted(v for v in _wl if (v & 1) and SHIM_ADDR <= (v & ~1) < SHIM_ADDR + 0x2000)
        ok((sweep & 1) == 1
           and owp.OW_CODE_ADDR <= (sweep & ~1) < owp.OW_CODE_ADDR + owp.OW_CODE_MAX
           and len(_shim_l) == 1,
           f"it is the overworld wrapper, which carries exactly one shim routine: "
           f"the sweep ({sweep:#x} -> {[hex(v) for v in _shim_l]})")
        sweep = _shim_l[0] if len(_shim_l) == 1 else sweep
        ok(sweep != cm_native_give,
           "and it is NOT the give hook again")
        ok(patched[after + 5:after + 7] == bytes([0x6B, 0x02]),
           "then releaseall; end")

    print("[9c] egg-hatch sweep -- the hatch-path hole")
    # ../game_plans/rowe_parity.md §13.16/§13.18. Pinned in BOTH directions:
    # checking only the patched bytes would pass just as happily if the base
    # ROM had always held a goto here, which would mean the injector was doing
    # nothing.
    _eo = egg_hook.SPLICE_FILE_OFF
    _n = len(egg_hook.SPLICE_ORIG)
    ok(bytes(orig[_eo:_eo + _n]) == egg_hook.SPLICE_ORIG,
       "base ROM still holds the stock hatch tail at the splice site")
    _spl = bytes(patched[_eo:_eo + _n])
    ok(_spl[0] == 0x05 and struct.unpack_from("<I", _spl, 1)[0] == EGG_TAIL_ADDR,
       f"hatch script tail overlaid with `goto <egg tail>` ({_spl.hex()})")
    _to = EGG_TAIL_ADDR & 0x01FFFFFF
    _tail = bytes(patched[_to:_to + 11])
    ok(_tail[0] == 0x25
       and struct.unpack_from("<H", _tail, 1)[0] == egg_hook.SPECIAL_HATCH
       and _tail[3] == 0x27
       and _tail[4] == egg_hook.OPCODE_RELEASEALL
       and _tail[5] == 0x23
       and _tail[10] == 0x02,
       f"egg tail replays hatch/waitstate/releaseall, callnative, end ({_tail.hex()})")
    # ORDERING IS LOAD-BEARING, exactly as for the activation sweep above: run
    # before the waitstate the sweep sees an egg, and its own egg exemption
    # then keeps the off-roster hatchling.
    ok(struct.unpack_from("<I", _tail, 6)[0] == sweep and _tail.index(b"\x27") < 5,
       "the egg tail's native IS the activation sweep, after the waitstate")
    ok(struct.unpack_from("<I", patched, egg_hook.CALLER_POOL_OFF)[0]
       == egg_hook.SCRIPT_ENTRY,
       "the field-control hatch caller still points at the hooked script")

    print("[9d] PC-exit sweep -- the withdraw-path hole")
    # ../game_plans/rowe_parity.md §13.24/§13.26c. Same shape as the egg hook,
    # pinned the same way, in BOTH directions, and for BOTH PC access scripts --
    # checking only one would leave the other free to be unhooked or to point at
    # the wrong tail.
    for _i, (_pr, _pf, _porig, _ptxt) in enumerate(pc_hook.SITES):
        _pn = len(_porig)
        ok(bytes(orig[_pf:_pf + _pn]) == _porig,
           f"[PC{_i}] base ROM still holds the stock PC script tail "
           f"({bytes(orig[_pf:_pf + _pn]).hex()})")
        _pspl = bytes(patched[_pf:_pf + _pn])
        _want_tail = PC_TAIL_ADDR + _i * PC_TAIL_SPACING
        ok(_pspl[0] == 0x05
           and struct.unpack_from("<I", _pspl, 1)[0] == _want_tail,
           f"[PC{_i}] PC script tail overlaid with `goto <PC tail>` "
           f"({_pspl.hex()})")
        _pto = _want_tail & 0x01FFFFFF
        _pt = bytes(patched[_pto:_pto + pc_hook.TAIL_LEN])
        # ORDERING IS LOAD-BEARING: the sweep must run AFTER the waitstate.
        # Before it the storage UI has not opened, so the sweep would see the
        # party the player walked IN with -- a silent no-op that still passes
        # any "the callnative is present" check.
        # ⭐ And the goto must rejoin THIS site's own caller: a tail that
        # rejoined the other one would look perfectly well-formed and would
        # send the player to the wrong PC menu on exit.
        ok(_pt[0] == 0x25
           and struct.unpack_from("<H", _pt, 1)[0] == pc_hook.SPECIAL_PC
           and _pt[3] == 0x27                                 # waitstate
           and _pt[4] == pc_hook.OPCODE_CALLNATIVE
           and _pt[9] == 0x05                                 # goto
           and struct.unpack_from("<I", _pt, 10)[0]
               == struct.unpack_from("<I", _porig, 5)[0],
           f"[PC{_i}] PC tail replays special/waitstate, then callnative, then "
           f"a goto back into its OWN caller ({_pt.hex()})")
        ok(struct.unpack_from("<I", _pt, 5)[0] == sweep
           and _pt.index(b"\x27") < 4,
           f"[PC{_i}] the PC tail's native IS the activation sweep, and runs "
           f"after the PC's waitstate "
           f"(tail {struct.unpack_from('<I', _pt, 5)[0]:#x}, sweep {sweep:#x})")
        ok(struct.unpack_from("<I", patched, _ptxt)[0] == pc_hook.PC_TEXT_PTR,
           f"[PC{_i}] the hooked script is still the PC access script "
           f"({struct.unpack_from('<I', patched, _ptxt)[0]:#x})")

    print("[10] trade junctions + wrappers")
    tj_ok = True
    for j in TRADE_JUNCTIONS:
        if orig[j:j + 17] != TRADE_JUNCTION_BYTES:
            tj_ok = False
    ok(tj_ok, "all 4 original 17-byte junctions present")
    wrap_ok = True
    for j in TRADE_JUNCTIONS:
        if patched[j] != 0x05:  # goto
            wrap_ok = False; continue
        w = struct.unpack_from("<I", patched, j + 1)[0] & 0x01FFFFFF
        # wrapper: copyvar 0x8004,0x8008
        if patched[w:w + 5] != bytes([0x19, 0x04, 0x80, 0x08, 0x80]):
            wrap_ok = False
        # find resume goto == junction+17
        resume = 0x08000000 + j + 17
        if struct.pack("<I", resume) not in bytes(patched[w:w + 0x30]):
            wrap_ok = False
    ok(wrap_ok, "junctions overlaid -> wrappers (copyvar + resume goto == junction+17)")
    recv_ok = all(1 <= struct.unpack_from("<H", orig, TRADE_TABLE + k * 60 + 14)[0] < 1489
                  for k in range(4))
    ok(recv_ok, "sIngameTrades received-species fields sane (4 entries)")

    print("[11] wild-encounter hook + trampoline")
    ok(decode_bl(orig, WILD_BL_SITE) == CREATE_MON_WITH_IVS,
       "wild BL originally -> CreateMonWithIVs-simple")
    ok(decode_bl(patched, WILD_BL_SITE) == WILD_STUB_ADDR,
       "wild BL retargeted -> wild entry stub")
    _ws = WILD_STUB_ADDR & 0x01FFFFFF
    ok(bytes(patched[_ws:_ws + 12])
       == struct.pack("<HHHHI", 0xB408, 0x4B01, 0x4718, 0x46C0, WILD_TRAMPOLINE_ADDR | 1),
       "wild stub = push {r3}; ldr r3,=veneer; bx r3 (saves the fixedIV it clobbers)")
    _wlen = len((ROOT / "build" / "wtramp.bin").read_bytes())
    wt = patched[WILD_TRAMPOLINE_ADDR & 0x01FFFFFF: (WILD_TRAMPOLINE_ADDR & 0x01FFFFFF) + _wlen]
    ok(wt[0:4] == bytes([0x08, 0xBC, 0x1D, 0xB5]),
       "wild veneer starts pop {r3}; push {r0,r2,r3,r4,lr}")
    gated_word, orig_word = struct.unpack_from("<II", wt, _wlen - 8)
    ok(0x08ED2200 <= (gated_word & ~1) < 0x08EDA000,
       f"wild trampoline's long-call literal -> main shim blob ({gated_word:#x})")
    ok((orig_word & ~1) == CREATE_MON_WITH_IVS,
       f"wild trampoline's tail-jump literal -> untouched CreateMonWithIVs ({orig_word:#x})")

    print("[12] wild pool data + legendary exclusion")
    wildpool = (CM / "wildpool.bin").read_bytes()
    ok(len(wildpool) == NUM_CHARACTERS * WILDPOOL_STRIDE * 4, "wildpool.bin size matches stride")
    wp_off = WILDPOOL_ADDR & 0x01FFFFFF
    ok(patched[wp_off:wp_off + len(wildpool)] == wildpool, "wildpool in-ROM == wildpool.bin")
    sys.path.insert(0, str(CM))
    from emit_characters import LEGENDARY_BASES
    import map_species as _M
    name_to_const, _ = _M.load_donor()
    const_to_name = {v: k for k, v in name_to_const.items()}
    legend_names = {const_to_name[c] for c in LEGENDARY_BASES if c in const_to_name}
    sp_table = json.loads((CM / "rom_species_table.json").read_text())["species"]
    # Exempt by character INDEX, not by name. The name-keyed exemption that used
    # to live here still passed while the shim's hardcoded TOBIAS_CHAR_ID pointed
    # at Volo -- it was checking the data, which was right, and the rate branch,
    # which was wrong, went unexamined. tobias_id is the value check [16] then
    # asserts the compiled shim actually agrees with.
    tobias_id = next((i + 1 for i, c in enumerate(manifest)
                      if c["character"] == "Tobias"), 0)
    leaks = 0
    empty_pool_but_nonempty_roster = 0
    for ci, c in enumerate(manifest):
        rec = wildpool[ci * WILDPOOL_STRIDE * 4:(ci + 1) * WILDPOOL_STRIDE * 4]
        n_entries = 0
        for k in range(WILDPOOL_STRIDE):
            sid, lvl, _pad = struct.unpack_from("<HBB", rec, k * 4)
            if sid == 0:
                break
            n_entries += 1
            if sp_table.get(str(sid)) in legend_names:
                if ci + 1 == tobias_id:
                    pass  # legendary-INCLUSIVE by design (Latios @1%%, user spec 2026-07-23)
                else:
                    leaks += 1
        if n_entries == 0 and c.get("starter_count", 0) > 0:
            empty_pool_but_nonempty_roster += 1
    ok(leaks == 0, f"no legendary species in any character's wild pool ({leaks} leaks)")
    ok(empty_pool_but_nonempty_roster == 0,
       "every character with a non-legendary roster has a non-empty wild pool")

    print("[13] CM flag id survives the engine's sweeps")
    src = (ROOT / "src" / "character_mode.c").read_text()
    m = re.search(r"#define\s+FLAG_CHARACTER_MODE\s+(0x[0-9A-Fa-f]+)", src)
    flag = int(m.group(1), 16) if m else None
    ok(flag is not None, "FLAG_CHARACTER_MODE parsed from src/character_mode.c")
    # ClearTempFieldEventData() memsets flags 0x000-0x01F on every map load;
    # ClearDailyFlags() memsets flags 0x920-0x95F on every RTC day rollover.
    # A flag in either range silently deactivates Character Mode mid-save --
    # that was the 0x945 bug (fixed 2026-07-24). Both ranges are re-derived
    # from the ROM below rather than trusted as constants.
    ok(not (TEMP_FLAGS_START <= flag <= TEMP_FLAGS_END),
       f"flag {flag:#x} outside the temp-flag sweep "
       f"({TEMP_FLAGS_START:#x}-{TEMP_FLAGS_END:#x})")
    ok(not (DAILY_FLAGS_START <= flag <= DAILY_FLAGS_END),
       f"flag {flag:#x} outside the daily-flag sweep "
       f"({DAILY_FLAGS_START:#x}-{DAILY_FLAGS_END:#x})")
    # ClearDailyFlags is `ldr r0,[gSaveBlock1Ptr]; ldr r3,=off; mov ip,r3;
    # push {lr}; movs r2,#8; movs r1,#0; add r0,ip; bl memset` -- find it and
    # confirm the byte range it wipes really is the one we excluded above.
    sig = bytes.fromhex("9c4600b5082200216044")
    i = orig.find(sig)
    ok(i != -1, "ClearDailyFlags located in the original ROM")
    if i != -1:
        swept_off = struct.unpack_from("<I", orig, i + 22)[0]
        first = SB1_FLAGS_OFF + DAILY_FLAGS_START // 8
        ok(swept_off == first,
           f"ClearDailyFlags wipes SB1+{swept_off:#x} == flags[{DAILY_FLAGS_START:#x}] "
           f"(8 B); our flag byte is SB1+{SB1_FLAGS_OFF + flag // 8:#x}")
    # No script anywhere in the ROM touches it (setflag/clearflag/checkflag).
    refs = sum(orig.count(bytes([op]) + struct.pack("<H", flag))
               for op in (SCR_SETFLAG, SCR_CLEARFLAG, SCR_CHECKFLAG))
    ok(refs == 0, f"no script setflag/clearflag/checkflag references flag {flag:#x} ({refs})")

    print("[15] mugshot renderer (Phase 3 render surface)")
    # NOT `if is_file()` -- a missing build/character_sprite.bin (e.g. after a
    # clean) silently dropped this check and the suite still reported success,
    # 49 -> 48 passed, exit 0. This is the ONLY check binding the shipped ROM to
    # the compiled renderer, so its absence must FAIL, not vanish.
    _mug_bin = ROOT / "build" / "character_sprite.bin"
    ok(_mug_bin.is_file(),
       "build/character_sprite.bin present (required to bind the ROM to the "
       "compiled renderer; rebuild if this fails)")
    if _mug_bin.is_file():
        _mug_blob = _mug_bin.read_bytes()
        ok(patched[_m:_m + len(_mug_blob)] == _mug_blob,
           f"renderer blob in ROM == build/character_sprite.bin ({len(_mug_blob)} B)")
    ok(patched[_m + 1] == 0xB5, "renderer starts with push {..,lr}")

    # The two callnative operands are re-derived from the ROM: find both 0x23
    # ops inside the script window and check where they point.
    _mug_ops = []
    _mug_lo, _mug_hi = 0xEE3800, 0xEE3B00
    _mug_i = _mug_lo
    while _mug_i < _mug_hi - 5:
        if patched[_mug_i] == 0x23:
            _mug_t = struct.unpack_from("<I", patched, _mug_i + 1)[0]
            if CM_MUGSHOT_ADDR <= (_mug_t & ~1) < CM_MUGSHOT_ADDR + _mugshot_len:
                _mug_ops.append(_mug_t)
        _mug_i += 1
    ok(len(_mug_ops) == 2, f"script names exactly two mugshot entry points ({len(_mug_ops)})")
    ok(all(a & 1 for a in _mug_ops), "both mugshot operands are Thumb pointers")
    ok(len(set(_mug_ops)) == 2, "show and hide are distinct entry points")

    # Re-locate the SpriteTemplate and check every pointer it hands the engine.
    # A wrong address here draws garbage rather than crashing.
    _MUG_ANIM, _MUG_AFFINE, _MUG_CB = 0x08A500CC, 0x08A500D0, 0x0800414D
    _mug_tmpl = None
    for _mug_o in range(_m, _mend - 24, 4):
        _mug_w = struct.unpack_from("<5I", patched, _mug_o + 4)
        if _mug_w[1] == _MUG_ANIM and _mug_w[3] == _MUG_AFFINE and _mug_w[4] == _MUG_CB:
            _mug_tmpl = _mug_o
            break
    ok(_mug_tmpl is not None, "SpriteTemplate located in the renderer blob")
    if _mug_tmpl is not None:
        _mug_tt, _mug_pt = struct.unpack_from("<HH", patched, _mug_tmpl)
        _mug_oam, _x1, _mug_img, _x2, _x3 = struct.unpack_from("<5I", patched, _mug_tmpl + 4)
        ok(_mug_tt != _mug_pt and 0xFFFF not in (_mug_tt, _mug_pt),
           f"template tile/palette tags distinct and non-TAG_NONE ({_mug_tt:#x}/{_mug_pt:#x})")
        ok(_mug_img == 0, "template images == NULL (required when tileTag != TAG_NONE)")
        _mug_oam_in = CM_MUGSHOT_ADDR <= _mug_oam < CM_MUGSHOT_ADDR + _mugshot_len
        ok(_mug_oam_in, f"template oam pointer inside the renderer blob ({_mug_oam:#x})")
        if _mug_oam_in:
            _a0, _a1, _a2, _a3 = struct.unpack_from("<4H", patched, _mug_oam & 0x01FFFFFF)
            ok((_a0 >> 14) == 0 and ((_a0 >> 13) & 1) == 0
               and (_a1 >> 14) == 3 and ((_a2 >> 10) & 3) == 0,
               f"OAM describes a 64x64 4bpp square sprite at priority 0 "
               f"(attr0={_a0:#06x} attr1={_a1:#06x} attr2={_a2:#06x})")

    print("[17] 1%% legendary wild encounters")
    # Re-derived from characters_manifest.json rather than read back from the
    # .bin, so agreeing with itself is not enough.
    _lg_blob = (CM / "legendaries.bin").read_bytes()
    _lg_off = LEGENDARY_ADDR & 0x01FFFFFF
    ok(patched[_lg_off:_lg_off + len(_lg_blob)] == _lg_blob,
       f"legendaries in-ROM == legendaries.bin ({len(_lg_blob)} B)")
    _lg_want = sorted({s for c in manifest
                       for s in c["roster_species_ids"][c["starter_count"]:]})
    ok(len(_lg_want) == LEGENDARY_COUNT,
       f"distinct legendaries re-derived from the manifest == "
       f"emitter's count ({len(_lg_want)} vs {LEGENDARY_COUNT})")
    ok(len(_lg_blob) == LEGENDARY_COUNT * 4 + NUM_CHARACTERS * 4,
       "legendaries.bin size == ids + flags + per-character masks")
    _lg_ids = list(struct.unpack_from(f"<{LEGENDARY_COUNT}H", _lg_blob, 0))
    _lg_flags = list(struct.unpack_from(f"<{LEGENDARY_COUNT}H", _lg_blob,
                                        LEGENDARY_COUNT * 2))
    ok(_lg_ids == _lg_want, "in-ROM legendary ids == manifest-derived set")

    # Flag hygiene. Every one of these ranges has already cost this repo real
    # time: 0x945 sat in the daily sweep and switched Character Mode off at
    # midnight, and anything above 0x95F is not in the flags array at all.
    ok(len(set(_lg_flags)) == LEGENDARY_COUNT,
       f"all {LEGENDARY_COUNT} legendary flags distinct")
    _lg_oob = [f for f in _lg_flags if f > FLAG_SPACE_END]
    ok(not _lg_oob, f"every legendary flag inside the flags array "
                    f"(<= {FLAG_SPACE_END:#x}); out of bounds: "
                    f"{[hex(f) for f in _lg_oob]}")
    _lg_temp = [f for f in _lg_flags if TEMP_FLAGS_START <= f <= TEMP_FLAGS_END]
    ok(not _lg_temp, f"no legendary flag in the temp sweep "
                     f"({TEMP_FLAGS_START:#x}-{TEMP_FLAGS_END:#x}): "
                     f"{[hex(f) for f in _lg_temp]}")
    _lg_daily = [f for f in _lg_flags if DAILY_FLAGS_START <= f <= DAILY_FLAGS_END]
    ok(not _lg_daily, f"no legendary flag in the daily sweep "
                      f"({DAILY_FLAGS_START:#x}-{DAILY_FLAGS_END:#x}) -- a flag "
                      f"here would un-catch every legendary at midnight: "
                      f"{[hex(f) for f in _lg_daily]}")
    _lg_cmflag = re.search(r"#define\s+FLAG_CHARACTER_MODE\s+(0x[0-9A-Fa-f]+)",
                           (ROOT / "src" / "character_mode.c").read_text())
    ok(_lg_cmflag and int(_lg_cmflag.group(1), 16) not in _lg_flags,
       "no legendary flag collides with FLAG_CHARACTER_MODE")
    _lg_refs = {f: sum(orig.count(bytes([op]) + struct.pack("<H", f))
                       for op in (SCR_SETFLAG, SCR_CLEARFLAG, SCR_CHECKFLAG))
                for f in _lg_flags}
    _lg_used = {hex(f): n for f, n in _lg_refs.items() if n}
    ok(not _lg_used,
       f"no script setflag/clearflag/checkflag touches any legendary flag "
       f"({_lg_used})")

    # Per-character masks, re-derived. The bit order here is the contract the
    # shim indexes sLegendaryIds with; getting it backwards would offer the
    # wrong legendary and still look plausible.
    _lg_maskoff = LEGENDARY_COUNT * 4
    _lg_idx = {s: i for i, s in enumerate(_lg_ids)}
    _lg_bad, _lg_with = [], 0
    for _lg_ci, _lg_c in enumerate(manifest):
        _lg_want_mask = 0
        for _lg_s in _lg_c["roster_species_ids"][_lg_c["starter_count"]:]:
            _lg_want_mask |= 1 << _lg_idx[_lg_s]
        _lg_got, = struct.unpack_from("<I", _lg_blob, _lg_maskoff + _lg_ci * 4)
        if _lg_got != _lg_want_mask:
            _lg_bad.append(_lg_c["character"])
        if _lg_want_mask:
            _lg_with += 1
    ok(not _lg_bad,
       f"every character's legendary mask matches their roster "
       f"({len(_lg_bad)} wrong: {_lg_bad[:5]})")
    ok(0 < _lg_with < NUM_CHARACTERS,
       f"some characters have a legendary and some do not ({_lg_with} of "
       f"{NUM_CHARACTERS}) -- neither all nor nothing")
    # No legendary may be reachable through the ORDINARY 10% pool -- that is what
    # keeps the two rates distinct -- EXCEPT Tobias, whose pool is deliberately
    # legendary-inclusive (Latios at 1%, user spec 2026-07-23) and who carries
    # the same exemption in check [12].
    # ⚠️ Tobias is NOT double-served: his whole roster is that one Latios, so it
    # sits in his starter slice and his legendary MASK IS ZERO -- the 1% roll
    # skips him entirely and his Latios stays repeatable via the pool, which is
    # what the spec wants for an all-legendary roster. Do not "fix" the mask.
    _lg_leak = []
    for _lg_ci, _lg_c in enumerate(manifest):
        if _lg_ci + 1 == tobias_id:
            continue
        _lg_rec = wildpool[_lg_ci * WILDPOOL_STRIDE * 4:
                           (_lg_ci + 1) * WILDPOOL_STRIDE * 4]
        for _lg_k in range(WILDPOOL_STRIDE):
            _lg_sid, = struct.unpack_from("<H", _lg_rec, _lg_k * 4)
            if _lg_sid == 0:
                break
            if _lg_sid in _lg_idx:
                _lg_leak.append((_lg_c["character"], _lg_sid))
    ok(not _lg_leak,
       f"no legendary id in any ordinary wild pool except Tobias's "
       f"({len(_lg_leak)} leaks: {_lg_leak[:5]})")
    _lg_tob = manifest[tobias_id - 1] if tobias_id else None
    ok(_lg_tob is None or not _lg_tob["roster_species_ids"][_lg_tob["starter_count"]:],
       "Tobias's legendary mask is empty -- his Latios stays repeatable via the "
       "pool rather than being retired on catch by the 1% roll")

    print("[19] in-game roster display: family roots")
    # ⚠️ Every local here is _rr*-prefixed, same reason as section 15's _mug*
    # and section 16's _fp*: a bare `_p` shadows the module-level PASS COUNTER.
    #
    # Re-derived from characters_manifest.json, never read back from the .bin --
    # a blob checked against itself agrees by construction. The dedup the
    # emitter applies is re-applied here independently; if the two ever disagree
    # the entry table stops lining up and every later character fails, which is
    # the loud failure an off-by-one in a packed table should produce.
    _rr_file = (CM / "roster_roots.bin").read_bytes()
    _rr_off = ROSTER_ROOTS_ADDR & 0x01FFFFFF
    ok(patched[_rr_off:_rr_off + len(_rr_file)] == _rr_file,
       f"roster roots in-ROM == roster_roots.bin ({len(_rr_file)} B)")
    # ⭐ EVERY STRUCTURAL CHECK BELOW READS THE BUILT ROM, NOT THE .bin.
    # The first cut read _rr_file throughout and the negative test caught it
    # immediately: seven of nine checks could not be made to fail by corrupting
    # the ROM, because they were re-deriving the manifest against the very file
    # the ROM was built from. Same shape as check [16] and the Battle Pyramid
    # guard -- assert on what SHIPPED, not on the input that produced it.
    _rr_blob = patched[_rr_off:_rr_off + len(_rr_file)]
    _rr_esz = _ROOTS["entry_size_bytes"]
    _rr_rootoff = NUM_CHARACTERS * _rr_esz
    ok(_rr_rootoff == _ROOTS["roots_offset_bytes"],
       f"roots[] offset re-derived from NUM_CHARACTERS == manifest "
       f"({_rr_rootoff} vs {_ROOTS['roots_offset_bytes']})")
    ok(len(_rr_file) == _rr_rootoff + _ROOTS["total_roots"] * 2,
       "roster_roots.bin size == entry table + one u16 per root")

    # The species name table this feature hands straight to the list menu. Read
    # out of the BUILT ROM at base + id*stride, not out of the JSON dump, so
    # this proves the exact pointer arithmetic the shim will do lands on a real
    # name -- a root whose name is blank would draw an empty row.
    _rr_sp_base = int(_ROOTS["species_table_base"], 16)
    _rr_sp_stride = _ROOTS["species_table_stride"]

    _rr_bad_entry, _rr_bad_name, _rr_cursor = [], [], 0
    for _rr_ci, _rr_c in enumerate(manifest):
        _rr_want = list(dict.fromkeys(_rr_c["roster_species_ids"]))
        _rr_first, _rr_count = struct.unpack_from("<HH", _rr_blob, _rr_ci * _rr_esz)
        if (_rr_first, _rr_count) != (_rr_cursor, len(_rr_want)):
            _rr_bad_entry.append((_rr_c["character"], _rr_first, _rr_count,
                                  _rr_cursor, len(_rr_want)))
        # Read defensively: a bent first_root/count can point past the blob,
        # and an exception here would abort the entire verifier instead of
        # failing this one check.
        _rr_lo = _rr_rootoff + _rr_first * 2
        if _rr_count and _rr_lo + _rr_count * 2 <= len(_rr_blob):
            _rr_got = list(struct.unpack_from(f"<{_rr_count}H", _rr_blob, _rr_lo))
        elif _rr_count:
            _rr_got = None          # out of range -- cannot equal _rr_want
        else:
            _rr_got = []
        if _rr_got != _rr_want:
            _rr_bad_entry.append((_rr_c["character"], "roots differ"))
        for _rr_s in (_rr_got or []):
            _rr_nm = patched[_rr_sp_base + _rr_s * _rr_sp_stride:
                             _rr_sp_base + _rr_s * _rr_sp_stride + 11]
            # 0xFF terminates a Gen 3 string; 0x00 is the blank-name filler the
            # unused slots carry.
            if not _rr_nm or _rr_nm[0] in (0xFF, 0x00):
                _rr_bad_name.append((_rr_c["character"], _rr_s))
        _rr_cursor += len(_rr_want)

    ok(not _rr_bad_entry,
       f"every character's (first,count) and root slice re-derive from the "
       f"manifest ({len(_rr_bad_entry)} bad: {_rr_bad_entry[:3]})")
    # ⚠️ Summed from the BLOB'S OWN counts, not from the manifest. The first
    # cut accumulated len(manifest roots) here, so it re-derived
    # total_roots from total_roots and could never disagree with itself --
    # "a check that cannot fail", caught by case 6 of the negative test.
    _rr_tiled, _rr_gap = 0, []
    for _rr_ci in range(NUM_CHARACTERS):
        _rr_f, _rr_n = struct.unpack_from("<HH", _rr_blob, _rr_ci * _rr_esz)
        if _rr_f != _rr_tiled:
            _rr_gap.append((_rr_ci, _rr_f, _rr_tiled))
        _rr_tiled += _rr_n
    ok(not _rr_gap and _rr_tiled == _ROOTS["total_roots"],
       f"entries tile roots[] exactly, no gap and no overlap "
       f"({_rr_tiled} vs {_ROOTS['total_roots']}; "
       f"{len(_rr_gap)} discontinuities {_rr_gap[:3]})")
    ok(not _rr_bad_name,
       f"every root resolves to a non-empty name in the BUILT ROM's species "
       f"table ({len(_rr_bad_name)} blank: {_rr_bad_name[:5]})")

    # ⚠️ Probe a character FAR from the base. "A table probe at id 1 cannot
    # catch a stride error" is a recorded trap in this workspace -- record 0
    # starts at byte 0 and reads correctly under any stride.
    _rr_late = NUM_CHARACTERS - 1
    _rr_lf, _rr_lc = struct.unpack_from("<HH", _rr_blob, _rr_late * _rr_esz)
    _rr_lwant = list(dict.fromkeys(manifest[_rr_late]["roster_species_ids"]))
    ok(_rr_lc == len(_rr_lwant) and list(struct.unpack_from(
        f"<{_rr_lc}H", _rr_blob, _rr_rootoff + _rr_lf * 2)) == _rr_lwant
        if _rr_lc else _rr_lc == len(_rr_lwant),
       f"late probe: character #{_rr_late + 1} "
       f"({manifest[_rr_late]['character']}) reads back its own "
       f"{len(_rr_lwant)} roots")

    # The empty rosters are hidden by the threshold, so no player reaches them
    # -- but they still occupy a record, and a consumer that assumes >= 1 row
    # would read another character's roots. Pin that they are really empty.
    _rr_empty = [c["character"] for ci, c in enumerate(manifest)
                 if struct.unpack_from("<HH", _rr_blob, ci * _rr_esz)[1] == 0]
    ok(_rr_empty == _ROOTS["empty_roster"],
       f"characters with zero roots in-ROM == the emitter's list "
       f"({_rr_empty} vs {_ROOTS['empty_roster']})")
    ok(all(manifest[ci]["hidden"] for ci, c in enumerate(manifest)
           if struct.unpack_from("<HH", _rr_blob, ci * _rr_esz)[1] == 0),
       "every zero-root character is hidden, so the screen can never be "
       "opened on an empty list")

    print("[20] roster display: relocated dynmultichoice callback table")
    # ⚠️ _dy*-prefixed locals, same reason as [19]'s _rr*: a bare `_p` or `_f`
    # shadows the module-level PASS/FAIL counters.
    # Every check reads the BUILT ROM, and the expected copy comes from the BASE
    # ROM's bytes -- never from a constant restating them.
    _dy_new = DYN_EVENT_TABLE_ADDR & 0x01FFFFFF
    _dy_old = DYN_EVENT_TABLE_ORIG & 0x01FFFFFF
    _dy_n = DYN_EVENT_ORIG_ENTRIES * DYN_EVENT_ENTRY_SIZE
    ok(patched[_dy_new:_dy_new + _dy_n] == orig[_dy_old:_dy_old + _dy_n],
       f"entries [0..{DYN_EVENT_ORIG_ENTRIES - 1}] at {DYN_EVENT_TABLE_ADDR:#x} "
       f"== the base ROM's table at {DYN_EVENT_TABLE_ORIG:#x} ({_dy_n} B)")
    # Slot [ROSTER_CB_SET] is the roster display's set: its three callbacks,
    # read from the linked ELF, each with the Thumb bit (the engine BLXes them).
    _dy_rs = _elf_syms("roster_display.elf")
    _dy_want = b"".join(struct.pack("<I", _dy_rs[n] | 1) for n in (
        "CM_RosterMenu_OnInit", "CM_RosterMenu_OnSelectionChanged",
        "CM_RosterMenu_OnDestroy"))
    _dy_res = patched[_dy_new + ROSTER_CB_SET * DYN_EVENT_ENTRY_SIZE:
                      _dy_new + (ROSTER_CB_SET + 1) * DYN_EVENT_ENTRY_SIZE]
    ok(_dy_res == _dy_want,
       f"slot [{ROSTER_CB_SET}] == the roster set's OnInit/OnSelectionChanged/"
       f"OnDestroy from roster_display.elf, Thumb bit set ({_dy_res.hex()})")
    for _dy_r in DYN_EVENT_TABLE_REFS:
        _dy_v = struct.unpack_from("<I", patched, _dy_r)[0]
        ok(_dy_v == DYN_EVENT_TABLE_ADDR,
           f"literal {_dy_r + 0x08000000:#x} -> {_dy_v:#x} "
           f"(want {DYN_EVENT_TABLE_ADDR:#x})")
    # Exhaustion: nothing in the built ROM still points at the old table, and
    # exactly the three literals point at the new one. Word-aligned AND
    # unaligned: script operands are unaligned u32s.
    _dy_oldpat = struct.pack("<I", DYN_EVENT_TABLE_ORIG)
    _dy_newpat = struct.pack("<I", DYN_EVENT_TABLE_ADDR)
    _dy_left, _dy_i = [], patched.find(_dy_oldpat)
    while _dy_i != -1:
        _dy_left.append(_dy_i + 0x08000000)
        _dy_i = patched.find(_dy_oldpat, _dy_i + 1)
    _dy_newrefs, _dy_i = [], patched.find(_dy_newpat)
    while _dy_i != -1:
        _dy_newrefs.append(_dy_i)
        _dy_i = patched.find(_dy_newpat, _dy_i + 1)
    ok(not _dy_left and sorted(_dy_newrefs) == sorted(DYN_EVENT_TABLE_REFS),
       f"no reference to the old table remains ({[hex(a) for a in _dy_left]}), "
       f"and the new one has exactly the 3 literals "
       f"({[hex(a + 0x08000000) for a in _dy_newrefs]})")
    # The literals are the ones the table-indexing code actually reads: each
    # load is a Thumb `ldr rX, [pc, #imm]` whose target is that literal.
    _dy_badld = []
    for _dy_ia, _dy_lit in DYN_EVENT_TABLE_LOADS:
        _dy_h = struct.unpack_from("<H", patched, _dy_ia - 0x08000000)[0]
        _dy_t = ((_dy_ia + 4) & ~3) + (_dy_h & 0xFF) * 4
        if _dy_h >> 11 != 0b01001 or _dy_t != _dy_lit:
            _dy_badld.append((hex(_dy_ia), hex(_dy_h), hex(_dy_t)))
    ok(not _dy_badld,
       f"all {len(DYN_EVENT_TABLE_LOADS)} table loads are pc-relative ldr's of "
       f"the repointed literals ({_dy_badld})")
    # ⭐ Why slot [2] is usable at all: NONE is 0xFF here, not 2 as in the
    # donor's enum. Each load is preceded (within 16 B) by `cmp r1, #255`
    # (0x29FF); if a rebuilt ROM ever tested `cmp r1, #2` instead, slot [2]
    # would silently be the NONE sentinel and its callbacks would never run.
    _dy_nocmp = [hex(_dy_ia) for _dy_ia, _ in DYN_EVENT_TABLE_LOADS
                 if not any(struct.unpack_from("<H", patched,
                                               _dy_ia - 0x08000000 - k)[0] == 0x29FF
                            for k in range(2, 18, 2))]
    ok(not _dy_nocmp,
       f"every load is gated by `cmp r1, #255` (NONE = 0xFF), so slot [2] is a "
       f"real set ({_dy_nocmp})")

    print("[21] roster display: entry scripts + code")
    # _rd*-prefixed locals (a bare _p/_f shadows the pass/fail counters).
    _rd_bin = (ROOT / "build" / "roster_display.bin").read_bytes()
    _rd_off = ROSTER_MENU_ADDR & 0x01FFFFFF
    ok(patched[_rd_off:_rd_off + len(_rd_bin)] == _rd_bin,
       f"roster code in-ROM == roster_display.bin ({len(_rd_bin)} B @ {ROSTER_MENU_ADDR:#x})")
    # Compiled constants, read out of the SHIPPED code: the roots blob's entry
    # table and roots[] start as literals, and the character bound as
    # `cmp rN, #NUM_CHARACTERS-1`. A stale -D fails here, not as a wrong row.
    _rd_code = patched[_rd_off:_rd_off + len(_rd_bin)]
    _rd_lits = {struct.unpack_from("<I", _rd_code, i)[0]
                for i in range(0, len(_rd_code) - 3, 4)}
    _rd_hw = {struct.unpack_from("<H", _rd_code, i)[0]
              for i in range(0, len(_rd_code) - 1, 2)}
    ok(ROSTER_ROOTS_ADDR in _rd_lits
       and ROSTER_ROOTS_ADDR + _ROOTS["roots_offset_bytes"] in _rd_lits
       and any((h & 0xF8FF) == (0x2800 | (NUM_CHARACTERS - 1)) for h in _rd_hw),
       f"compiled roster code carries ROSTER_ROOTS_ADDR, roots[] at "
       f"+{_ROOTS['roots_offset_bytes']}, and cmp #{NUM_CHARACTERS - 1}")

    # The pre-entries were APPENDED: the clipboard's sits exactly where the old
    # blob ended, so no byte naming_open.ss depends on moved.
    _rd_clip = struct.unpack_from("<I", patched, BG_EVENT_PTR_OFF)[0]
    _rd_bed = struct.unpack_from("<I", patched, BEDROOM_BG_PTR_OFF)[0]
    ok(_rd_clip == ORIG_CM_ENTRY + PRE_ROSTER_SCRIPT_LEN,
       f"clipboard pre-entry {_rd_clip:#x} starts exactly at the old blob's end "
       f"({ORIG_CM_ENTRY + PRE_ROSTER_SCRIPT_LEN:#x}): appended, not inserted")

    _rd_push = _elf_syms("roster_display.elf")["CM_RosterPushRows"] | 1
    _rd_open = _elf_syms("cm.elf")["CM_OpenCodeEntry"]

    def _rd_decode(ptr, stock):
        """Decode one pre-entry; return (ok, roster block address)."""
        o = ptr & 0x01FFFFFF
        d = patched
        i = o + 9                               # past checkflag + goto_if
        if d[i] != 0x69:                        # lockall
            return False, None
        i += 1
        if d[i] != 0xE3 or d[i + 10] != 0xFF or d[i + 11] != 3:
            return False, None                  # dynmultichoice, set NONE, 3 rows
        i += 12 + 3 * 4
        tgt = []
        for row in range(3):                    # compare 0x800D,row ; goto_if ==
            if d[i:i + 7] != bytes([0x21, 0x0D, 0x80]) + struct.pack("<H", row) + bytes([0x06, 0x01]):
                return False, None
            tgt.append(struct.unpack_from("<I", d, i + 7)[0])
            i += 11
        # row 1 lands on the accept path, whose first op is the
        # CM_OpenCodeEntry callnative; row 2 is the object's stock script
        acc = tgt[1] & 0x01FFFFFF
        good = (d[acc] == 0x23 and struct.unpack_from("<I", d, acc + 1)[0] == _rd_open | 1
                and tgt[2] == stock)
        return good, tgt[0]

    _rd_c_ok, _rd_c_roster = _rd_decode(_rd_clip, ORIG_CLIPBOARD)
    _rd_b_ok, _rd_b_roster = _rd_decode(_rd_bed, ORIG_CHEAT_DEVICE)
    ok(_rd_c_ok, "clipboard pre-entry: lockall, menu (set NONE, 3 rows), rows -> "
                 "roster / CM_OpenCodeEntry accept path / stock questionnaire")
    ok(_rd_b_ok, "bedroom pre-entry: same menu, rows -> roster / accept / stock cheat device")
    ok(_rd_c_roster is not None and _rd_c_roster == _rd_b_roster,
       "both pre-entries share one roster block")
    _rd_r = (_rd_c_roster or 0) & 0x01FFFFFF
    _rd_blk_ok = (
        patched[_rd_r] == 0x23
        and struct.unpack_from("<I", patched, _rd_r + 1)[0] == _rd_push
        and patched[_rd_r + 5:_rd_r + 12] == bytes([0x21, 0x0D, 0x80, 0, 0, 0x06, 0x01])
        and patched[_rd_r + 16] == 0xE3
        and patched[_rd_r + 16 + 10] == ROSTER_CB_SET
        and patched[_rd_r + 16 + 11] == 1
        and patched[_rd_r + 16 + 12:_rd_r + 16 + 16] == bytes(4))
    ok(_rd_blk_ok,
       f"roster block: callnative CM_RosterPushRows, skip on 0 rows, then the "
       f"STACK form (argc 1 + NULL) with callback set {ROSTER_CB_SET}")

    # The header (user ruling 2026-10-02: a hint line under "<name>'s roster").
    # Names: every record is the manifest character's names.bin entry, padded.
    _rdn_names = (ROOT / "tools" / "character_mode" / "names.bin").read_bytes()
    _rdn_chars = json.loads((ROOT / "tools" / "character_mode"
                             / "characters_manifest.json").read_text())["characters"]
    _rdn_off = ROSTER_NAMES_ADDR & 0x01FFFFFF
    _rdn_bad = []
    for _rdn_i, _rdn_c in enumerate(_rdn_chars):
        _rdn_n = _rdn_names[_rdn_c["name_offset"]:_rdn_names.index(b"\xff", _rdn_c["name_offset"])]
        _rdn_rec = patched[_rdn_off + _rdn_i * ROSTER_NAME_STRIDE:
                           _rdn_off + (_rdn_i + 1) * ROSTER_NAME_STRIDE]
        if _rdn_rec[:len(_rdn_n)] != _rdn_n or _rdn_rec[len(_rdn_n)] != 0xFF:
            _rdn_bad.append(_rdn_c["character"])
    ok(len(_rdn_chars) == NUM_CHARACTERS and not _rdn_bad,
       f"every header name record matches names.bin for its character ({_rdn_bad[:3]})")
    # Code: the names blob, the text printer, and the hint string, compiled in.
    _rdn_hint = bytes.fromhex("bfeae3e0e9e8dde3e2e700d7e3e9e2e800e8e3e3adff")
    # GCC folds (id - 1) * stride into a base of ROSTER_NAMES_ADDR - stride.
    ok((ROSTER_NAMES_ADDR in _rd_lits or ROSTER_NAMES_ADDR - ROSTER_NAME_STRIDE in _rd_lits)
       and 0x08006415 in _rd_lits and _rdn_hint in _rd_code,
       "compiled roster code carries ROSTER_NAMES_ADDR, AddTextPrinterParameterized "
       "and the 'Evolutions count too.' hint")
    ok(struct.unpack_from("<H", patched, _rd_r + 16 + 3)[0] == ROSTER_LIST_TOP,
       f"the list opens at top {ROSTER_LIST_TOP}, under the 4-row header")

    # ⚠️ Every local below is _fp*-prefixed on purpose. A bare `_p` or `_f` here
    # shadows the module-level PASS/FAIL COUNTERS that the summary line reads,
    # and the run reports a nonsense total instead of a result (that once printed
    # "135160 passed, 0 failed"). Same trap as section 15's _mug* prefix.
    print("[16] compiled shim constants (read back out of the built ROM)")
    # THE CHECK THE OTHER FIFTEEN WERE MISSING. Every section above validates an
    # emitted .bin, a patched byte range, or the C source TEXT. None of them ever
    # looked at the value the compiler actually baked into the shim, which is why
    # WILDPOOL_STRIDE sat at 104 against 176-byte data, and TOBIAS_CHAR_ID at 182
    # (Volo) against Tobias at 183, for four days with a green suite.
    # src/character_mode.c exports CM_BuildFingerprint into its own .text.* slice
    # so the constants land in the spliced blob; we find it by its magic.
    _fp_magic = struct.pack("<I", CM_FINGERPRINT_MAGIC)
    _fp_region = patched[SHIM_ADDR & 0x01FFFFFF:
                         (SHIM_ADDR & 0x01FFFFFF) + SHIM_REGION]
    ok(_fp_region.count(_fp_magic) == 1,
       f"exactly one build fingerprint in the shim blob "
       f"({_fp_region.count(_fp_magic)} found)")
    if _fp_region.count(_fp_magic) == 1:
        _fp_at = _fp_region.find(_fp_magic)
        (_fp_sig, _fp_nchars, _fp_stride,
         _fp_tobias, _fp_bmstride) = struct.unpack_from("<5I", _fp_region, _fp_at)
        ok(_fp_sig == CM_FINGERPRINT_MAGIC, "fingerprint magic")
        ok(_fp_nchars == NUM_CHARACTERS,
           f"shim compiled NUM_CHARACTERS={_fp_nchars} == manifest {NUM_CHARACTERS}")
        ok(_fp_stride == WILDPOOL_STRIDE,
           f"shim compiled WILDPOOL_STRIDE={_fp_stride} == "
           f"wildpool_manifest pool_stride {WILDPOOL_STRIDE}")
        ok(_fp_tobias == tobias_id,
           f"shim compiled TOBIAS_CHAR_ID={_fp_tobias} == manifest index of "
           f"Tobias {tobias_id}"
           + (f" (would be {manifest[_fp_tobias - 1]['character']})"
              if 0 < _fp_tobias <= len(manifest) and _fp_tobias != tobias_id
              else ""))
        ok(_fp_bmstride == BITMAP_STRIDE,
           f"shim compiled BITMAP_STRIDE={_fp_bmstride} == {BITMAP_STRIDE}")
        # The stride is only correct if the shim's own view of the table also
        # fits the region the injector reserved -- catches a stride that agrees
        # with the manifest while the table itself was sized from something else.
        ok(_fp_nchars * _fp_stride * 4 == len(wildpool),
           f"shim's view of the wild pool ({_fp_nchars}x{_fp_stride}x4 = "
           f"{_fp_nchars * _fp_stride * 4} B) == wildpool.bin ({len(wildpool)} B)")

    # [17] Battle Pyramid guard.
    # CM_WildMonSpeciesGated refuses to override inside the Battle Pyramid,
    # because the pyramid's wild table stores INDICES in its species field and
    # GenerateBattlePyramidWildMon does wildMons[species - 1] on a 12-byte
    # stride. The guard calls the ROM's own predicate by hardcoded address, so
    # pin the bytes there: if that address ever meant something else, the shim
    # would be asking a different question and the override would silently come
    # back inside the pyramid.
    print("\n[17] Battle Pyramid guard")
    _INBP = 0x0808B034
    # Read out of this ROM 2026-08-20 -- byte-identical to Lazarus's predicate
    # at its own 0x0808C264. Do NOT hand-transcribe this from a disassembly
    # listing; the first attempt at exactly that in the sibling repo was wrong
    # in two bytes, which pins a signature that can never match.
    _sig = bytes.fromhex("064b5b8a18007b3b6a38ff38ff3b424250415a42534118437047")
    ok(bytes(patched[_INBP - 0x08000000: _INBP - 0x08000000 + len(_sig)]) == _sig,
       "InBattlePyramid signature intact at 0x0808B034")
    _lit = struct.unpack_from("<I", patched, 0x0808B050 - 0x08000000)[0]
    ok(_lit == 0x0200B04C,
       f"its gMapHeader literal is 0x0200B04C (got {_lit:#010x})")
    _src = (ROOT / "src" / "character_mode.c").read_text()
    ok("if (InBattlePyramid())" in _src,
       "the wild override still guards on InBattlePyramid")
    # .find(), not .index(): with the guard tampered away the latter raises and
    # the verifier dies mid-run, which is a crash rather than a reported FAIL.
    _g, _s = _src.find("if (InBattlePyramid())"), _src.find("wildSeed(species, level)")
    ok(_g != -1 and _s != -1 and _g < _s,
       "the guard precedes the seed draw, so nothing is consumed in the pyramid")
    # ⭐⭐ 2026-09-19 -- THE TWO CHECKS ABOVE ARE SUBSTRING TESTS STANDING IN FOR
    # AN EXPRESSION, which is Platinum's lesson #2 (../game_plans/rowe_parity.md,
    # workspace CLAUDE.md): they cannot tell a LIVE guard from one that is
    # commented out, has an empty body, or whose `return` was deleted -- every
    # one of those still contains the string and still precedes the seed draw.
    # This reads what the COMPILER baked in instead. The shim sits ~13 MB from
    # the predicate, far outside Thumb BL range, so it must reach it through a
    # literal; that literal is the only occurrence of the Thumb address in the
    # entire ROM, so its presence in the shim blob is an exact discriminator.
    _INBP_LIT = struct.pack("<I", _INBP | 1)
    _bp_blob = bytes(patched[SHIM_ADDR & 0x01FFFFFF:
                             (SHIM_ADDR & 0x01FFFFFF) + SHIM_REGION])
    ok(_bp_blob.count(_INBP_LIT) == 1,
       "the COMPILED shim carries InBattlePyramid's address as a literal "
       f"({_bp_blob.count(_INBP_LIT)} in the blob) -- a source-text check "
       "passes on a guard that is commented out; this one does not")

    # [18] Encounter marker.
    print("\n[18] encounter marker")
    _MARKER_ADDR, _MARKER_STRIDE = 0x08F12000, 64
    _TEXT_WILD = 0x084C646C
    _BL, _EXPAND, _TRAMP = 0x086EAA, 0x080876DC, TRAMPOLINE_BLOCK + 16
    _mk = (CM / "marker_strings.bin").read_bytes()
    ok(len(_mk) == (NUM_CHARACTERS + 1) * _MARKER_STRIDE,
       f"marker_strings.bin is {NUM_CHARACTERS}x{_MARKER_STRIDE} "
       f"({len(_mk)} B)")
    _in_rom = bytes(patched[_MARKER_ADDR - 0x08000000:
                            _MARKER_ADDR - 0x08000000 + len(_mk)])
    ok(_in_rom == _mk, "marker strings in ROM == marker_strings.bin")
    # The shim compares src against this exact address; if the string moved,
    # the marker would silently never fire.
    ok(bytes(patched[_TEXT_WILD - 0x08000000:_TEXT_WILD - 0x08000000 + 19])
       == bytes.fromhex("d1dde0d800fd0600d5e4e4d9d5e6d9d8abfbff"),
       "the wild-intro string is still at 0x084C646C")
    # BL retarget, decoded independently in both directions.
    def _bl_target(site):
        h1, h2 = struct.unpack_from("<HH", patched, site)
        if (h1 & 0xF800) != 0xF000 or (h2 & 0xF800) != 0xF800:
            return None
        off = ((h1 & 0x7FF) << 12) | ((h2 & 0x7FF) << 1)
        if off & 0x400000:
            off -= 0x800000
        return 0x08000000 + site + 4 + off
    ok(_bl_target(_BL) == _TRAMP,
       f"the intro BL now points at the marker trampoline ({_TRAMP:#x})")
    _orig = ROM_IN.read_bytes()
    _oh1, _oh2 = struct.unpack_from("<HH", _orig, _BL)
    _ooff = ((_oh1 & 0x7FF) << 12) | ((_oh2 & 0x7FF) << 1)
    if _ooff & 0x400000:
        _ooff -= 0x800000
    ok(0x08000000 + _BL + 4 + _ooff == _EXPAND,
       "and originally pointed at BattleStringExpandPlaceholders")
    # The trampoline must not have eaten the wild trampoline that shares this
    # 64-byte scavenge run.
    ok(bytes(patched[_TRAMP - 0x08000000:_TRAMP - 0x08000000 + 4])
       == struct.pack("<HH", 0x4B00, 0x4718),
       "marker trampoline is ldr r3,[pc]; bx r3")
    _hook = struct.unpack_from("<I", patched, _TRAMP - 0x08000000 + 4)[0]
    ok(_hook & 1 and SHIM_ADDR <= (_hook & ~1) < SHIM_ADDR + 0x2000,
       f"its literal is a Thumb pointer into the shim ({_hook:#010x})")
    # Every character's slot must be a terminated string, or a character whose
    # marker overran its stride would render whatever follows.
    _bad = [i for i in range(NUM_CHARACTERS + 1)
            if 0xFF not in _mk[i * _MARKER_STRIDE:(i + 1) * _MARKER_STRIDE]]
    ok(not _bad, f"every marker slot is 0xFF-terminated ({len(_bad)} bad)")
    # QoL B9 (2026-11-08): the shared off-roster record, and the shim's use of it.
    _off_want = bytes.fromhex("d1dde0d800fd0600d5e4e4d9d5e6d9d8abfe"
                              "c3e800dde700e2e3e800e3e200ede3e9e600e6e3e7e8d9e6adfbff")
    ok(_mk[NUM_CHARACTERS * _MARKER_STRIDE:
           NUM_CHARACTERS * _MARKER_STRIDE + len(_off_want)] == _off_want,
       "the off-roster record reads 'Wild X appeared! / It is not on your roster.'")
    ok(struct.pack("<I", _MARKER_ADDR + NUM_CHARACTERS * _MARKER_STRIDE)
       in bytes(patched[SHIM_ADDR - 0x08000000:SHIM_ADDR - 0x08000000 + 0x2000]),
       "the shim loads the off-roster record's address (MARKER_ADDR + N*64)")

    print("[22] PC second guard (ROWE's IsRemovingLastAllowedPartyMon)")
    # The anchor: special 0x88's wrapper must call the routine we hook. It is
    # what located CountPartyAliveNonEggMonsExcept, so check it on the BASE.
    _sp88 = struct.unpack_from("<I", orig, 0x26DD68 + 4 * PSS_SPECIAL_ANCHOR)[0]
    ok(any(decode_bl(orig, (_sp88 & ~1) - 0x08000000 + k) == PSS_COUNT_ALIVE_EXCEPT
           for k in range(0, 12, 2)),
       f"base: special {PSS_SPECIAL_ANCHOR:#x}'s wrapper calls {PSS_COUNT_ALIVE_EXCEPT:#x}")
    # The trampoline overwrites a function; that is only safe if nothing calls
    # it. Checked on the BASE: a BL anywhere into its first 8 bytes.
    ok(not bl_callers(orig, PSS_GUARD_TRAMPOLINE_ADDR),
       f"base: the function the trampoline overwrites ({PSS_GUARD_TRAMPOLINE_ADDR:#x}) has no BL callers")
    _sites = PSS_GUARD_BL_SITES + (PSS_CANSHIFT_BL,)
    ok(all(decode_bl(orig, x) == PSS_COUNT_ALIVE_EXCEPT for x in _sites),
       f"base: all {len(_sites)} guard sites call CountPartyAliveNonEggMonsExcept")
    ok(all(decode_bl(patched, x) == PSS_GUARD_TRAMPOLINE_ADDR for x in _sites),
       f"built: all {len(_sites)} sites call the guard trampoline")
    _gt = PSS_GUARD_TRAMPOLINE_ADDR - 0x08000000
    _guard = _elf_syms("cm.elf")["CM_PSSLastMonGuard"]
    ok(bytes(patched[_gt:_gt + 8])
       == struct.pack("<HHI", 0x4B00, 0x4718, _guard | 1),
       f"trampoline is ldr r3,[pc]; bx r3 -> CM_PSSLastMonGuard {_guard | 1:#x}")
    ok(bytes(orig[PSS_CANSHIFT_TAIL:PSS_CANSHIFT_TAIL + 4]) == bytes.fromhex("0028f4d1")
       and bytes(patched[PSS_CANSHIFT_TAIL:PSS_CANSHIFT_TAIL + 4])
       == struct.pack("<HH", 0xE7F8, 0x46C0),
       "CanShiftMon tail: cmp r0,#0 ; bne  ->  b <epilogue> ; nop")
    # Asserted on the COMPILED ROM, not the source: the guard must carry the
    # CanShiftMon return address it dispatches on, the storage pointer and
    # the routine it wraps -- a stale constant compiles fine and misfires.
    _g0 = (_guard & ~1) - 0x08000000
    _gcode = bytes(patched[_g0:_g0 + 0x200])
    _glits = {struct.unpack_from("<I", _gcode, k)[0] for k in range(0, len(_gcode) - 3, 4)}
    ok({0x081C3530, 0x0201A104, PSS_COUNT_ALIVE_EXCEPT | 1} <= _glits,
       "compiled guard carries 0x081C3530, sStorage 0x0201A104 and the count routine")

    print("[23] trampolines out of the sprite frame (2026-09-29)")
    # ⭐ The defect: the "64-byte 0xFF scavenge run" at 0x08470200 is a
    # referenced sprite frame (SpriteFrameImage {0x08470200, 0x40} at
    # 0x0895ED54). It must now be byte-identical to the base ROM.
    _sf = OLD_SPRITE_FRAME[0] - 0x08000000
    ok(bytes(patched[_sf:_sf + OLD_SPRITE_FRAME[1]])
       == bytes(orig[_sf:_sf + OLD_SPRITE_FRAME[1]]),
       "the sprite frame at 0x08470200 is untouched (byte-identical to base)")
    ok(struct.unpack_from("<II", orig, 0x95ED54) == (OLD_SPRITE_FRAME[0], OLD_SPRITE_FRAME[1]),
       "base: 0x0895ED54 really is SpriteFrameImage {0x08470200, 0x40}")
    # Every Lua layer that breakpoints the wild path must use the NEW
    # addresses: a stale breakpoint looks exactly like a dead hook.
    _luas = sorted((ROOT / "tools" / "mgba_scripts").glob("*.lua"))
    _stale = [p.name for p in _luas
              if re.search(r"0x0847020[0-9A-Fa-f]|0x0847021[0-9A-Fa-f]|0x0847023[0-9A-Fa-f]",
                           p.read_text(errors="replace"))]
    ok(not _stale, f"no Lua layer breakpoints the old trampoline addresses ({_stale})")
    _lr = WILD_RET_LABEL - 0x08000000
    ok(struct.unpack_from("<HH", patched, _lr - 4) == (0x4720, 0x46C0)
       and struct.unpack_from("<H", patched, _lr)[0] == 0x1C01,
       "WILD_RET_LABEL is the veneer's return label (bx r4; nop | mov r1, r0)")

    print("[24] overworld sprite (2026-10-03)")
    # Expected art from sprites/ow_player/ and the BASE ROM, not the planner's
    # output: a build that wrote the wrong bytes fails here.
    _R = owp.R
    _osyms = _elf_syms(ROOT / "build" / "ow_sprite.elf")
    _hook = _osyms["CM_GetObjectEventGraphicsInfo"]
    _wrap = _osyms["CM_SweepThenRefresh"]
    try:
        owp.check_engine(bytes(orig))
        _eng = True
    except AssertionError as _e:
        _eng = f"{_e}"
    ok(_eng is True, f"base: GetObjectEventGraphicsInfo, its one table reader, the "
                     f"avatar table, ObjectEventSetGraphicsId and the 12 palette readers ({_eng})")
    _gi = _R(owp.GET_INFO)
    ok(bytes(patched[_gi:_gi + 8]) == struct.pack("<HHI", 0x4B00, 0x4718, _hook | 1),
       "built: GetObjectEventGraphicsInfo's entry is ldr r3,[pc]; bx r3 -> CM_GetObjectEventGraphicsInfo")
    _ho = (_hook & ~1) - 0x08000000
    _hc = bytes(patched[owp.R(owp.OW_CODE_ADDR):owp.R(owp.OW_CODE_ADDR) + 0x100])
    _hl = {struct.unpack_from("<I", _hc, k)[0] for k in range(0, len(_hc) - 3, 4)}
    _tab = _OW[2]
    ok({0xFF060000, (owp.GET_INFO + 8) | 1, 0x0810D35D, 0x0810D0C1, owp.SET_GFX_ID | 1} <= _hl
       and any(v in _hl for v in (_tab, _tab - 4)),
       "compiled hook unit carries the replayed literal, the resume address, FlagGet, "
       "GetVarPointer, ObjectEventSetGraphicsId and the info table")
    _chars = json.loads(owp.CHAR_MANIFEST.read_text())["characters"]
    _sheets = owp.sheets()
    _ptrs = struct.unpack_from(f"<{len(_chars)}I", patched, _R(_tab))
    _want = [None if c.get("hidden") else "native" if c["character"] in owp.NATIVE
             else "sheet" if c["character"] in _sheets else None for c in _chars]
    ok(all((p != 0) == (k is not None) for p, k in zip(_ptrs, _want))
       and all(p == owp.info_ptr(orig, owp.NATIVE[c["character"]])
               for p, k, c in zip(_ptrs, _want, _chars) if k == "native"),
       f"built: the info table gives every offered character with art an info, and no one else "
       f"({sum(1 for p in _ptrs if p)} infos)")
    _prefs = {struct.unpack_from("<I", patched, _R(r))[0] for r in owp.PAL_TABLE_REFS}
    _pt = _R(next(iter(_prefs)))
    _bpt = bytes(orig[_R(owp.PAL_TABLE):_R(owp.PAL_TABLE) + owp.PAL_TABLE_ENTRIES * 8])
    _pals, _i = {}, 0
    while struct.unpack_from("<IH", patched, _pt + 8 * _i)[1] != owp.PAL_TAG_NONE and _i < 400:
        _pp, _tt = struct.unpack_from("<IH", patched, _pt + 8 * _i)
        _pals[_tt] = _pp
        _i += 1
    ok(len(_prefs) == 1 and bytes(patched[_pt:_pt + len(_bpt)]) == _bpt
       and struct.unpack_from("<H", patched, _pt + 8 * _i + 4)[0] == owp.PAL_TAG_NONE,
       "built: all 12 palette readers share one copy that starts with the base table verbatim")
    _bad = []
    for p, k, c in zip(_ptrs, _want, _chars):
        if k != "sheet" or p == 0:      # a missing info is the table check's to report
            continue
        e = _sheets[c["character"]]
        fb = e["width"] * e["height"] // 2
        gfx = (owp.SHEETS / f"{e['stem']}.4bpp").read_bytes()
        pal = (owp.SHEETS / f"{e['stem']}.gbapal").read_bytes()
        tag, refl, size, w, h = struct.unpack_from("<HHHhh", patched, _R(p) + 2)
        oam, sub, anims, imgs = struct.unpack_from("<IIII", patched, _R(p) + 0x10)
        good = ((w, h, size) == (e["width"], e["height"], 512) and anims == owp.PLAYER_ANIMS
                and (oam, sub) == owp.OAM_SUB[(w, h)] and refl == tag and tag in _pals
                and bytes(patched[_R(_pals[tag]):_R(_pals[tag]) + 32]) == pal)
        for f in range(18):
            d, sz = struct.unpack_from("<IH", patched, _R(imgs) + 8 * f)
            good = good and sz == fb and bytes(patched[_R(d):_R(d) + fb]) == gfx[f * fb:(f + 1) * fb]
        if not good:
            _bad.append(c["character"])
    ok(not _bad, f"built: every sheet character's info draws its own sheet, palette and the "
                 f"player anims ({', '.join(_bad[:4])})")
    import ow_states
    for _lab, _okk, _det in ow_states.check(orig, patched, owp, _chars, _sheets, _tab, ow_states.NATIVES):
        ok(_okk, f"{_lab} {_det}")
    for _lab, _okk, _det in back_checks.check(orig, patched, _chars):
        ok(_okk, f"{_lab} {_det}")
    import front_checks   # front picture (2026-12-26): trainer card, Hall of Fame, transition, picker
    for _lab, _okk, _det in front_checks.check(orig, patched, _chars):
        ok(_okk, f"{_lab} {_det}")
    _it = _R(owp.INFO_TABLE)
    ok(bytes(patched[_it:_it + 298 * 4]) == bytes(orig[_it:_it + 298 * 4]),
       "built: gObjectEventGraphicsInfoPointers is untouched (no NPC or opponent sprite)")
    _wo = (_wrap & ~1) - 0x08000000
    _wc = bytes(patched[_wo:_wo + 0x60])
    _wl = {struct.unpack_from("<I", _wc, k)[0] for k in range(0, len(_wc) - 3, 4)}
    ok({sweep, owp.SET_GFX_ID | 1, 0x0200564C} <= _wl,
       "compiled CM_SweepThenRefresh carries the sweep, ObjectEventSetGraphicsId and gObjectEvents")

    print("[25] reusable TMs (2026-10-09)")
    _tstride, _tms, _hms = _tm_importance_bytes(orig)
    ok(_tstride == 84 and all(o is not None for o in _tms),
       f"base ROM: TM01-TM100 are 100 item records on one {_tstride}-byte stride")
    ok(all(orig[o + 0x2C] & 3 == 0 for o in _tms if o is not None)
       and all(orig[h + 0x2C] & 3 == 1 for h in _hms),
       "base ROM: every TM has importance 0 (consumed when taught), every HM importance 1")
    ok(all(patched[o + 0x2C] == (orig[o + 0x2C] | 1) for o in _tms if o is not None),
       "built: every TM01-TM100 record has importance 1 (Task_LearnedMove keeps it), "
       "other bits untouched")
    ok(all(patched[h + 0x2C] == orig[h + 0x2C] for h in _hms)
       and sum(1 for o in _tms if o is not None for b in range(o, o + 84)
               if patched[b] != orig[b]) == 100,
       "built: exactly 100 bytes changed across the TM records, HMs untouched")

    print("[26] 100% catch for on-roster species (2026-10-09)")
    ok(bytes(orig[CATCH_ODDS_SITE:CATCH_ODDS_SITE + 4]) == bytes.fromhex("4b46fe2b")
       and orig[CATCH_ODDS_SITE + 5] == 0xD8,
       "base: Cmd_handleballthrow's `mov r3,r9 ; cmp r3,#254 ; bhi <caught>` is at the site")
    _lo, _hi = 0x081C3454, 0x081C3468
    _into = [i for i in range(0, len(orig) - 3, 4)
             if _lo <= struct.unpack_from("<I", orig, i)[0] <= _hi]
    _ldrs = []
    for _a in range(_lo - 1024, _hi, 2):
        _h = struct.unpack_from("<H", orig, _a - 0x08000000)[0]
        if _h >> 11 == 0b01001 and not (TRAMPOLINE_BLOCK <= _a < _hi):
            if _lo <= ((_a + 4) & ~3) + (_h & 0xFF) * 4 < _hi:
                _ldrs.append(_a)
    ok(not _into and not _ldrs and not bl_callers(orig, CATCH_VENEER_ADDR),
       "base: nothing points, BLs or pc-loads into the dead function's tail 0x081C3454..67")
    ok(decode_bl(patched, CATCH_ODDS_SITE) == CATCH_VENEER_ADDR,
       "built: the odds compare is a BL to the catch veneer")
    _cs = _elf_syms("cm.elf")
    _stub, _fn = _cs["CM_CatchOddsStub"], _cs["CM_CatchOdds"]
    _cv = CATCH_VENEER_ADDR - 0x08000000
    ok(bytes(patched[_cv:_cv + 8]) == struct.pack("<HHI", 0x4B00, 0x4718, _stub | 1),
       f"built: the veneer is ldr r3,[pc]; bx r3 -> CM_CatchOddsStub {_stub | 1:#x}")
    _so = (_stub & ~1) - 0x08000000
    _sh = struct.unpack_from("<12H", patched, _so)
    ok(_sh[0] == 0xB500 and _sh[1] == 0x4648 and decode_bl(patched, _so + 4) == (_fn & ~1)
       and _sh[4] == 0xBC02 and _sh[5] == 0x1C42 and _sh[6] == 0xD003
       and _sh[7] == 0x4681 and _sh[8] == 0x1C03 and _sh[9] == 0x2BFE and _sh[10] == 0x4708
       and _sh[11] == 0x4901 and struct.unpack_from("<I", patched, _so + 28)[0] == 0x080A6187,
       "built: the stub passes r9 to CM_CatchOdds, writes the result back to r9/r3 and "
       "redoes `cmp r3,#254` before returning; CATCH_BLOCKED exits via the epilogue 0x080A6186")
    _fc2 = bytes(patched[(_fn & ~1) - 0x08000000:_so])
    _fl2 = {struct.unpack_from("<I", _fc2, k)[0] for k in range(0, len(_fc2) - 3, 4)}
    _dsc = [v for v in _fl2 if 0x08000000 <= v < 0x0A000000
            and bytes(patched[v - 0x08000000:v - 0x08000000 + 10]) == bytes.fromhex("12300010050112300 0f6".replace(" ", ""))]
    ok({0x080646B1, 0x080BB495, 0x02000508, 0x02000510} <= _fl2 and len(_dsc) == 1,
       "built: an off-roster target is refused: CM_CatchOdds calls EmitBallThrowAnim and "
       "MarkBattlerForControllerExec for gBattlerAttacker and sets gBattlescriptCurrInstr to a "
       "script printing string 0x105 (\"It dodged the thrown BALL!\")")
    _fo = (_fn & ~1) - 0x08000000
    _fc = bytes(patched[_fo:(_stub & ~1) - 0x08000000])   # the function and its pool
    _fl = {struct.unpack_from("<I", _fc, k)[0] for k in range(0, len(_fc) - 3, 4)}
    ok({0x02000509, 0x02000348, 0x02019E78, 0x081A94AD} <= _fl
       and any(struct.unpack_from("<H", _fc, k)[0] == 0x20FF for k in range(0, len(_fc), 2)),
       "built: CM_CatchOdds reads gBattlerTarget, gBattlerPartyIndexes, gEnemyParty via "
       "GetMonData and returns 255")

    print("[27] early party-wide Exp. Share (2026-10-09)")
    ok(bytes(orig[0x0D00D0:0x0D00DC]) == bytes.fromhex("00b52020") + orig[0x0D00D4:0x0D00D8]
       + bytes.fromhex("02bc0847") and decode_bl(orig, 0x0D00D4) == 0x0810D35C
       and all(decode_bl(orig, x - 0x08000000) == 0x080D00D0
               for x in (0x08093F50, 0x0809417E, 0x08094402)),
       "base: Cmd_getexp's three share tests call 0x080D00D0 = `return FlagGet(0x20)`")
    ok(bytes(orig[0x26EADE:0x26EAE1]) == bytes([0x29, 0x20, 0x00])
       and bytes(orig[0x26EAD2:0x26EAD7]) == bytes.fromhex("1a0080cd01"),
       "base: Mr. Stone's gift script gives item 461 then `setflag 0x20`")
    _cs2 = _elf_syms("cm.elf")
    _mc = (_cs2["CM_MatchCode"] & ~1) - 0x08000000
    _mcode = bytes(patched[_mc:_mc + 0x200])
    _mlits = {struct.unpack_from("<I", _mcode, k)[0] for k in range(0, len(_mcode) - 3, 4)}
    ok({0x0814D089, 0x0814D2D1} <= _mlits or (
        any(decode_bl(patched, _mc + k) for k in range(0, 0x1F0, 2))
        and {0x0814D089, 0x0814D2D1} <= {struct.unpack_from("<I", patched, (_cs2[n] & ~1) - 0x08000000 + k)[0]
                                          for n in _cs2 for k in range(0, 0x40, 4)
                                          if n.startswith("grantExpShare")}),
       "built: CM_MatchCode (or its grantExpShare) carries CheckBagHasItem 0x0814D088 and "
       "AddBagItem 0x0814D2D0")

    print("[28] free move tutors + egg moves in the relearner (QoL 2026-10-17)")
    _g = 0x0829A72B - 0x08000000
    ok(patched[_g] == 0x05 and bytes(orig[_g:_g + 5]) == bytes.fromhex("4798000100")
       and b"\x45\x98\x00\x01\x00" not in bytes(patched[_g:_g + 0x100]),
       "relearner: Heart Scale gate -> goto, no removeitem HEART_SCALE left (base: both)")
    _rx = re.compile(rb"\x16\x08\x80(..)(?:\x16\x05\x80..)?\x05" + re.escape(struct.pack("<I", 0x08301904)), re.S)
    _pr = [struct.unpack("<H", m.group(1))[0] for m in _rx.finditer(bytes(patched))]
    _pb = sorted({struct.unpack("<H", m.group(1))[0] for m in _rx.finditer(bytes(orig))})
    ok(len(_pr) == 20 and set(_pr) == {0} and _pb == [16, 24, 48], "20 Battle Frontier tutor prices are 0 BP (base 16/24/48)")
    _cs3 = _elf_syms("cm.elf")
    _c = 0x081AD818 - 0x08000000
    ok(bytes(patched[_c:_c + 4]) == bytes.fromhex("004b1847")
       and struct.unpack_from("<I", patched, _c + 4)[0] == _cs3["CM_NumRelearnable"] | 1
       and decode_bl(patched, 0x0816F4E4 - 0x08000000) == 0x081AD818 + 8
       and struct.unpack_from("<I", patched, _c + 16)[0] == _cs3["CM_RelearnerMoves"] | 1
       and decode_bl(orig, 0x0816F4E4 - 0x08000000) == 0x081AD6DC,
       "egg moves: GetNumberOfRelearnableMoves -> CM_NumRelearnable; the list BL -> veneer -> CM_RelearnerMoves")

    print("[29] Exp. Share for every new game, CM on or off (2026-10-24)")
    _ngb = [x for x in range(NEWGAME_FN - 0x08000000, NEWGAME_BL_SITE + 0x30, 2) if decode_bl(orig, x)]
    _ngt = [decode_bl(orig, x) for x in _ngb]
    _cb = (0x0814DA90, 0x0815D534, 0x0820E4A8, RESET_CONTEST_LINK)   # ClearBag, Wipe..Names, ResetTrainerHill, this
    ok(decode_bl(orig, NEWGAME_BL_SITE) == RESET_CONTEST_LINK
       and [t for t in _ngt if t in _cb] == list(_cb)
       and _ngb.index(NEWGAME_BL_SITE) == _ngt.index(RESET_CONTEST_LINK)
       and all(t not in (0x0810D254, 0x0814D2D0, 0x0814DA90) for t in _ngt[_ngt.index(RESET_CONTEST_LINK) + 1:]),
       "base: NewGameInitData calls ClearBag, then WipeTrainerNameRecords / ResetTrainerHillResults / "
       "ResetContestLinkResults (the BL at the site), and nothing after it clears the bag or sets a flag")
    _cs4 = _elf_syms("cm.elf")
    _ng = _cs4["CM_NewGameExpShare"]
    _nv = NEWGAME_VENEER_ADDR - 0x08000000
    ok(decode_bl(patched, NEWGAME_BL_SITE) == NEWGAME_VENEER_ADDR
       and bytes(patched[_nv:_nv + 8]) == struct.pack("<HHI", 0x4B00, 0x4718, _ng | 1)
       and bytes(orig[_nv:_nv + 8]) == bytes.fromhex("76a1010275a10102"),
       f"built: the BL goes through the veneer (ldr r3,[pc]; bx r3) to CM_NewGameExpShare {_ng | 1:#x}")
    _no = (_ng & ~1) - 0x08000000
    _nc = bytes(patched[_no:_no + 0xCC])   # code + its pool (2026-10-28: + the battle-scene store; 2026-11-07: + the starter kit)
    _nl = {struct.unpack_from("<I", _nc, k)[0] for k in range(0, len(_nc) - 3, 4)}
    _nb = [decode_bl(patched, _no + k) for k in range(0, 0xB0, 2) if decode_bl(patched, _no + k)]
    ok({RESET_CONTEST_LINK | 1, 0x0810D255, 0x0814D089, 0x0814D2D1} <= _nl and len(_nb) >= 4
       and any(struct.unpack_from("<H", _nc, k)[0] == 0x2020 for k in range(0, len(_nc), 2))
       and len(re.findall(rb"\xce\x20\x01\x21..\xff\x30", _nc, re.S)) == 2,   # movs r0,#206 ; movs r1,#1 ; ldr ; adds r0,#255 = 461, twice
       "built: CM_NewGameExpShare calls ResetContestLinkResults, FlagSet(0x20), CheckBagHasItem / AddBagItem(461)")
    ok(0x030051BC in _nl and b"\x04\x21" in _nc and re.search(rb"[\x50-\x57]\x7d\x0b\x43[\x50-\x57]\x75", _nc) is not None,
       "built: CM_NewGameExpShare sets SaveBlock2+0x15 bit 2 (battle animations off; QoL A3 2026-10-28)")
    ok(not bl_callers(orig, NEWGAME_VENEER_ADDR) and not bl_callers(orig, NEWGAME_VENEER_ADDR + 4),
       "base: nothing BLs into the veneer's 8 bytes")
    print("[30] instant HP bar (QoL A3, 2026-10-28)")
    _hp = 0x7CB10
    ok(bytes(orig[_hp:_hp + 20]) == bytes.fromhex("0120172e05dd18213000b0f1f7fd0004000c0622")
       and bytes(patched[_hp:_hp + 20]) == bytes.fromhex("ff2006e0c04618213000b0f1f7fd0004000c0622")
       and bytes(orig[0x7CEAE:0x7CEB2]) == bytes.fromhex("b0f12dfc") and bytes(patched[0x7CEAE:0x7CEB2]) == bytes.fromhex("00000000"),
       "MoveBattleBar's toAdd = 255 (`movs r0,#255 ; b` past the maxHP/24 division), scale stays 6, CalcNewBarValue's "
       "fixed-point step (max HP < 48) is a whole bar (fixed 2026-11-14; base bytes pinned)")

    print("[31] EXP rate: START > EXP RATE, Cmd_getexp scales the award (QoL, 2026-10-29)")
    _sy = _elf_syms("cm.elf")
    _shim = (ROOT / "build" / "cm.bin").read_bytes()
    _vn, _bl, _tbl, _scr = 0x1FF724, 0x9441E, 0xFA9000, 0xFA9100
    ok(decode_bl(orig, _bl) == 0x080A82B8 and decode_bl(patched, _bl) == 0x081FF724
       and bytes(orig[_vn:_vn + 8]) == bytes.fromhex("034a13780349c854")
       and struct.unpack_from("<HHI", patched, _vn) == (0x4B00, 0x4718, _sy["CM_ApplyExpMultipliers"] | 1),
       "getexp: the BL at 0x0809441E called ApplyExperienceMultipliers and now calls the veneer over the dead "
       "AddStartMenuAction, whose literal is CM_ApplyExpMultipliers")
    ok(not bl_callers(orig, 0x081FF724) and struct.pack("<I", 0x081FF725) not in orig,
       "base: AddStartMenuAction 0x081FF724 has no BL caller and no pointer (every caller inlines it)")
    _f0 = _sy["CM_ApplyExpMultipliers"] - SHIM_ADDR
    _body = _shim[_f0:_f0 + 0x60]
    ok(struct.pack("<I", 0x080A82B9) in _body and struct.pack("<H", 0x407C) in _body and bytes([2, 3, 4, 6, 1]) in _shim,
       "compiled CM_ApplyExpMultipliers: calls ApplyExperienceMultipliers (literal 0x080A82B9), reads VAR 0x407C, and "
       "the shim holds the x/2 table 02 03 04 06 01 (a CM_NO_EXPRATE build has neither the var nor the table)")
    _cmap = load_charmap()
    _t16, _f16 = struct.unpack_from("<II", patched, _tbl + 16 * 8)
    ok([struct.unpack_from("<I", orig, a)[0] for a in (0x1FFD98, 0x2000B8)] == [0x0895F500] * 2
       and [struct.unpack_from("<I", patched, a)[0] for a in (0x1FFD98, 0x2000B8)] == [0x08FA9000] * 2
       and patched[_tbl:_tbl + 16 * 8] == orig[0x95F500:0x95F500 + 16 * 8]
       and patched[_t16 - 0x08000000:_t16 - 0x08000000 + 7] == enc("EXTRAS", _cmap)
       and _f16 == _sy["CM_StartMenuExpRate"] | 1,
       "START: both sStartMenuItems readers point at the copy, whose first 16 rows are the base table verbatim and "
       "whose row 16 is 'EXTRAS' -> CM_StartMenuExpRate")
    ok(bytes(orig[0x1FF7A2:0x1FF7A2 + 24]) == bytes.fromhex("2378002804d10522ea5401331b061b0e0622ea5401332370")
       and bytes(patched[0x1FF7A2:0x1FF7A2 + 24]) == bytes.fromhex("23780522ea5401331b1ae91806220a7010224a7002332370"),
       "START: BuildNormalStartMenu's tail writes SAVE (5), advances by 1 - FlagGet, appends 6 and 16 (bytes pinned)")
    ok(bytes(orig[0x20002A:0x20002A + 58]) == bytes.fromhex(
           "264bcb1a5a1e9341254a8a1a501e82411a40234bcb1a581e83411340224a8a1a501e82411a42c0d0204b9942bdd00120002138f708fd0020cae7")
       and bytes(patched[0x20002A:0x20002A + 58]) == bytes.fromhex(
           "3078285c1028d0d0244b9942cdd0234b9942cad0234b9942c7d0224b9942c4d0224b9942c1d001200021"
           "38f70cfdbce7c046c046c046c046c046"),
       "START: HandleStartMenuInput skips the fade for action 16 and keeps the five no-fade callbacks and the "
       "FadeScreen BL (bytes pinned)")
    # 2026-11-11: the row's script is the Extras chooser; the rate chooser is its first branch (same bytes, minus lockall)
    _xs = _scr + 0x08000000
    _xh = patched[_scr:_scr + 0x60]
    _a_rate = struct.unpack_from("<I", _xh, 6)[0]
    _a_heal, _a_pc = struct.unpack_from("<I", _xh, 52)[0], struct.unpack_from("<I", _xh, 63)[0]
    ok(_xh[:6] == bytes.fromhex("692b60080600") and _xh[10] == 0xE3 and _xh[20:22] == bytes([0xFF, 3])
       and _xh[34:41] == bytes.fromhex("210d8000000601") and struct.unpack_from("<I", _xh, 41)[0] == _a_rate
       and _xh[45:52] == bytes.fromhex("210d8001000601") and _xh[56:63] == bytes.fromhex("210d8002000601")
       and _xh[67:69] == bytes([0x6B, 0x02]) and _a_rate == _xs + 69 and _a_rate < _a_heal < _a_pc < _xs + 0x100,
       "the Extras script: lockall; checkflag 0x860; goto_if unset -> rate; dynmultichoice (3 rows); VAR_RESULT 0 -> "
       "rate, 1 -> heal, 2 -> PC; releaseall; end")
    _ro = _a_rate - 0x08000000
    _sc = b"\x69" + bytes(patched[_ro:_ro + 0x40])
    ok(_sc[1] == 0x23 and struct.unpack_from("<I", _sc, 2)[0] == _sy["CM_ExpRatePrep"] | 1
       and _sc[6] == 0x67 and _sc[11] == 0x66 and _sc[12] == 0xE3
       and struct.unpack_from("<H", _sc, 20)[0] == 0x8000 and _sc[22:24] == bytes([0xFF, 5])
       and _sc[44] == 0x23 and struct.unpack_from("<I", _sc, 45)[0] == _sy["CM_ExpRateSet"] | 1
       and _sc[49:52] == bytes([0x68, 0x6B, 0x02]) and _a_heal == _a_rate + 51,
       "the chooser branch: callnative CM_ExpRatePrep; message; waitmessage; dynmultichoice (initial = "
       "VAR_0x8000, 5 rows); callnative CM_ExpRateSet; closemessage; releaseall; end")
    _ho, _po = _a_heal - 0x08000000, _a_pc - 0x08000000
    _hl, _pcs = bytes(patched[_ho:_ho + 13]), bytes(patched[_po:_po + 12])
    ok(_hl[:4] == bytes.fromhex("25000067") and _hl[8:13] == bytes.fromhex("666d686b02") and _a_pc == _a_heal + 13
       and _pcs[:5] == bytes.fromhex("253f002723") and struct.unpack_from("<I", _pcs, 5)[0] == _sy["CM_SweepPartyToPCNative"] | 1
       and _pcs[9:11] == bytes([0x6B, 0x02]) and _pcs[11] == 0xFF,
       "heal branch: special 0 (HealPlayerParty); message; waitmessage; waitbuttonpress; closemessage; releaseall; end. "
       "PC branch: special 0x3F; waitstate; callnative CM_SweepPartyToPCNative; releaseall; end")

    print(f"\n==== verify_artifacts: {_p} passed, {_f} failed ====")
    if assert_tally(_p + _f, EXPECT_CHECKS, "verify_artifacts"):
        sys.exit(1)
    sys.exit(1 if _f else 0)


if __name__ == "__main__":
    main()
