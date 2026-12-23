#!/usr/bin/env python3
"""Build TEST-ONLY ROMs for the live Solo gifts layers (2026-12-11; user ruling 2026-12-08: the Daycare egg and an
in-game trade's received Pokemon go to the PC in Solo, like every other gift). Ported from Lazarus's
build_solo_gifts2_testrom.py.

The mart clipboard's BG-event pointer (file 0x123ACC, as build_solo_gift_testrom.py does) is repointed at a test entry:
  egg:   `special 0xBB; releaseall; end`: the special table word the Daycare man's script uses, i.e. CM_SoloGiveEgg
         in the shipping ROM (the hack's own GiveEggFromDaycare 0x080F5121 in a control);
  trade: `setvar 0x8005, 1; callnative <fn>; releaseall; end`, <fn> read off the Solo stub that the first in-game trade
         wrapper's resume word points at (= CM_SoloTradeToPC), so the layer drives the function the wrappers run.

usage: python3 -I tools/tests/build_solo_gifts2_testrom.py <egg|trade> <src rom name in build/> <out rom name>
Never distributed.
"""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import inject_character_mode as inj  # noqa: E402

BG_PTR_OFF = 0x123ACC               # the clipboard BG event's script pointer
TEST_SCRIPT_ADDR = 0x08F57900       # beside build_solo_gift_testrom.py's 0x08F57800, inside Solo's reserved region


def main():
    mode, src, out = sys.argv[1:4]
    rep = json.loads((ROOT / "build" / "solo_report.json").read_text())
    d = bytearray((ROOT / "build" / src).read_bytes())
    u32 = lambda a: struct.unpack_from("<I", d, a - 0x08000000)[0]
    if mode == "egg":
        script = bytes([0x25]) + struct.pack("<H", 0xBB)
        print("special 0xBB word:", hex(u32(0x08000000 + inj.SOLO_SPECIAL_EGG_OFF)))
    else:
        word = int(rep["trade_words"][0][0], 16)
        stub = u32(word)
        assert d[stub - 0x08000000] == 0x23, "the first trade wrapper's resume word does not point at a callnative stub"
        fn = u32(stub + 1)
        print("trade wrapper word %#x -> stub %#x -> %#x" % (word, stub, fn))
        script = bytes([0x16]) + struct.pack("<HH", 0x8005, 1) + bytes([0x23]) + struct.pack("<I", fn)
    script += bytes([0x6B, 0x02])                    # releaseall; end
    off = TEST_SCRIPT_ADDR - 0x08000000
    assert all(b == 0xFF for b in d[off:off + len(script) + 8]), "test-script space not clear"
    d[off:off + len(script)] = script
    cur = struct.unpack_from("<I", d, BG_PTR_OFF)[0]
    assert 0x08EE0000 <= cur < 0x08EF0000, "BG event pointer %#x is not the CM entry script" % cur
    struct.pack_into("<I", d, BG_PTR_OFF, TEST_SCRIPT_ADDR)
    (ROOT / "build" / out).write_bytes(bytes(d))
    print("test ROM:", out)


if __name__ == "__main__":
    main()
