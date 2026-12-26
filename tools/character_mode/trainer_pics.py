"""The player's battle back sprite follows the character (2026-12-25). The same file in Seaglass and Lazarus.

Both games keep two parallel tables of 24-byte rows, one row per trainer back picture:
    gTrainerBacksprites   {u8 size, u8 frames, u16 0; {u32 gfx, u16 bytes, u16 tag}; {u32 LZ palette, u16 tag, u16 0}; u32 anims}
    sTrainerBackSpriteTemplates  a SpriteTemplate whose `images` points at the {gfx, 0x800} frame list
Both are copied to free space with one more row per character that has art (5 frames: idle, wind-up, arm back, release,
follow-through, played by the game's own five-frame throw), every literal that names a table is repointed, and
src/back_pic.c answers "which back picture is the player's" with the character's row. Link battles keep the stock picture.
Art: sprites/back/ (<stem>.4bpp = 5 x 64x64, <stem>.gbapal, manifest.json; {"native": id} = the game draws that person itself)."""
import json
import re
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "sprites" / "back"
ROM = 0x08000000
ROW = 24
FRAME, FRAMES = 0x800, 5
CODE_MAX = 0x400
NOT_POINTERS = (0x08E78B7C,)      # Lazarus: four bytes inside a compressed picture that look like row 21's address
CFG = {
    "Lazarus-Character-Mode": dict(
        backs=0x08482E7C, n=36, templates=0x08CCB168, anims5=0x084829E0, region=(0x09A80000, 0x09D00000), define="GAME_LAZARUS",
        backs_refs=(0x0805C3B4, 0x0805C424, 0x0806061C, 0x08060EF8, 0x08061774, 0x08061A94, 0x08062E00, 0x08063068, 0x080633BC,
                    0x08063AA8, 0x08063D10, 0x0806753C, 0x0807940C, 0x0818DBC8, 0x081C2D6C, 0x081FF7E8, 0x0822BE4C),
        backs4_refs=(), template_refs=(0x081C2D68,),
        # GetPlayerTrainerPicIdByOutfitGenderType(outfit, gender, type): type 1 = back
        entry=(0x0818E7F8, bytes.fromhex("431e10b50e2b0bd8"), "CM_GetPlayerTrainerPicId"), pointers=()),
    "Seaglass-Character-Mode": dict(
        backs=0x083CD8E8, n=8, templates=0x0893DF38, anims5=0x083CD7CC, region=(0x09800000, 0x09C00000), define="GAME_SEAGLASS",
        backs_refs=(0x0805BA80, 0x0805BAF0, 0x0805FEC8, 0x080607E4, 0x08061040, 0x0806136C, 0x08062718, 0x08062980, 0x08062CC8,
                    0x080633CC, 0x08063634, 0x08066E60, 0x08078D30, 0x081A9260, 0x081E3174),
        backs4_refs=(0x0820F854, 0x0820FAD4, 0x0820FEDC), template_refs=(0x081A925C,),
        # PlayerGetTrainerBackPicId(); the throw and the Safari Zone's draw read the gender themselves and are only reached
        # through the controller command tables, so those two entries are repointed
        entry=(0x0805FDA8, bytes.fromhex("104b1b6800b59b07"), "CM_PlayerBackPicId"),
        pointers=((0x084BA064, 0x080607B9, "CM_IntroTrainerBallThrow"), (0x084BAA80, 0x08062C95, "CM_SafariDrawTrainerPic"))),
}


def cfg():
    name = next((n for n in CFG if n in str(ROOT)), None)
    assert name, ROOT
    return CFG[name]


def manifest():
    return json.loads((ART / "manifest.json").read_text())


def lz_raw(b):
    """GBA LZ77 with literals only"""
    out = bytearray(struct.pack("<I", len(b) << 8 | 0x10))
    for i in range(0, len(b), 8):
        out += b"\x00" + b[i:i + 8]
    return bytes(out + b"\x00" * (-len(out) % 4))


def refs(rom, value):
    """every word-aligned place in the base ROM that holds this address"""
    p, i, out = struct.pack("<I", value), -1, []
    while (i := rom.find(p, i + 1)) >= 0:
        if i % 4 == 0:
            out.append(ROM + i)
    return tuple(out)


def check_engine(rom):
    c = cfg()
    u32 = lambda a: struct.unpack_from("<I", rom, a - ROM)[0]
    end = c["backs"] + ROW * c["n"]
    assert refs(rom, c["backs"]) == c["backs_refs"] and refs(rom, c["backs"] + 4) == c["backs4_refs"]
    assert refs(rom, c["templates"]) == c["template_refs"]
    for o in range(8, ROW * c["n"], 4):         # nothing points inside a table (a missed reader would keep the old rows)
        hits = [r for t in ("backs", "templates") for r in refs(rom, c[t] + o) if r not in NOT_POINTERS]
        assert not hits, (hex(o), [hex(r) for r in hits])
    for k in range(c["n"]):
        size, frames, zero, gfx, nbytes, tag, pal, ptag, z2, anims = struct.unpack_from("<BBHIHHIHHI", rom, c["backs"] - ROM + ROW * k)
        assert (size, zero, tag, ptag, z2) == (8, 0, k, k, 0) and nbytes == FRAME * frames and frames in (4, 5), k
        assert rom[pal - ROM] == 0x10 and u32(pal) >> 8 == 32, k
        assert u32(u32(c["templates"] + ROW * k + 12)) == gfx, k
        assert (anims == c["anims5"]) == (frames == 5), k
    assert end <= c["templates"] or c["templates"] < c["backs"]
    a, old, _ = c["entry"]
    assert rom[a - ROM:a - ROM + 8] == old and a % 4 == 0
    for a, old, _ in c["pointers"]:
        assert u32(a) == old, hex(a)


def plan(rom, chars, build):
    """(writes [(address, bytes, label)], patches [(address, old bytes, new bytes)], info)"""
    check_engine(rom)
    c, man = cfg(), manifest()
    lo, hi = c["region"]
    assert all(b == 0xFF for b in rom[lo - ROM:min(hi - ROM, len(rom))])
    at, writes, patches = lo + CODE_MAX, [], []

    def put(b, label):
        nonlocal at
        a = at
        writes.append((a, bytes(b), label))
        at = (at + len(b) + 3) & ~3
        assert at <= hi, "trainer pictures: out of space"
        return a

    backs = bytearray(rom[c["backs"] - ROM:c["backs"] - ROM + ROW * c["n"]])
    tmpl = bytearray(rom[c["templates"] - ROM:c["templates"] - ROM + ROW * c["n"]])
    base_t = tmpl[ROW * 2:ROW * 3]
    ids, row = [], c["n"]
    for ch in chars:
        e = None if ch.get("hidden") else man.get(ch["character"])
        if e is None:
            ids.append(0xFFFF)
            continue
        if "native" in e:
            assert 0 <= e["native"] < c["n"]
            ids.append(e["native"])
            continue
        gfx, pal = (ART / (e["stem"] + ".4bpp")).read_bytes(), (ART / (e["stem"] + ".gbapal")).read_bytes()
        assert len(gfx) == FRAME * FRAMES and len(pal) == 32, e["stem"]
        g = put(gfx, "back " + e["stem"])
        p = put(lz_raw(pal), "back palette " + e["stem"])
        im = put(b"".join(struct.pack("<IHH", g + FRAME * f, FRAME, 0) for f in range(FRAMES)), "back frames " + e["stem"])
        backs += struct.pack("<BBHIHHIHHI", 8, FRAMES, 0, g, FRAME * FRAMES, row, p, row, 0, c["anims5"])
        t = bytearray(base_t)
        struct.pack_into("<I", t, 12, im)
        tmpl += t
        ids.append(row)
        row += 1
    a_backs, a_tmpl = put(backs, "gTrainerBacksprites"), put(tmpl, "back templates")
    a_ids = put(struct.pack("<%dH" % len(ids), *ids), "back picture ids")
    for r in c["backs_refs"]:
        patches.append((r, struct.pack("<I", c["backs"]), struct.pack("<I", a_backs)))
    for r in c["backs4_refs"]:
        patches.append((r, struct.pack("<I", c["backs"] + 4), struct.pack("<I", a_backs + 4)))
    for r in c["template_refs"]:
        patches.append((r, struct.pack("<I", c["templates"]), struct.pack("<I", a_tmpl)))

    obj, elf, bn = (build / ("back_pic." + x) for x in ("o", "elf", "bin"))
    subprocess.run(["arm-none-eabi-gcc", "-c", "-mthumb", "-mcpu=arm7tdmi", "-O2", "-ffreestanding", "-fno-builtin", "-Wall", "-Wextra",
                    "-D" + c["define"], f"-DBACK_IDS={a_ids:#x}", f"-DBACKS={a_backs:#x}", f"-DNUM_CHARACTERS={len(chars)}",
                    "-o", str(obj), str(ROOT / "src" / "back_pic.c")], check=True)
    subprocess.run(["arm-none-eabi-ld", "-Ttext", f"{lo:#x}", "--entry", c["entry"][2], "-o", str(elf), str(obj)], check=True)
    subprocess.run(["arm-none-eabi-objcopy", "-O", "binary", str(elf), str(bn)], check=True)
    code = bn.read_bytes()
    assert len(code) <= CODE_MAX, len(code)
    nm = subprocess.run(["arm-none-eabi-nm", str(elf)], check=True, capture_output=True, text=True).stdout
    sym = lambda n: int(re.search(rf"^([0-9a-f]+) T {n}$", nm, re.M).group(1), 16) | 1
    writes.append((lo, code, "back_pic.c"))
    a, old, name = c["entry"]
    patches.append((a, old, struct.pack("<HHI", 0x4B00, 0x4718, sym(name))))        # ldr r3,[pc,#0]; bx r3
    for a, old, name in c["pointers"]:
        patches.append((a, struct.pack("<I", old), struct.pack("<I", sym(name))))
    info = dict(backs=a_backs, templates=a_tmpl, ids=a_ids, rows=row, drawn=row - c["n"], end=at, code=len(code),
                native=sum(1 for i in ids if i < c["n"]))
    return writes, patches, info


def install(data, rom, chars, build):
    """write the plan into `data`; every written byte must still be free, every patched one still the base's"""
    writes, patches, info = plan(rom, chars, build)
    for a, b, label in writes:
        assert all(v == 0xFF for v in data[a - ROM:a - ROM + len(b)]), f"{label} @ {a:#x}: not free"
        data[a - ROM:a - ROM + len(b)] = b
    for a, old, new in patches:
        assert bytes(data[a - ROM:a - ROM + len(old)]) == old, hex(a)
        data[a - ROM:a - ROM + len(new)] = new
    return (f"{info['drawn']} drawn + {info['native']} native, tables @ {info['backs']:#x} / {info['templates']:#x} ({info['rows']} rows), "
            f"{info['code']} B code, data to {info['end']:#x}, {len(patches)} literals / pointers patched")
