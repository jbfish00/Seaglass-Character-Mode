"""Front picture, static layer (2026-12-26): used by verify_artifacts.py. The same file in Seaglass and Lazarus.
Expected values: the vendored art (sprites/front/), the BASE ROM's own rows, and literal ids / call sites written down here, not read
from trainer_pics.py."""
import json
import struct
import subprocess
from pathlib import Path

from back_checks import HOOKS as BACK_HOOKS, ROM, ROOT, SEA, lz

ROW = 32
TABLE, N = (0x083CCBC0, 93) if SEA else (0x084818B4, 134)
READERS = 17 if SEA else 16
NATIVES = ({"Archie": 13, "Maxie": 76, "Brawly": 41, "Brendan": 71, "Flannery": 43, "May": 72, "Norman": 44, "Phoebe": 37, "Roxanne": 40,
            "Sidney": 36, "Steven": 81, "Wallace": 54, "Wally": 70, "Wattson": 42, "Winona": 45, "Juan": 47} if SEA
           else {"Ethan": 121, "Lyra": 122, "Calem": 101, "Serena": 102, "Elio": 123, "Selene": 124})
HOOKS = ({"CM_FrontPicByGender": 0x081AE4F0, "CM_HallOfFamePic": 0x082100B8, "CM_FacilityClassPic": 0x081AE4E0} if SEA
         else {"CM_FrontPicByGender": 0x081C8044, "CM_GetPlayerTrainerPicId": 0x0818E7F8})
MUGSHOT = None if SEA else 0x080B4CD0
# the player's own picture: BL site -> the hooked function it calls
CALLS = ({0x0806DC5C: 0x081AE4F0, 0x0806EC5E: 0x081AE4F0, 0x0806EC66: 0x081AE4F0, 0x080B3E60: 0x081AE4F0, 0x081997BC: 0x081AE4F0,
          0x081A367C: 0x081AE4F0} if SEA
         else {0x0815581C: 0x0818E7F8, 0x0806DEE4: 0x0818E7F8, 0x0806EC6C: 0x0818E7F8, 0x0823A426: 0x0818E7F8, 0x0823A4D4: 0x0818E7F8,
               0x081B1004: 0x081C8044, 0x081BC358: 0x081C8044})
CARD = 0x0820E3FC if SEA else 0x0822A9F4
SPRITE_PTRS = 0x08F20000 if SEA else 0x09620000


def rows(chars):
    """[(name, table row)] of every offered character: the game's own row, or N + its place among the drawn ones"""
    out, drawn = [], 0
    for c in chars:
        if not c.get("hidden"):
            out.append((c["character"], NATIVES[c["character"]] if c["character"] in NATIVES else N + drawn))
            drawn += c["character"] not in NATIVES
    return out


def bl(rom, a):
    h, l = struct.unpack_from("<HH", rom, a - ROM)
    o = (h & 0x7FF) << 12 | (l & 0x7FF) << 1
    return a + 4 + o - ((o & 0x400000) << 1) if h >> 11 == 0x1E and l >> 11 == 0x1F else None


def check(orig, patched, chars):
    """[(label, ok, detail)]"""
    u32 = lambda rom, a: struct.unpack_from("<I", rom, a - ROM)[0]
    out, man = [], json.loads((ROOT / "sprites/front/manifest.json").read_text())
    found = []
    for o in (0, 4, 12):
        p, i = struct.pack("<I", TABLE + o), -1
        while (i := orig.find(p, i + 1)) >= 0:
            if i % 4 == 0:
                found.append((ROM + i, o))
    new = {u32(patched, a) - o for a, o in found}
    t = min(new)
    size = ROW * N
    fine = len(found) == READERS and len(new) == 1 and t != TABLE and patched[t - ROM:t - ROM + size] == orig[TABLE - ROM:TABLE - ROM + size]
    out.append((f"front picture: all {READERS} readers share one longer copy of the table, the game's own {N} rows unchanged", bool(fine), ""))

    nm = subprocess.run(["arm-none-eabi-nm", str(ROOT / "build/back_pic.elf")], capture_output=True, text=True, check=True).stdout
    sym = {l.split()[2]: int(l.split()[0], 16) for l in nm.splitlines()}
    good = all(bytes(patched[a - ROM:a - ROM + 8]) == struct.pack("<HHI", 0x4B00, 0x4718, sym[f] | 1) for f, a in HOOKS.items())
    if MUGSHOT:     # ldr r3,=f ; mov r2,pc ; adds r2,#11 ; mov lr,r2 ; bx r3 ; nop ; .word f ; movs r1,#136 ; lsls r1,#1 ; nops to the BL
        good = good and bytes(patched[MUGSHOT - ROM:MUGSHOT - ROM + 32]) == struct.pack(
            "<6HI8H", 0x4B02, 0x467A, 0x320B, 0x4696, 0x4718, 0x46C0, sym["CM_MugshotPic"] | 1, 0x2188, 0x0049, *[0x46C0] * 6)
    out.append((f"front picture: {len(HOOKS) + bool(MUGSHOT)} hooks reach back_pic.c", good, ""))

    want, bad, drawn = dict(rows(chars)), [], 0
    for i, c in enumerate(chars):
        n = c["character"]
        if c.get("hidden"):
            continue
        k, e = want[n], man[n]
        y, g, nbytes, _, p, _, z = struct.unpack_from("<IIHHIHH", patched, t - ROM + ROW * k)
        picker = struct.unpack_from("<II", patched, SPRITE_PTRS - ROM + 8 * i)
        fine = picker == (g, p) and nbytes == 0x800
        if n not in NATIVES:
            drawn += 1
            src = [(ROOT / "sprites/front" / (e["stem"] + x)).read_bytes() for x in (".4bpp", ".gbapal")]
            fine = fine and (y, z) == (0, 0) and [lz(patched, g), lz(patched, p)] == src \
                and patched[t - ROM + ROW * k + 20:t - ROM + ROW * (k + 1)] == orig[TABLE - ROM + 20:TABLE - ROM + ROW]
        if not fine:
            bad.append(n)
    ids = struct.pack("<%dH" % len(chars), *[want.get(c["character"], 0xFFFF) if not c.get("hidden") else 0xFFFF for c in chars])
    code = sym[next(iter(BACK_HOOKS))] & ~0x7FF
    lits = {u32(patched, code + o) for o in range(0, 0x800, 4)}
    hit = {v + d for v in lits for d in (0, 2) if ROM <= v < ROM + len(patched) - len(ids) - 2 and bytes(patched[v + d - ROM:v + d - ROM + len(ids)]) == ids}
    out.append((f"front picture: every offered character's picture id ({drawn} drawn, {len(want) - drawn} the game's own)", len(hit) == 1, f"{hit}"))
    out.append((f"front picture: picture and palette of all {drawn} are the vendored art, and the picker shows the same one", not bad and drawn > 90,
                ", ".join(bad[:5])))

    rets = {a + 4 for a in CALLS}
    lists = []
    for v in lits:
        if ROM <= v < ROM + len(patched) - 64:
            w = struct.unpack_from("<%dI" % (len(rets) + 1), patched, v - ROM)
            lists += [v] if set(w[:-1]) == rets and w[-1] == 0 else []
    sites = all(bl(orig, a) == bl(patched, a) == f for a, f in CALLS.items()) and bl(patched, CARD) in HOOKS.values() and CARD + 4 in lits
    out.append((f"front picture: exactly the {len(CALLS)} call sites of the player's own picture + the trainer card follow the character", sites and len(lists) == 1, f"{lists}"))
    return out
