#!/usr/bin/env python3
"""Solo Mode static checks (2026-12-05; src/solo_mode.c, tools/inject_character_mode.py "Solo Mode").

usage: python3 -I tools/tests/check_solo.py [--no-tamper]
Reads build/seaglass_cm.gba, build/solo_report.json, the base ROM, and builds the CM_NO_SOLO control
(build/seaglass_cm_nosolo.gba, = the previous release byte for byte, sha1 pinned below). Pass = every check, EXPECT checks
(pinned); then each tamper must make at least one check fail.

solo_off_view(rom) is the shipping ROM with Solo undone (each hook word back to what the CM shim / the engine had, only
while it holds Solo's own value; Solo's code / tables / pre-script back to the base ROM's 0xFF). The older tiers'
checkers (verify_artifacts, check_legacy / compat / forms / effects / behaviour) read the shipping ROM through it, since
their controls leave Solo out: a tamper they plant at a shared word is still theirs to catch.
"""
import hashlib
import json
import os
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import inject_character_mode as inj  # noqa: E402

EXPECT = 14     # +1 Solo gifts (2026-12-11): the Daycare egg special + the 4 trade wrappers
CONTROL_SHA1 = "730f86b8"          # 2026-12-26 late: = a4e9c332 but for the battle back pictures (hands inside the frame), nothing outside 0x09800B5E-0x0991ACB0; before: 2026-12-26 second art round: = 8c42c099 but for the redrawn art (Ash, Steven, Lt. Surge, Darach ...), pointers to the tables that moved with it, and the hooks of the credits (0x080F32D4), Frontier Pass (0x0866834C), cable car / interview ids (0x080DE4A8, 0x08109BAC), every changed word looked at; before: 2026-12-26 front pictures: = 18304bf0 but for the picture tables' readers, the hooks, the picker pictures and the art region; before: 2026-12-25 player art: walking, ride, surf, dive, fishing... and battle back sprites: = d46f7cce (46d7109, 2026-12-23) but for that art, its hooks and table readers
GBA = 0x08000000
BUILD = ROOT / "build"
FREERESET, CB2 = inj.SOLO_FREERESET, inj.SOLO_CB2_INITBATTLE
G_LEVELED_UP = 0x030022DC
CATCH_GIVE_RET = 0x080A6A4B


def o(a):
    return a - GBA


def u32(b, a):
    return struct.unpack_from("<I", b, o(a))[0]


def report():
    return json.loads((BUILD / "solo_report.json").read_text())


def regions(rep):
    """[start, end) of Solo's own bytes: code, tables, pre-script."""
    s = int(rep["code_addr"], 16)
    return [(s, s + rep["code"]), (inj.SOLO_DATA_ADDR, int(rep["data_end"], 16)),
            (int(rep["script"], 16), int(rep.get("stubs_end", "0"), 16) or int(rep["script"], 16) + rep["script_len"])]


def hook_words(rep):
    """(rom address, Solo value, the value without Solo) for every word Solo retargets."""
    s = {k: int(v, 16) for k, v in rep["syms"].items()}
    sh = {k: int(v, 16) for k, v in rep["shim"].items()}
    w = [(int(rep["match_op"], 16), s["CM_SoloMatch"], sh["match"]),
         (inj.CATCH_VENEER_ADDR + 4, s["CM_SoloCatchOddsStub"], sh["catch_stub"]),
         (inj.TRAMPOLINE_ADDR + 4, s["CM_SoloGiveGate"], sh["gate"]),
         (int(rep["goto_op"], 16), int(rep["script"], 16), int(rep["tail"], 16))]
    w += [(int(a, 16), s["CM_SoloGiveNative"], sh["native"]) for a in rep["native_sites"]]
    w += [(a, s["CM_CB2_InitBattle"], CB2) for a in inj.SOLO_INIT_REFS]
    w += [(a, s["CM_SoloFinishBattle"], FREERESET) for a in inj.SOLO_FINISH_LITS]
    if "egg_special" in rep:          # Solo gifts (2026-12-11)
        w += [(int(rep["egg_special"][0], 16), s["CM_SoloGiveEgg"], int(rep["egg_special"][1], 16))]
        w += [(int(a, 16), int(b, 16), int(c, 16)) for a, b, c in rep["trade_words"]]
    return w


def beh3_edits():
    """Behaviour round 3 (2026-12-11), the newest tier: its edits from tools/character_mode/behaviour_cards.json."""
    cards = json.loads((ROOT / "tools" / "character_mode" / "behaviour_cards.json").read_text())
    return [(int(e["addr"], 16), bytes.fromhex(e["from"]), bytes.fromhex(e["to"])) for e in cards["edits"] if e.get("round") == 3]


def beh3_off_view(rom):
    """The ROM with behaviour round 3 undone where its bytes are present (every older tier's control leaves it out);
    check_behaviour.py checks round 3 itself, against the CM_NO_BEH3 control."""
    b = bytearray(rom)
    for a, f, t in beh3_edits():
        if bytes(b[o(a):o(a) + len(t)]) == t:
            b[o(a):o(a) + len(f)] = f
    return b


def solo_off_view(rom, base=None):
    b = beh3_off_view(rom)
    if not (BUILD / "solo_report.json").exists():
        return b
    rep = report()
    if u32(b, int(rep["goto_op"], 16)) != int(rep["script"], 16):
        return b                                  # not a Solo build (or its branch tampered: leave it to be seen)
    base = base or (ROOT / "rom" / "seaglass v3.0.gba").read_bytes()
    for a, new, old in hook_words(rep):
        if u32(b, a) == new:
            struct.pack_into("<I", b, o(a), old)
    for lo, hi in regions(rep):
        b[o(lo):o(hi)] = base[o(lo):o(hi)]
    return b


def checks(rom, base, ctl, rep):
    out = []
    ok = lambda n, c: out.append((n, bool(c)))
    s = {k: int(v, 16) for k, v in rep["syms"].items()}
    sh = {k: int(v, 16) for k, v in rep["shim"].items()}
    lo, hi = int(rep["code_addr"], 16), int(rep["code_addr"], 16) + rep["code"]
    ends = sorted({v & ~1 for v in s.values()} | {int(rep["code_addr"], 16) + rep["code"]})
    # a function's bytes run to the next symbol (its literal pool sits at its end); n is ignored, kept for readability
    code = lambda f, n=0: bytes(rom[o(s[f] & ~1):o(next(e for e in ends if e > (s[f] & ~1)))])
    lit = lambda v: struct.pack("<I", v)
    inside = lambda v: lo <= (v & ~1) < hi
    ok("every Solo entry point is inside its code blob @ %#x (+%d)" % (lo, rep["code"]),
       all(inside(v) for v in s.values()) and len(s) >= 10)
    ok("the code blob in the ROM is the compiled build/solo_mode.bin byte for byte",
       bytes(rom[o(lo):o(hi)]) == (BUILD / "solo_mode.bin").read_bytes())
    outside = lambda i: not lo <= i + GBA < hi
    left = [i for i in range(0, len(rom) - 3, 4) if struct.unpack_from("<I", rom, i)[0] == CB2 and outside(i)]
    ok("battle start: the base ROM's %d CB2_InitBattle words all -> CM_CB2_InitBattle, none left; it calls the original"
       % len(inj.SOLO_INIT_REFS),
       [GBA + i for i in range(0, len(base) - 3, 4) if struct.unpack_from("<I", base, i)[0] == CB2] == list(inj.SOLO_INIT_REFS)
       and all(u32(rom, a) == s["CM_CB2_InitBattle"] for a in inj.SOLO_INIT_REFS) and not left
       and lit(CB2) in code("CM_CB2_InitBattle"))
    ok("battle end: HandleEndTurn_FinishBattle's FreeResetData word (0x08086414, the base ROM's only one) -> "
       "CM_SoloFinishBattle, which stores / calls FreeResetData and writes gLeveledUpInBattle",
       [GBA + i for i in range(0, len(base) - 3, 4) if struct.unpack_from("<I", base, i)[0] == FREERESET] == list(inj.SOLO_FINISH_LITS)
       and all(u32(rom, a) == s["CM_SoloFinishBattle"] for a in inj.SOLO_FINISH_LITS)
       and lit(FREERESET) in code("CM_SoloFinishBattle", 0x200) and lit(G_LEVELED_UP) in code("CM_SoloFinishBattle", 0x200))
    mo, go = int(rep["match_op"], 16), int(rep["goto_op"], 16)
    ok("code entry: the entry script's `callnative CM_MatchCode` operand -> CM_SoloMatch (which calls CM's matcher %#x) "
       "and the `goto` right after it -> the Solo pre-script; base bytes: callnative CM_MatchCode; goto CM's tail %s"
       % (sh["match"], rep["tail"]),
       rom[o(mo) - 1] == 0x23 and u32(rom, mo) == s["CM_SoloMatch"] and rom[o(go) - 1] == 0x05 and go == mo + 5
       and u32(rom, go) == int(rep["script"], 16) and u32(ctl, mo) == sh["match"] and u32(ctl, go) == int(rep["tail"], 16)
       and lit(sh["match"]) in code("CM_SoloMatch", 0x40))
    ok("catch: the veneer stays `ldr r3,[pc]; bx r3`, its word -> CM_SoloCatchOddsStub, which goes on to CM_CatchOddsStub",
       bytes(rom[o(inj.CATCH_VENEER_ADDR):o(inj.CATCH_VENEER_ADDR) + 4]) == bytes.fromhex("004b1847")
       and u32(rom, inj.CATCH_VENEER_ADDR + 4) == s["CM_SoloCatchOddsStub"]
       and lit(sh["catch_stub"]) in code("CM_SoloCatchOddsStub", 0x30))
    ok("gifts: the catch / gift trampoline word -> CM_SoloGiveGate (CM's gate %#x, the battle catch's return %#x)"
       % (sh["gate"], CATCH_GIVE_RET),
       u32(rom, inj.TRAMPOLINE_ADDR + 4) == s["CM_SoloGiveGate"] and lit(sh["gate"]) in code("CM_SoloGiveGate", 0x60)
       and lit(CATCH_GIVE_RET) in code("CM_SoloGiveGate", 0x60))
    nat = [int(a, 16) for a in rep["native_sites"]]
    ok("native gives: all 49 callnative operands -> CM_SoloGiveNative (CM's gate %#x inside), none left at CM's outside "
       "CM's own confirm script" % sh["native"],
       len(nat) == 49 and all(rom[o(a) - 1] == 0x23 and u32(rom, a) == s["CM_SoloGiveNative"] for a in nat)
       and lit(sh["native"]) in code("CM_SoloGiveNative", 0x60)
       and not [i for i in range(0, len(rom) - 3) if rom[i] == 0x23 and struct.unpack_from("<I", rom, i + 1)[0] == sh["native"]
                and not inj.SCRIPT_ADDR <= i + GBA < inj.TRADE_SCRIPT_ADDR])
    tw = [[int(x, 16) for x in t] for t in rep.get("trade_words", [])]
    ok("gifts: gSpecials[0xBB] GiveEggFromDaycare (%#x) -> CM_SoloGiveEgg, which calls it; the 4 trade wrappers' resume "
       "words -> Solo stubs `callnative CM_SoloTradeToPC; goto <resume>` (the junctions' own resumes)" % inj.SOLO_GIVE_EGG,
       u32(base, GBA + inj.SOLO_SPECIAL_EGG_OFF) == inj.SOLO_GIVE_EGG and u32(ctl, GBA + inj.SOLO_SPECIAL_EGG_OFF) == inj.SOLO_GIVE_EGG
       and u32(rom, GBA + inj.SOLO_SPECIAL_EGG_OFF) == s["CM_SoloGiveEgg"] and lit(inj.SOLO_GIVE_EGG) in code("CM_SoloGiveEgg")
       and len(tw) == len(inj.TRADE_JUNCTIONS)
       and sorted(r for _, _, r in tw) == sorted(GBA + j + len(inj.TRADE_JUNCTION_BYTES) for j in inj.TRADE_JUNCTIONS)
       and all(u32(rom, a) == st and u32(ctl, a) == r and rom[o(a) - 1] == 0x05
               and bytes(rom[o(st):o(st) + 10]) == inj.op_callnative(s["CM_SoloTradeToPC"]) + inj.op_goto(r) for a, st, r in tw))
    sc = int(rep["script"], 16)
    pre = bytes(rom[o(sc):o(sc) + rep["script_len"]])
    cmpr = lambda v: inj.op_compare(0x800D, v)
    give = inj.op_givenative(0x8000, s["CM_SoloGiveNative"])
    order = [inj.op_callnative(s[f]) for f in ("CM_SoloPushForms", "CM_SoloCommit", "CM_SoloStash")] + [give]
    pos = [pre.find(x) for x in order]
    ok("pre-script: VAR_RESULT 3 -> pick, 4 -> refused, else goto CM's tail; the pick runs PushForms, the list, Commit, "
       "Stash, then gives VAR_SOLO at Lv5 through CM_SoloGiveNative",
       pre.startswith(cmpr(3)) and cmpr(4) in pre[:30] and inj.op_goto(int(rep["tail"], 16)) in pre[:30]
       and all(p > 0 for p in pos) and pos == sorted(pos) and inj.op_dynmultistack(0xFF) in pre[pos[0]:pos[1]]
       and inj.op_copyvar(0x8000, inj.VAR_SOLO) in pre[pos[2]:pos[3]])
    d = {k: int(v, 16) for k, v in rep["data"].items()}
    n = rep["numbers"]
    nums = struct.unpack_from("<%dH" % n, rom, o(d["nums"]))
    first = struct.unpack_from("<%dH" % (n + 1), rom, o(d["first"]))
    ents = struct.unpack_from("<%dH" % first[-1], rom, o(d["species"]))
    fam = lambda sp: struct.unpack_from("<H", rom, o(d["family"]) + 2 * sp)[0]
    entries = lambda no: ents[first[nums.index(no)]:first[nums.index(no) + 1]] if no in nums else ()
    ok("tables: 430 numbers ascending, 499 entries; Pichu / Pikachu / Raichu / Raichu-Alola one family, Butterfree apart; "
       "Nidoran F / M (29 / 32) two families; Farfetch'd at 83; Castform (351) pickable, its weather forms (1051-1053) "
       "family, not pickable; Deoxys (386) with its 3 forms; Unown (201) with 27 entries",
       n == 430 and first[-1] == 499 and list(nums) == sorted(set(nums))
       and fam(25) == fam(26) == fam(172) == fam(958) != fam(12)
       and 958 in entries(26) and fam(29) != fam(32) and 29 in entries(29) and 32 in entries(32) and entries(83) == (83,)
       and entries(351) == (351,) and all(x not in ents for x in (1051, 1052, 1053)) and fam(1051) == fam(351)
       and len(entries(386)) == 4 and len(entries(201)) == 28)
    ok("state vars VAR_SOLO / _HI / _LO (%s) are literals in the code" % rep["vars"],
       all(struct.pack("<H", int(v, 16)) in bytes(rom[o(lo):o(hi)]) for v in rep["vars"]))
    regs = regions(rep)
    words = {a + k for a, _, _ in hook_words(rep) for k in range(4)}     # byte ranges: callnative operands are unaligned
    rv = beh3_off_view(rom)       # behaviour round 3 is newer than Solo (CM_NO_SOLO leaves it out); checked by check_behaviour
    stray = [hex(i + GBA) for i in range(len(rom)) if rv[i] != ctl[i]
             and not any(a <= i + GBA < b for a, b in regs) and i + GBA not in words][:5]
    ok("the shipping ROM differs from the CM_NO_SOLO build only in Solo's code / tables / pre-script and its %d hook words "
       "(%s)" % (len(words), stray), len(rom) == len(ctl) and not stray)
    ok("the CM_NO_SOLO control is the previous release byte for byte (sha1 %s...)" % CONTROL_SHA1,
       hashlib.sha1(ctl).hexdigest().startswith(CONTROL_SHA1))
    return out


def main():
    subprocess.run([sys.executable, "-I", str(ROOT / "tools/inject_character_mode.py")], cwd=ROOT,
                   env=dict(os.environ, CM_NO_SOLO="1"), check=True, capture_output=True)
    rom = bytearray((BUILD / "seaglass_cm.gba").read_bytes())
    ctl = (BUILD / "seaglass_cm_nosolo.gba").read_bytes()
    base = (ROOT / "rom" / "seaglass v3.0.gba").read_bytes()
    rep = report()
    res = checks(rom, base, ctl, rep)
    for n_, c in res:
        print(("PASS " if c else "FAIL ") + n_)
    bad = [n_ for n_, c in res if not c]
    print("solo checks: %d/%d (want %d)" % (len(res) - len(bad), len(res), EXPECT))
    rc = 1 if bad or len(res) != EXPECT else 0
    view = solo_off_view(rom, base)
    same = view == bytearray(ctl)
    print(("PASS " if same else "FAIL ") + "solo_off_view(shipping ROM) == the CM_NO_SOLO build byte for byte")
    rc = rc or (0 if same else 1)
    if "--no-tamper" in sys.argv:
        return rc
    s = {k: int(v, 16) for k, v in rep["syms"].items()}
    d = {k: int(v, 16) for k, v in rep["data"].items()}
    nat0 = int(rep["native_sites"][0], 16)
    tampers = {
        "a CB2_InitBattle word back to the original": lambda r: struct.pack_into("<I", r, o(inj.SOLO_INIT_REFS[3]), CB2),
        "the battle-end word back to FreeResetData": lambda r: struct.pack_into("<I", r, o(inj.SOLO_FINISH_LITS[0]),
                                                                                     FREERESET),
        "a native give back to CM's gate": lambda r: struct.pack_into("<I", r, o(nat0), int(rep["shim"]["native"], 16)),
        "the entry goto back to CM's tail": lambda r: struct.pack_into("<I", r, o(int(rep["goto_op"], 16)), int(rep["tail"], 16)),
        "the entry matcher back to CM's": lambda r: struct.pack_into("<I", r, o(int(rep["match_op"], 16)), int(rep["shim"]["match"], 16)),
        "the catch veneer back to CM's stub": lambda r: struct.pack_into("<I", r, o(inj.CATCH_VENEER_ADDR + 4),
                                                                       int(rep["shim"]["catch_stub"], 16)),
        "Raichu-Alola cut off Pichu's family": lambda r: struct.pack_into("<H", r, o(d["family"]) + 2 * 958, 958),
        "two numbers swapped": lambda r: r.__setitem__(slice(o(d["nums"]), o(d["nums"]) + 4),
                                                       bytes(r[o(d["nums"]) + 2:o(d["nums"]) + 4]) + bytes(r[o(d["nums"]):o(d["nums"]) + 2])),
        "the Daycare egg special back to GiveEggFromDaycare": lambda r: struct.pack_into(
            "<I", r, inj.SOLO_SPECIAL_EGG_OFF, inj.SOLO_GIVE_EGG),
        "a trade wrapper's resume word back to the junction": lambda r: struct.pack_into(
            "<I", r, o(int(rep["trade_words"][2][0], 16)), int(rep["trade_words"][2][2], 16)),
        "a stray byte outside Solo (base ROM data 0x08100000)": lambda r: r.__setitem__(0x100000, r[0x100000] ^ 1),
        "a Solo function's first byte": lambda r: r.__setitem__(o(s["CM_SoloGiveGate"] & ~1),
                                                                 r[o(s["CM_SoloGiveGate"] & ~1)] ^ 0xFF),
    }
    caught = 0
    for n_, f in tampers.items():
        r = bytearray(rom)
        f(r)
        try:
            c = any(not x for _, x in checks(r, base, ctl, rep))
        except Exception:
            c = True
        print(("caught " if c else "MISSED ") + n_)
        caught += c
    print("negative controls: %d/%d (want %d)" % (caught, len(tampers), len(tampers)))
    return rc or (0 if caught == len(tampers) else 1)


if __name__ == "__main__":
    sys.exit(main())
