#!/usr/bin/env python3
"""Build a TEST-ONLY ROM for the live Solo gift layer (2026-12-05; ruling 9: gifts go straight to the PC).

The mart clipboard's BG-event pointer (file 0x123ACC, normally the Character Mode entry script) is repointed at a test
script that runs the hack's own native give idiom, `callnative <give>; .hword 0x0600, 187 (Hoppip), 5, 0, 0`, then
`releaseall; end`. <give> is read off a REAL native-give site of the built ROM (the first of the 49, solo_report.json), so
the layer drives exactly the word the game's own gift scripts call; in the shipping ROM that is CM_SoloGiveNative.

usage: python3 -I tools/tests/build_solo_gift_testrom.py [--control]
--control builds from build/seaglass_cm_nosolo.gba instead (the site holds CM's gate there): the "to the PC" layer must
FAIL on it. Never distributed.
"""
import json, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BG_PTR_OFF = 0x123ACC               # the clipboard BG event's script pointer
TEST_SCRIPT_ADDR = 0x08F4B800       # free (0xFF) space after Solo's pre-script, inside its reserved region
HOPPIP = 187


def main():
    control = "--control" in sys.argv
    rep = json.loads((ROOT / "build" / "solo_report.json").read_text())
    src = ROOT / "build" / ("seaglass_cm_nosolo.gba" if control else "seaglass_cm.gba")
    d = bytearray(src.read_bytes())
    site = int(rep["native_sites"][0], 16) - 0x08000000
    assert d[site - 1] == 0x23, "the first native-give site is not a callnative"
    give = struct.unpack_from("<I", d, site)[0]
    want = int(rep["shim"]["native"], 16) if control else int(rep["syms"]["CM_SoloGiveNative"], 16)
    assert give == want, "native-give site holds %#x, want %#x" % (give, want)
    script = (bytes([0x23]) + struct.pack("<I", give) + struct.pack("<HHHHH", 0x0600, HOPPIP, 5, 0, 0)
              + bytes([0x6B, 0x02]))                      # releaseall; end
    off = TEST_SCRIPT_ADDR - 0x08000000
    assert all(b == 0xFF for b in d[off:off + len(script) + 8]), "test-script space not clear"
    d[off:off + len(script)] = script
    cur = struct.unpack_from("<I", d, BG_PTR_OFF)[0]
    assert 0x08EE0000 <= cur < 0x08EF0000, "BG event pointer %#x is not the CM entry script" % cur
    struct.pack_into("<I", d, BG_PTR_OFF, TEST_SCRIPT_ADDR)
    out = ROOT / "build" / ("seaglass_cm_sologift_ctl.gba" if control else "seaglass_cm_sologift.gba")
    out.write_bytes(bytes(d))
    print("test ROM:", out.name, "give %#x" % give, "(control: CM's gate, no Solo)" if control else "")


if __name__ == "__main__":
    main()
