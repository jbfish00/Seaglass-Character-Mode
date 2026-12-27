"""The player's battle back sprite (2026-12-25) and front picture (2026-12-26) follow the character. The same file in Seaglass and Lazarus.

Both games keep two parallel tables of 24-byte rows, one row per trainer back picture:
    gTrainerBacksprites   {u8 size, u8 frames, u16 0; {u32 gfx, u16 bytes, u16 tag}; {u32 LZ palette, u16 tag, u16 0}; u32 anims}
    sTrainerBackSpriteTemplates  a SpriteTemplate whose `images` points at the {gfx, 0x800} frame list
Both are copied to free space with one more row per character that has art (5 frames: idle, wind-up, arm back, release,
follow-through, played by the game's own five-frame throw), every literal that names a table is repointed, and
src/back_pic.c answers "which back picture is the player's" with the character's row. Link battles keep the stock picture.
Front pictures (trainer card, Hall of Fame, the Elite Four / Champion transition, Battle Dome cards, the Pokedex size screen, Lazarus's
Continue screen): gTrainerSprites, 32-byte rows {u32 y offset; {u32 LZ gfx, u16 0x800, u16 tag}; {u32 LZ palette, u16 tag, u16 0}; u32 anims;
u16 mugshot x, y; u32 mugshot rotation}, gets the same longer copy. Only the call sites in `front_calls` (the player's own picture) follow the
character; the engine's other users of the same functions (link partners, the new-game intro, the outfit menu) keep their picture.
Art: sprites/front/ (<stem>.4bpp = 64x64). sprites/back/ (<stem>.4bpp = 5 x 64x64, <stem>.gbapal, manifest.json; {"native": id} = the game draws that person itself)."""
import json
import re
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
ART = ROOT / "sprites" / "back"
FRONT = ROOT / "sprites" / "front"
FROW = 32
ROM = 0x08000000
ROW = 24
FRAME, FRAMES = 0x800, 5
CODE_MAX = 0xA00
# Lazarus, Mugshots_CreateTrainerPics: `CreateTrainerSprite(gOutfits[outfit].trainerPics[gender][0], ...)` is computed in place (32 bytes,
# leaving r0 = picture, r1 = 272). Rewritten to call CM_MugshotPic: ldr r3,=f; mov r2,pc; adds r2,#11; mov lr,r2; bx r3; nop; .word f; movs/lsls r1; nops
MUGSHOT = (0x080B4CD0, bytes.fromhex("1868837d1b07190f5b0e5b185b005b188821007a1b183c4a05339b004900d05c"), "CM_MugshotPic")
NOT_POINTERS = (0x08E78B7C,)      # Lazarus: four bytes inside a compressed picture that look like row 21's address
CFG = {
    "Lazarus": dict(
        backs=0x08482E7C, n=36, templates=0x08CCB168, anims5=0x084829E0, region=(0x09A80000, 0x09D00000), define="GAME_LAZARUS",
        backs_refs=(0x0805C3B4, 0x0805C424, 0x0806061C, 0x08060EF8, 0x08061774, 0x08061A94, 0x08062E00, 0x08063068, 0x080633BC,
                    0x08063AA8, 0x08063D10, 0x0806753C, 0x0807940C, 0x0818DBC8, 0x081C2D6C, 0x081FF7E8, 0x0822BE4C),
        backs4_refs=(), template_refs=(0x081C2D68,),
        # GetPlayerTrainerPicIdByOutfitGenderType(outfit, gender, type): type 1 = back
        entry=(0x0818E7F8, bytes.fromhex("431e10b50e2b0bd8"), "CM_GetPlayerTrainerPicId"), pointers=(),
        fronts=0x084818B4, nf=134, blobs=0x09680000,
        front_refs={0: (0x08061AA8, 0x08067444, 0x08067558, 0x080793AC, 0x0807942C, 0x080B4DCC, 0x0812DA28, 0x0812DA64, 0x081EE628,
                        0x0822BEE4, 0x0822BF24, 0x0822C388, 0x0822C460, 0x0822C60C), 4: (0x0822BE50,), 12: (0x0822BEE0,)},
        # PlayerGenderToFrontTrainerPicId(gender), here only used by the two Pokedex size screens for the player
        front_entries=((0x081C8044, bytes.fromhex("0006431e98414730"), "CM_FrontPicByGender"),),
        # return addresses: Hall of Fame, two Battle Dome cards, Continue screen (boy, girl); size screens; own trainer card
        front_calls=(0x08155820, 0x0806DEE8, 0x0806EC70, 0x0823A42A, 0x0823A4D8, 0x081B1008, 0x081BC35C), card_call=0x0822A9F8, remote=0x0300261D),
    "Seaglass": dict(
        backs=0x083CD8E8, n=8, templates=0x0893DF38, anims5=0x083CD7CC, region=(0x09800000, 0x09C00000), define="GAME_SEAGLASS",
        backs_refs=(0x0805BA80, 0x0805BAF0, 0x0805FEC8, 0x080607E4, 0x08061040, 0x0806136C, 0x08062718, 0x08062980, 0x08062CC8,
                    0x080633CC, 0x08063634, 0x08066E60, 0x08078D30, 0x081A9260, 0x081E3174),
        backs4_refs=(0x0820F854, 0x0820FAD4, 0x0820FEDC), template_refs=(0x081A925C,),
        # PlayerGetTrainerBackPicId(); the throw and the Safari Zone's draw read the gender themselves and are only reached
        # through the controller command tables, so those two entries are repointed
        entry=(0x0805FDA8, bytes.fromhex("104b1b6800b59b07"), "CM_PlayerBackPicId"),
        pointers=((0x084BA064, 0x080607B9, "CM_IntroTrainerBallThrow"), (0x084BAA80, 0x08062C95, "CM_SafariDrawTrainerPic"),
                  (0x080F32D4, 0x080F3571, "CM_CreditsHero"), (0x0866834C, 0x08141345, "CM_PassHead")),
        # map figures on other screens (2026-12-26): the cable car and the interview screen show the rival's ids (100, 105), the same
        # pictures as the hero's own ids (0, 89), which ow_sprite.c answers with the character
        ids=((0x080DE4A8, bytes([100, 0, 105, 0]), bytes([0, 0, 89, 0])), (0x08109BAC, bytes([5]), bytes([89])), (0x08109BBA, bytes([100]), bytes([0]))),
        fronts=0x083CCBC0, nf=93, blobs=0x08F20800,
        front_refs={0: (0x08061380, 0x08066D68, 0x08066E7C, 0x08078CE4, 0x08078D48, 0x080B3F48, 0x08125134, 0x08125170, 0x081D425C,
                        0x0820F8EC, 0x0820F92C, 0x0820FDBC, 0x0820FED4, 0x08210074), 4: (0x0820F858, 0x0820FAF0), 12: (0x0820F8E8,)},
        # PlayerGenderToFrontTrainerPicId, PlayerGenderToFrontTrainerPicId_Debug (Hall of Fame only), FacilityClassToPicIndex (card, intro)
        front_entries=((0x081AE4F0, bytes.fromhex("0006431e98414730"), "CM_FrontPicByGender"),
                       (0x082100B8, bytes.fromhex("00060906090e000e"), "CM_HallOfFamePic"),
                       (0x081AE4E0, bytes.fromhex("024b0004000c185c"), "CM_FacilityClassPic")),
        # return addresses: two Battle Dome cards (three places), the mugshot transition, two size screens; own trainer card
        front_calls=(0x0806DC60, 0x0806EC62, 0x0806EC6A, 0x080B3E64, 0x081997C0, 0x081A3680), card_call=0x0820E400, remote=0x03002619),
}


def cfg():
    # by a file only that repo has, not by the folder name: a clone may be called anything
    return CFG[next(n for n in CFG if (HERE / (n.lower() + "_ow_player.py")).is_file())]


def manifest():
    return json.loads((ART / "manifest.json").read_text())


def lz_raw(b):
    """GBA LZ77 with literals only"""
    out = bytearray(struct.pack("<I", len(b) << 8 | 0x10))
    for i in range(0, len(b), 8):
        out += b"\x00" + b[i:i + 8]
    return bytes(out + b"\x00" * (-len(out) % 4))


def lz_pack(b):
    """GBA LZ77, greedy, distance >= 2 (safe for the VRAM routine)"""
    out, i, seen = bytearray(struct.pack("<I", len(b) << 8 | 0x10)), 0, {}
    while i < len(b):
        at, flags = len(out), 0
        out.append(0)
        for k in range(8):
            if i >= len(b):
                break
            best = (0, 0)
            for j in reversed(seen.get(b[i:i + 3], ())):
                if i - j > 4096:
                    break
                n = 3
                while n < 18 and i + n < len(b) and b[j + n] == b[i + n]:
                    n += 1
                if i - j >= 2 and n > best[0]:
                    best = (n, i - j)
                    if n == 18:
                        break
            n = best[0] if best[0] >= 3 else 1
            if n > 1:
                flags |= 0x80 >> k
                w = (n - 3) << 12 | best[1] - 1
                out += bytes((w >> 8, w & 255))
            else:
                out.append(b[i])
            for q in range(i, i + n):
                if len(b) - q >= 3:
                    seen.setdefault(b[q:q + 3], []).append(q)
            i += n
        out[at] = flags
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
    for o in range(0, FROW * c["nf"], 4):
        assert refs(rom, c["fronts"] + o) == c["front_refs"].get(o, ()), hex(o)
    for k in range(c["nf"]):
        y, gfx, n, tag, pal, ptag, zero = struct.unpack_from("<IIHHIHH", rom, c["fronts"] - ROM + FROW * k)
        assert (n, tag, ptag, zero) == (0x800, k, k, 0) and u32(gfx) == 0x800 << 8 | 0x10 and u32(pal) == 32 << 8 | 0x10, k
    for a, old, _ in c["front_entries"]:
        assert rom[a - ROM:a - ROM + 8] == old and a % 4 == 0, hex(a)
    for a in (*c["front_calls"], c["card_call"]):        # each is the return address of a BL to one of the hooked functions
        h, l = struct.unpack_from("<HH", rom, a - 4 - ROM)
        assert h >> 11 == 0x1E and l >> 11 == 0x1F, hex(a)
        o = (h & 0x7FF) << 12 | (l & 0x7FF) << 1
        assert a + o - ((o & 0x400000) << 1) in (c["entry"][0], *(e[0] for e in c["front_entries"])), hex(a)
    if "GAME_LAZARUS" == c["define"]:
        assert rom[MUGSHOT[0] - ROM:MUGSHOT[0] - ROM + 32] == MUGSHOT[1]


def front_rows(rom, chars):
    """[(gfx, palette) or a native row number or None] for every character: the picker's own portrait table (cm_sprite_offsets.bin)"""
    c, man = cfg(), json.loads((FRONT / "manifest.json").read_text())
    offs, out = (HERE / "cm_sprite_offsets.bin").read_bytes(), []
    for i, ch in enumerate(chars):
        e = None if ch.get("hidden") else man.get(ch["character"])
        g, p = struct.unpack_from("<II", offs, 8 * i)
        if e is None:
            out.append(None)
        elif "native" in e:
            assert (g, p) == struct.unpack_from("<I4xI", rom, c["fronts"] - ROM + FROW * e["native"] + 4)[:2], ch["character"]
            out.append(e["native"])
        else:
            assert g < ROM and p < ROM, ch["character"]
            out.append((c["blobs"] + g, c["blobs"] + p))
    return out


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

    fronts, fids, frow = bytearray(rom[c["fronts"] - ROM:c["fronts"] - ROM + FROW * c["nf"]]), [], c["nf"]
    for f in front_rows(rom, chars):
        if not isinstance(f, tuple):
            fids.append(0xFFFF if f is None else f)
            continue
        fronts += struct.pack("<IIHHIHH", 0, f[0], 0x800, frow, f[1], frow, 0) + fronts[20:FROW]
        fids.append(frow)
        frow += 1
    assert frow <= 256                              # CreateTrainerSprite takes a u8
    a_fronts, a_fids = put(fronts, "gTrainerSprites"), put(struct.pack("<%dH" % len(fids), *fids), "front picture ids")
    a_calls = put(struct.pack("<%dI" % (len(c["front_calls"]) + 1), *c["front_calls"], 0), "the player's own front pictures: return addresses")
    for o, rr in c["front_refs"].items():
        for r in rr:
            patches.append((r, struct.pack("<I", c["fronts"] + o), struct.pack("<I", a_fronts + o)))

    obj, elf, bn = (build / ("back_pic." + x) for x in ("o", "elf", "bin"))
    subprocess.run(["arm-none-eabi-gcc", "-c", "-mthumb", "-mcpu=arm7tdmi", "-O2", "-ffreestanding", "-fno-builtin", "-Wall", "-Wextra",
                    "-D" + c["define"], f"-DBACK_IDS={a_ids:#x}", f"-DBACKS={a_backs:#x}", f"-DNUM_CHARACTERS={len(chars)}",
                    f"-DFRONT_IDS={a_fids:#x}", f"-DOWN_CALLS={a_calls:#x}", f"-DCARD_CALL={c['card_call']:#x}", f"-DLINK_PLAYERS_RECEIVED={c['remote']:#x}",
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
    for a, old, name in c["front_entries"]:
        patches.append((a, old, struct.pack("<HHI", 0x4B00, 0x4718, sym(name))))
    if c["define"] == "GAME_LAZARUS":
        a, old, name = MUGSHOT
        patches.append((a, old, struct.pack("<6HI8H", 0x4B02, 0x467A, 0x320B, 0x4696, 0x4718, 0x46C0, sym(name), 0x2188, 0x0049, *[0x46C0] * 6)))
    for a, old, name in c["pointers"]:
        patches.append((a, struct.pack("<I", old), struct.pack("<I", sym(name))))
    patches += c.get("ids", ())
    info = dict(fronts=a_fronts, front_ids=a_fids, front_calls=a_calls, front_drawn=frow - c["nf"], backs=a_backs, templates=a_tmpl, ids=a_ids, rows=row, drawn=row - c["n"], end=at, code=len(code),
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
            f"{info['front_drawn']} front pictures, table @ {info['fronts']:#x}, "
            f"{info['code']} B code, data to {info['end']:#x}, {len(patches)} literals / pointers patched")
