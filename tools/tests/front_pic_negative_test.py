#!/usr/bin/env python3
"""Negative test for the front picture's static checks (front_checks.py, run by verify_artifacts.py). 2026-12-26.
The same file in Seaglass and Lazarus. Each case breaks a COPY of the built ROM in one way; exactly the named check(s) must fail.
The last case runs the whole verify_artifacts.py on a tampered copy, so a check that was never wired in shows up too.
THE ROM IS NEVER MODIFIED IN PLACE."""
import json
import os
import re
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(HERE), str(ROOT / "tools/character_mode")]
import front_checks as fc  # noqa: E402
import trainer_pics as tp  # noqa: E402
from cm_tally import assert_cases  # noqa: E402

GAME, BASE = ("seaglass", "seaglass v3.0.gba") if fc.SEA else ("lazarus", "lazarus-v2.gba")
EXPECT_CASES = 14 if fc.SEA else 15
READERS, HOOKS, IDS, ART, CALLS = range(5)         # the order front_checks.check reports in


def main():
    orig = (ROOT / "rom" / BASE).read_bytes()
    good = (ROOT / "build" / f"{GAME}_cm.gba").read_bytes()
    orig = orig + b"\xFF" * (len(good) - len(orig))
    chars = json.loads((ROOT / "tools/character_mode/characters_manifest.json").read_text())["characters"]
    with tempfile.TemporaryDirectory() as tmp:
        info = tp.plan(orig, chars, Path(tmp))[2]
    c = tp.cfg()
    R = lambda a: a - fc.ROM
    order = dict(fc.rows(chars))
    row = info["fronts"] + fc.ROW * order["Misty"]
    gfx, pal = struct.unpack_from("<I4xI", good, R(row) + 4)
    misty = next(i for i, x in enumerate(chars) if x["character"] == "Misty")
    native = next(i for i, x in enumerate(chars) if x["character"] in fc.NATIVES and not x.get("hidden"))

    def put(a, b):
        return lambda d: d.__setitem__(slice(R(a), R(a) + len(b)), b)

    def flip(a, v=0x11):
        return lambda d: d.__setitem__(R(a), d[R(a)] ^ v)
    a0, old0, _ = c["front_entries"][0]
    cases = [("control -- the real build", None, None),
             ("a hook reverted", put(a0, old0), HOOKS),
             ("a hook aimed two bytes further", flip(a0 + 4, 2), HOOKS),
             ("one reader left on the game's own table", put(c["front_refs"][0][4], struct.pack("<I", c["fronts"])), (READERS, ART)),
             ("one of the game's own rows changed", flip(info["fronts"] + fc.ROW + 4), READERS),
             ("Misty's picture is her neighbour's", put(row + 4, good[R(row) + 36:R(row) + 40]), ART),
             ("a colour of Misty's palette changed", flip(pal + 9), ART),
             ("the picker shows another picture than the card", put(fc.SPRITE_PTRS + 8 * misty, good[R(fc.SPRITE_PTRS) + 8 * misty + 8:][:4]), ART),
             ("the picker's pointer to one of the game's own pictures changed", flip(fc.SPRITE_PTRS + 8 * native, 4), ART),
             ("Misty's picture id is another", put(info["front_ids"] + 2 * misty, struct.pack("<H", 9999)), IDS),
             ("a call site dropped from the list", put(info["front_calls"] + 4, good[R(info["front_calls"]):][:4]), CALLS),
             ("a stranger's call site added to the list", put(info["front_calls"] + 4 * len(c["front_calls"]), struct.pack("<I", 0x08001234)), CALLS),
             ("control again -- nothing left behind", None, None)]
    if fc.MUGSHOT:
        cases.insert(3, ("the Elite Four transition put back", put(tp.MUGSHOT[0], tp.MUGSHOT[1]), HOOKS))
    passes, fails = 0, []
    for name, mutate, want in cases:
        d = bytearray(good)
        if mutate:
            mutate(d)
        changed = d != good
        res = [ok for _, ok, _ in fc.check(orig, bytes(d), chars)]
        bad = [i for i, r in enumerate(res) if not r]
        ok = len(res) == 5 and changed == bool(mutate) and bad == ([] if want is None else list(want) if isinstance(want, tuple) else [want])
        print("  [%s] %s -- failing checks: %s" % ("PASS" if ok else "MISS", name, bad))
        passes, fails = passes + ok, fails + ([] if ok else [name])

    # through the whole verifier: the changed colour must be reported by name
    src = (HERE / "verify_artifacts.py").read_text()
    line = f'ROM_OUT = ROOT / "build" / "{GAME}_cm.gba"'
    assert src.count(line) == 1
    with tempfile.TemporaryDirectory() as tmp:
        d = bytearray(good)
        flip(pal + 9)(d)
        (Path(tmp) / "t.gba").write_bytes(d)
        copy = HERE / f"_negtest_verify_front.{os.getpid()}.py"
        copy.write_text(src.replace(line, f"ROM_OUT = Path({str(Path(tmp) / 't.gba')!r})"))
        try:
            env = {k: v for k, v in os.environ.items() if k not in ("CM_EXPECT_CHECKS", "CM_EXPECT_CASES")}
            p = subprocess.run([sys.executable, str(copy)], capture_output=True, text=True, cwd=ROOT, env=env)
        finally:
            copy.unlink()
    ok = p.returncode != 0 and re.search(r"FAIL\]? .*front picture: picture and palette", p.stdout) and re.search(r"PASS\]? .*front picture: all", p.stdout)
    print("  [%s] verify_artifacts.py reports a changed colour by name" % ("PASS" if ok else "MISS"))
    passes, fails = passes + bool(ok), fails + ([] if ok else ["verify_artifacts"])
    total = passes + len(fails)
    print("RESULT: %d/%d %s" % (passes, total, "ALL PASS" if not fails else "-- MISSED: " + ", ".join(fails)))
    return 1 if fails else assert_cases(total, EXPECT_CASES, "front_pic_negative_test")


if __name__ == "__main__":
    sys.exit(main())
