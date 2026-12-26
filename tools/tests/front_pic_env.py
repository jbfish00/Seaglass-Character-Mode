#!/usr/bin/env python3
"""eval "$(front_pic_env.py NAME OUT)": the expected front picture of one character, from the SOURCE art (sprites/front/) or, for a
character the game draws itself, from the BASE ROM; then every front picture of the base ROM (0x800 + 32 bytes each), from which the
test picks the player's stock one. Never from the build. The same file in Seaglass and Lazarus."""
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEA = (ROOT / "tools/character_mode/seaglass_ow_player.py").is_file()     # not the folder name: a clone may be called anything
BASE, TABLE, N = ("seaglass v3.0.gba", 0x083CCBC0, 93) if SEA else ("lazarus-v2.gba", 0x084818B4, 134)
rom = (ROOT / "rom" / BASE).read_bytes()


def lz(a):
    o, n, out = a - 0x08000000 + 4, struct.unpack_from("<I", rom, a - 0x08000000)[0] >> 8, bytearray()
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


def base(k):
    g, p = struct.unpack_from("<I4xI", rom, TABLE - 0x08000000 + 32 * k + 4)
    return lz(g) + lz(p)


name, out = sys.argv[1:3]
chars = json.loads((ROOT / "tools/character_mode/characters_manifest.json").read_text())["characters"]
e = json.loads((ROOT / "sprites/front/manifest.json").read_text())[name]
own = base(e["native"]) if "native" in e else b"".join((ROOT / "sprites/front" / (e["stem"] + x)).read_bytes() for x in (".4bpp", ".gbapal"))
assert len(own) == 0x820
Path(out).write_bytes(own + b"".join(base(k) for k in range(N)))
idx = next(i for i, c in enumerate(chars) if c["character"] == name)
sys.path.insert(0, str(Path(__file__).resolve().parent))
import front_checks  # noqa: E402  (the literal row order, independent of the build)
print(f"export CM_FRONT_ROW={dict(front_checks.rows(chars))[name]}")
print(f"export CM_FRONT_EXPECT='{out}' CM_CHAR={idx + 1} CM_GAME={'seaglass' if SEA else 'lazarus'}")
