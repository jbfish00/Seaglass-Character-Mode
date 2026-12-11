#!/usr/bin/env python3
"""Write build/solo_layout.lua (Solo's function addresses, from build/solo_report.json) for the live Solo layers.
usage: solo_layout.py [suffix]   (a control build's report build/solo_report<suffix>.json -> build/solo_layout<suffix>.lua)"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUF = sys.argv[1] if len(sys.argv) > 1 else ""
rep = json.loads((ROOT / "build" / ("solo_report%s.json" % SUF)).read_text())
s = {k: int(v, 16) & ~1 for k, v in rep["syms"].items()}
lines = ["return {"] + ["  %s = 0x%08X," % (k, v) for k, v in sorted(s.items())] + ["}"]
(ROOT / "build" / ("solo_layout%s.lua" % SUF)).write_text("\n".join(lines) + "\n")
print("build/solo_layout%s.lua: %d symbols" % (SUF, len(s)))
