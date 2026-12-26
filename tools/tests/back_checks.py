"""Battle back sprite, static layer (2026-12-25): used by verify_artifacts.py. The same file in Seaglass and Lazarus.
Expected values: the vendored art (sprites/back/), the BASE ROM's own rows, and literal ids for the people the games draw themselves."""
import json
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEA = (ROOT / "tools/character_mode/seaglass_ow_player.py").is_file()     # not the folder name: a clone may be called anything
ROM, ROW = 0x08000000, 24
BACKS, TMPL, N, ANIMS5 = (0x083CD8E8, 0x0893DF38, 8, 0x083CD7CC) if SEA else (0x08482E7C, 0x08CCB168, 36, 0x084829E0)
NATIVES = {"Brendan": 0, "May": 1} if SEA else {"Ethan": 28, "Lyra": 29, "Calem": 8, "Serena": 9, "Elio": 30, "Selene": 31}
READERS = 19 if SEA else 18                 # literals that name a table: 15 + 3 + 1 / 17 + 1
HOOKS = ({"CM_PlayerBackPicId": 0x0805FDA8, "CM_IntroTrainerBallThrow": 0x084BA064, "CM_SafariDrawTrainerPic": 0x084BAA80} if SEA
         else {"CM_GetPlayerTrainerPicId": 0x0818E7F8})


def windows(orig, chars, build):
    """[(file offset, bytes)] this feature may write"""
    import trainer_pics
    writes, patches, _ = trainer_pics.plan(bytes(orig), chars, build)
    return [(a - ROM, len(b)) for a, b, *_ in writes] + [(a - ROM, len(b)) for a, b, _ in patches]


def lz(rom, a):
    o, n, out = a - ROM + 4, struct.unpack_from("<I", rom, a - ROM)[0] >> 8, bytearray()
    while len(out) < n:
        flags, o = rom[o], o + 1
        for k in range(8):
            if len(out) >= n:
                break
            if flags & (0x80 >> k):
                w, o = rom[o] << 8 | rom[o + 1], o + 2
                for _ in range((w >> 12) + 3):
                    out.append(out[-(w & 0xFFF) - 1])
            else:
                out.append(rom[o])
                o += 1
    return bytes(out[:n])


def check(orig, patched, chars):
    """[(label, ok, detail)]"""
    u32 = lambda rom, a: struct.unpack_from("<I", rom, a - ROM)[0]
    out, man = [], json.loads((ROOT / "sprites/back/manifest.json").read_text())

    def refs(v):
        p, i, r = struct.pack("<I", v), -1, []
        while (i := orig.find(p, i + 1)) >= 0:
            if i % 4 == 0:
                r.append(ROM + i)
        return r
    rb, rb4, rt = refs(BACKS), refs(BACKS + 4), refs(TMPL)
    nb, nt = {u32(patched, r) for r in rb} | {u32(patched, r) - 4 for r in rb4}, {u32(patched, r) for r in rt}
    ok = len(nb) == len(nt) == 1 and len(rb) + len(rb4) + len(rt) == READERS
    b, t = min(nb), min(nt)
    same = ok and patched[b - ROM:b - ROM + ROW * N] == orig[BACKS - ROM:BACKS - ROM + ROW * N] \
        and patched[t - ROM:t - ROM + ROW * N] == orig[TMPL - ROM:TMPL - ROM + ROW * N] and BACKS not in nb and TMPL not in nt
    out.append((f"battle back: all {READERS} readers share one longer copy of each table, the game's own {N} rows unchanged", bool(same), ""))
    nm = subprocess.run(["arm-none-eabi-nm", str(ROOT / "build/back_pic.elf")], capture_output=True, text=True, check=True).stdout
    sym = {l.split()[2]: int(l.split()[0], 16) for l in nm.splitlines()}
    good = all((bytes(patched[a - ROM:a - ROM + 8]) == struct.pack("<HHI", 0x4B00, 0x4718, sym[f] | 1)) if a % 4 == 0 and a < 0x08300000
               else u32(patched, a) == sym[f] | 1 for f, a in HOOKS.items())
    out.append((f"battle back: {len(HOOKS)} hook(s) reach back_pic.c", good, ""))
    want, bad, drawn = [], [], 0
    for c in chars:
        n = c["character"]
        if c.get("hidden"):
            want.append(0xFFFF)
        elif n in NATIVES:
            want.append(NATIVES[n])
        else:
            want.append(N + drawn)
            drawn += 1
            k, e = want[-1], man[n]
            size, frames, zero, g, nbytes, _, pal, _, _, an = struct.unpack_from("<BBHIHHIHHI", patched, b - ROM + ROW * k)
            gfx, p = (ROOT / "sprites/back" / (e["stem"] + ".4bpp")).read_bytes(), (ROOT / "sprites/back" / (e["stem"] + ".gbapal")).read_bytes()
            row = bytes(patched[t - ROM + ROW * k:t - ROM + ROW * (k + 1)])
            im = struct.unpack_from("<I", row, 12)[0]
            fine = (size, frames, zero, nbytes, an) == (8, 5, 0, 0x2800, ANIMS5) and patched[g - ROM:g - ROM + 0x2800] == gfx and lz(patched, pal) == p
            fine = fine and row[:12] + row[16:] == bytes(orig[TMPL - ROM + ROW * 2:TMPL - ROM + ROW * 2 + 12] + orig[TMPL - ROM + ROW * 2 + 16:TMPL - ROM + ROW * 3])
            fine = fine and all(struct.unpack_from("<II", patched, im - ROM + 8 * f) == (g + 0x800 * f, 0x800) for f in range(5))
            if not fine:
                bad.append(n)
    ids = struct.pack("<%dH" % len(want), *want)
    code = sym[next(iter(HOOKS))] & ~0x7FF
    lits = {u32(patched, code + o) for o in range(0, 0x800, 4)}
    # the compiler may fold the 1-based character id into the literal (the table - 2)
    hit = {v + d for v in lits for d in (0, 2) if ROM <= v < ROM + len(patched) - len(ids) - 2 and bytes(patched[v + d - ROM:v + d - ROM + len(ids)]) == ids}
    out.append((f"battle back: every offered character's picture id ({drawn} drawn, {sum(w < N for w in want)} the game's own)", len(hit) == 1, f"{hit}"))
    out.append((f"battle back: the five poses, palette and sprite template of all {drawn} are the vendored art", not bad and drawn > 100, ", ".join(bad[:5])))
    return out
