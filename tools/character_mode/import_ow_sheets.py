#!/usr/bin/env python3
"""Vendor the player-grade overworld sheets this repo's characters use.

The sheets are ROWE's built overworld art (pokeemerald player layout: stand and
walk in frames 0-8, run frames 9-17, 4bpp + one 16-colour palette each), as the
Radical Red port already imported them. This copies the ones whose character is
in this repo's characters_manifest.json into sprites/ow_player/, with a manifest
holding only those, so the build never reads outside this repo.

The source directory is an ARGUMENT (the Radical Red port's sprites/ow_player/),
never a literal path: check_repo_selfcontained.py forbids a sibling path here.

    python3 tools/character_mode/import_ow_sheets.py <source sprites/ow_player dir> [--merge]

--merge replaces only the characters the source holds (2026-12-25, GBC-style sheets).
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / "sprites" / "ow_player"
CHAR_MANIFEST = ROOT / "tools" / "character_mode" / "characters_manifest.json"


def merge(src):
    """Replace only the characters `src` holds; every other vendored sheet stays (2026-12-25, GBC-style sheets)."""
    src = Path(src)
    m = json.loads((src / "manifest.json").read_text())
    names = {c["character"] for c in json.loads(CHAR_MANIFEST.read_text())["characters"]}
    mine = json.loads((DEST / "manifest.json").read_text())
    for n, e in m["characters"].items():
        assert n in names, n
        old = mine["characters"].get(n)
        size = len((src / f"{e['stem']}.4bpp").read_bytes())
        assert size == 18 * e["width"] * e["height"] // 2, (n, size)
        if old and old["stem"] != e["stem"] and not any(
                k != n and v["stem"] == old["stem"] for k, v in mine["characters"].items()):
            for ext in (".4bpp", ".gbapal", ".png"):
                (DEST / f"{old['stem']}{ext}").unlink(missing_ok=True)
        for ext in (".4bpp", ".gbapal", ".png") + (("_act.4bpp", "_act.png") if "actions" in e else ()):
            shutil.copy2(src / f"{e['stem']}{ext}", DEST / f"{e['stem']}{ext}")
        mine["characters"][n] = dict(e)
    mine["characters"] = dict(sorted(mine["characters"].items()))
    mine["count"] = len(mine["characters"])
    (DEST / "manifest.json").write_text(json.dumps(mine, indent=1) + "\n")
    print(f"{len(m['characters'])} sheets merged into {DEST.relative_to(ROOT)} ({mine['count']} in all)")


def main(src):
    src = Path(src)
    m = json.loads((src / "manifest.json").read_text())
    names = {c["character"] for c in json.loads(CHAR_MANIFEST.read_text())["characters"]}
    keep = {n: e for n, e in m["characters"].items() if n in names}
    DEST.mkdir(parents=True, exist_ok=True)
    for e in keep.values():
        for ext in (".4bpp", ".gbapal", ".png"):
            shutil.copy2(src / f"{e['stem']}{ext}", DEST / f"{e['stem']}{ext}")
    out = {"source": m["source"], "frames": m["frames"], "count": len(keep),
           "characters": dict(sorted(keep.items()))}
    (DEST / "manifest.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{len(keep)} sheets -> {DEST.relative_to(ROOT)}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[2] == "--merge":
        merge(sys.argv[1])
        raise SystemExit(0)
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    main(sys.argv[1])
