#!/usr/bin/env python3
"""eval "$(rare_screen_env.py NAME OUT)": what the credits' cyclist, the Frontier Pass's head and the map figure of one character must look
like, from the SOURCE art (sprites/ow_player/), never from the build. OUT = palette, 7 cyclist pictures of 64x64, the head 16x16,
the 32 bytes x n of the first walking frame."""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
name, out = sys.argv[1:3]
art = ROOT / "sprites/ow_player"
e = json.loads((art / "manifest.json").read_text())["characters"][name]
w = e["width"]
foot, act = ((art / (e["stem"] + x)).read_bytes() for x in (".4bpp", "_act.4bpp"))
foot = foot[:w * 16]


def pixels(b, w):
    p = [[0] * w for _ in range(len(b) * 2 // w)]
    for i, v in enumerate(b):
        t, r = divmod(i, 32)
        for k, c in enumerate((v & 15, v >> 4)):
            p[t // (w // 8) * 8 + r // 4][t % (w // 8) * 8 + r % 4 * 2 + k] = c
    return p


def tiles(p):
    return bytes(p[y + r][x + c] | p[y + r][x + c + 1] << 4 for y in range(0, len(p), 8) for x in range(0, len(p[0]), 8) for r in range(8) for c in range(0, 8, 2))


ride, credits = e["actions"]["ride"][0], b""
for k in (7, 2, 8, 2, 2, 2, 2):
    big = [[0] * 64 for _ in range(64)]
    for y, row in enumerate(pixels(act[(ride + k) * 512:(ride + k + 1) * 512], 32)):
        big[24 + y][16:48] = row
    credits += tiles(big)
head = tiles([row[(w - 16) // 2:(w + 16) // 2] for row in pixels(foot, w)[15:31]])
blob = (art / (e["stem"] + ".gbapal")).read_bytes() + credits + head + foot
Path(out).write_bytes(blob)
chars = json.loads((ROOT / "tools/character_mode/characters_manifest.json").read_text())["characters"]
print(f"export CM_CHAR={next(i for i, c in enumerate(chars) if c['character'] == name) + 1} CM_RARE='{out}' CM_FOOT={len(foot)}")
