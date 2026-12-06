#!/usr/bin/env python3
"""Write build/solo_layout.lua (Solo's function addresses, from build/solo_report.json) for the live Solo layers."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
rep = json.loads((ROOT / "build" / "solo_report.json").read_text())
s = {k: int(v, 16) & ~1 for k, v in rep["syms"].items()}
lines = ["return {"] + ["  %s = 0x%08X," % (k, v) for k, v in sorted(s.items())] + ["}"]
(ROOT / "build" / "solo_layout.lua").write_text("\n".join(lines) + "\n")
print("build/solo_layout.lua: %d symbols" % len(s))
