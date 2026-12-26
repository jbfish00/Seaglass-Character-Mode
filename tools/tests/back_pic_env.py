#!/usr/bin/env python3
"""eval "$(back_pic_env.py NAME OUT)": the expected battle back pictures of one character, from the SOURCE art (sprites/back/)
or, for a character the game draws itself, from the BASE ROM. Never from the build. The same file in Seaglass and Lazarus."""
import json
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SEA = (ROOT / "tools/character_mode/seaglass_ow_player.py").is_file()     # not the folder name: a clone may be called anything
BASE, TABLE = (("seaglass v3.0.gba", 0x083CD8E8) if SEA else ("lazarus-v2.gba", 0x08482E7C))
name, out = sys.argv[1:3]
chars = json.loads((ROOT / "tools/character_mode/characters_manifest.json").read_text())["characters"]
e = json.loads((ROOT / "sprites/back/manifest.json").read_text())[name]
if "native" in e:
    rom = (ROOT / "rom" / BASE).read_bytes()
    size, frames, _, gfx, n, _, pal = struct.unpack_from("<BBHIHHI", rom, TABLE - 0x08000000 + 24 * e["native"])
    o = pal - 0x08000000 + 4                    # LZ77 palette: 32 bytes
    p = bytearray()
    while len(p) < 32:
        flags, o = rom[o], o + 1
        for k in range(8):
            if len(p) >= 32:
                break
            if flags & (0x80 >> k):
                w, o = rom[o] << 8 | rom[o + 1], o + 2
                for _ in range((w >> 12) + 3):
                    p.append(p[-(w & 0xFFF) - 1])
            else:
                p.append(rom[o])
                o += 1
    art = rom[gfx - 0x08000000:gfx - 0x08000000 + 0x800 * frames] + bytes(p[:32])
else:
    frames = 5
    art = (ROOT / "sprites/back" / (e["stem"] + ".4bpp")).read_bytes() + (ROOT / "sprites/back" / (e["stem"] + ".gbapal")).read_bytes()
Path(out).write_bytes(art)
idx = next(i for i, c in enumerate(chars) if c["character"] == name)
print("export CM_STILL=1" if "native" in e else "unset CM_STILL")
print(f"export CM_BACK_EXPECT='{out}' CM_FRAMES={frames} CM_CHAR={idx + 1} CM_GAME={'seaglass' if SEA else 'lazarus'}")
