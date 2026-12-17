#!/usr/bin/env python3
"""Behaviour round 3 generator (Seaglass, 2026-12-11): Disable 4-7, Encore 4-8, Taunt 3-5 (stubs in beh3_stubs.s, placed in
dead HandleMoveInputUnused) and Flail / Reversal Gen IV bands. Assembles the stubs, pins every site's bytes in the BASE rom,
and compares the result with the "round": 3 edits in tools/character_mode/behaviour_cards.json (exit 1 on a difference);
--write replaces them. Sites: game_plans/session_79_2026-12-09/E_expansion.md (2026-12-11 notes).
  python3 tools/character_mode/round3/make_beh3.py [--write]"""
import json, struct, subprocess, sys, tempfile
from pathlib import Path
GBA = 0x08000000
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARDS = ROOT / "tools" / "character_mode" / "behaviour_cards.json"
rom = (ROOT / "rom" / "seaglass v3.0.gba").read_bytes()
STUB = 0x0805DE18; STUB_MAX = 500; RANDOM32 = 0x081D931C


def bl(src, dst):
    off = (dst - (src + 4)) >> 1
    assert -(1 << 21) <= off < (1 << 21)
    return struct.pack("<HH", 0xF000 | ((off >> 11) & 0x7FF), 0xF800 | (off & 0x7FF))


def bn(src, dst):
    off = (dst - (src + 4)) >> 1
    assert -1024 <= off < 1024
    return struct.pack("<H", 0xE000 | (off & 0x7FF))


with tempfile.TemporaryDirectory() as td:
    subprocess.run(["arm-none-eabi-as", "-mcpu=arm7tdmi", "-o", td + "/s.o", str(HERE / "beh3_stubs.s")], check=True)
    subprocess.run(["arm-none-eabi-objcopy", "-O", "binary", "-j", ".text", td + "/s.o", td + "/s.bin"], check=True)
    raw = bytearray(Path(td + "/s.bin").read_bytes())
    nm = subprocess.run(["arm-none-eabi-nm", td + "/s.o"], check=True, capture_output=True, text=True).stdout
STUBS = {l.split()[2].replace("_stub", ""): int(l.split()[0], 16) for l in nm.splitlines() if l.endswith("_stub")}
assert set(STUBS) == {"disable", "encore", "taunt"} and len(raw) <= STUB_MAX, (STUBS, len(raw))
for k, o in STUBS.items():
    assert raw[o + 2:o + 6] == bytes.fromhex("fff7feff"), (k, raw[o + 2:o + 6].hex())
    raw[o + 2:o + 6] = bl(STUB + o + 2, RANDOM32)
edits = []


def ed(card, kind, addr, to, why):
    a = addr - GBA; frm = rom[a:a + len(to)]
    assert frm != to, (card, hex(addr))
    edits.append(dict(card=card, kind=kind, addr="0x%08x" % addr, **{"from": frm.hex()}, to=to.hex(), why=why, round=3))


def expect(addr, hexs):
    got = rom[addr - GBA:addr - GBA + len(bytes.fromhex(hexs))].hex()
    assert got == hexs, "pin %#x: rom %s want %s" % (addr, got, hexs)


expect(0x080A2B5A, "04200243")                 # Disable: movs r0,#4; orrs r2,r0 (-> strb r2,[r3,#17])
expect(0x080A2C6C, "5b420333")                 # Encore: negs r3,r3; adds r3,#3
expect(0x080A2CC2, "0323d4e7")                 # Encore fallback: movs r3,#3; b merge
expect(0x080A4AD0, "49410331")                 # Taunt: adcs r1,r1; adds r1,#3
expect(0x080A4B20, "0421d7e7")                 # Taunt fallback: movs r1,#4; b merge
expect(0x080CB1B4, "3022")                     # Flail: GetScaledHPFraction(.., 48)
for a, v in [(0x080CB1BE, 1), (0x080CB1C4, 4), (0x080CB1CA, 9), (0x080CB1D0, 16), (0x080CB1D6, 32), (0x080CB1DE, 48)]:
    expect(a, "%02x28" % v)
ed("Disable 4-7 (Gen IV)", "blob", STUB, bytes(raw), "Random-turn stubs for Disable / Encore / Taunt in dead HandleMoveInputUnused")
ed("Disable 4-7 (Gen IV)", "hook", 0x080A2B5A, bl(0x080A2B5A, STUB + STUBS["disable"]), "fixed 4 -> 4 + Random() & 3")
ed("Encore 4-8 (Gen IV)", "hook", 0x080A2C6C, bl(0x080A2C6C, STUB + STUBS["encore"]), "3 (+1 if target moves later) -> 4 + Random() % 5")
ed("Encore 4-8 (Gen IV)", "inplace", 0x080A2CC2, bn(0x080A2CC2, 0x080A2C6C), "no-target fallback 3 -> the same stub")
ed("Taunt 3-5 (Gen IV)", "hook", 0x080A4AD0, bl(0x080A4AD0, STUB + STUBS["taunt"]), "3 (+1 if target moves later) -> 3 + Random() % 3")
ed("Taunt 3-5 (Gen IV)", "inplace", 0x080A4B20, bn(0x080A4B20, 0x080A4AD0), "fallback 4 -> the same stub")
ed("Flail / Reversal Gen IV bands", "imm", 0x080CB1B4, bytes.fromhex("4022"), "HP scale 48 -> 64")
for a, v in [(0x080CB1C4, 5), (0x080CB1CA, 12), (0x080CB1D0, 21), (0x080CB1D6, 42), (0x080CB1DE, 64)]:
    ed("Flail / Reversal Gen IV bands", "imm", a, bytes([v, 0x28]), "band edge in 64ths (Gen IV 1/5/12/21/42/64)")
print(len(edits), "edits;", sum(len(bytes.fromhex(e["to"])) for e in edits), "bytes")
cards = json.loads(CARDS.read_text())
old = [e for e in cards["edits"] if e.get("round") == 3]
if "--write" in sys.argv:
    cards["edits"] = [e for e in cards["edits"] if e.get("round") != 3] + edits
    CARDS.write_text(json.dumps(cards, indent=1) + "\n")
    print("wrote", CARDS)
elif old != edits:
    print("FAIL: behaviour_cards.json round 3 differs from the generator (run with --write)")
    sys.exit(1)
else:
    print("PASS: behaviour_cards.json round 3 == the generator")
