#!/usr/bin/env python3
"""Negative test for the battle back sprite's static checks (back_checks.py, run by verify_artifacts.py). 2026-12-25.
The same file in Seaglass and Lazarus. Each case breaks a COPY of the built ROM in one way; exactly the named check must fail
(a reader left on the old table takes the art check with it: there is no longer one table to read).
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
import back_checks as bc  # noqa: E402
import trainer_pics as tp  # noqa: E402
from cm_tally import assert_cases  # noqa: E402

EXPECT_CASES = 11
GAME, BASE = ("seaglass", "seaglass v3.0.gba") if bc.SEA else ("lazarus", "lazarus-v2.gba")
READERS, HOOKS, IDS, ART = range(4)         # the order back_checks.check reports in


def main():
    orig = (ROOT / "rom" / BASE).read_bytes()
    good = (ROOT / "build" / f"{GAME}_cm.gba").read_bytes()
    orig = orig + b"\xFF" * (len(good) - len(orig))
    chars = json.loads((ROOT / "tools/character_mode/characters_manifest.json").read_text())["characters"]
    with tempfile.TemporaryDirectory() as tmp:
        info = tp.plan(orig, chars, Path(tmp))[2]
    c = tp.cfg()
    R = lambda a: a - bc.ROM
    order = [x["character"] for x in chars if not x.get("hidden") and x["character"] not in bc.NATIVES]
    row = info["backs"] + bc.ROW * (bc.N + order.index("Misty"))
    trow = info["templates"] + bc.ROW * (bc.N + order.index("Misty"))
    gfx, pal = struct.unpack_from("<I", good, R(row) + 4)[0], struct.unpack_from("<I", good, R(row) + 12)[0]
    misty = next(i for i, x in enumerate(chars) if x["character"] == "Misty")

    def put(a, b):
        return lambda d: d.__setitem__(slice(R(a), R(a) + len(b)), b)

    def flip(a):
        return lambda d: d.__setitem__(R(a), d[R(a)] ^ 0x11)
    entry, first8, _ = c["entry"]
    cases = [("control -- the real build", None, None),
             ("the entry hook reverted", put(entry, first8), HOOKS),
             ("one reader left on the game's own table", put(c["backs_refs"][3], struct.pack("<I", c["backs"])), (READERS, ART)),
             ("one of the game's own rows changed", flip(info["backs"] + bc.ROW + 4), READERS),
             ("a pixel of Misty's fourth pose changed", flip(gfx + 0x800 * 3 + 900), ART),
             ("a colour of Misty's palette changed", flip(pal + 9), ART),
             ("Misty's frame list pointer changed", flip(trow + 12), ART),
             ("Misty's picture id is her neighbour's", put(info["ids"] + 2 * misty, struct.pack("<H", 9999)), IDS),
             ("control again -- nothing left behind", None, None)]
    if c["pointers"]:
        a, old, _ = c["pointers"][0]
        cases.insert(2, ("the throw handler's table entry put back", put(a, struct.pack("<I", old)), HOOKS))
    else:
        cases.insert(2, ("the hook aimed two bytes further", flip(entry + 4), HOOKS))
    passes, fails = 0, []
    for name, mutate, want in cases:
        d = bytearray(good)
        if mutate:
            mutate(d)
        changed = d != good
        res = [ok for _, ok, _ in bc.check(orig, bytes(d), chars)]
        ok = len(res) == 4 and changed == bool(mutate) and [i for i, r in enumerate(res) if not r] == ([] if want is None else list(want) if isinstance(want, tuple) else [want])
        print("  [%s] %s -- failing checks: %s" % ("PASS" if ok else "MISS", name, [i for i, r in enumerate(res) if not r]))
        passes, fails = passes + ok, fails + ([] if ok else [name])

    # through the whole verifier: the pixel must be reported by name
    src = (HERE / "verify_artifacts.py").read_text()
    line = f'ROM_OUT = ROOT / "build" / "{GAME}_cm.gba"'
    assert src.count(line) == 1
    with tempfile.TemporaryDirectory() as tmp:
        d = bytearray(good)
        flip(gfx + 700)(d)
        (Path(tmp) / "t.gba").write_bytes(d)
        copy = HERE / f"_negtest_verify_back.{os.getpid()}.py"
        copy.write_text(src.replace(line, f"ROM_OUT = Path({str(Path(tmp) / 't.gba')!r})"))
        try:
            env = {k: v for k, v in os.environ.items() if k not in ("CM_EXPECT_CHECKS", "CM_EXPECT_CASES")}
            p = subprocess.run([sys.executable, str(copy)], capture_output=True, text=True, cwd=ROOT, env=env)
        finally:
            copy.unlink()
    ok = p.returncode != 0 and re.search(r"FAIL\]? .*battle back: the five poses", p.stdout) and re.search(r"PASS\]? .*battle back: all", p.stdout)
    print("  [%s] verify_artifacts.py reports a changed pixel by name" % ("PASS" if ok else "MISS"))
    passes, fails = passes + bool(ok), fails + ([] if ok else ["verify_artifacts"])
    total = passes + len(fails)
    print("RESULT: %d/%d %s" % (passes, total, "ALL PASS" if not fails else "-- MISSED: " + ", ".join(fails)))
    return 1 if fails else assert_cases(total, EXPECT_CASES, "back_pic_negative_test")


if __name__ == "__main__":
    sys.exit(main())
