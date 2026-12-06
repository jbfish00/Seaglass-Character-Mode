#!/usr/bin/env python3
"""Seaglass species db (Solo Mode, 2026-12-05) in expansion-kit's species_db.json format.

gSpeciesInfo 0x088F0780, 208-byte records, 1525 slots (pokeemerald-expansion 1.9.2; tools/legacy.py's geometry):
speciesName +44, the hack's dex number u16 +58 (NOT the national number: this hack numbers its own dex, Pikachu 26,
Mewtwo 184, Treecko 283; emit_solo_tables.py takes national numbers from species NAMES), evolutions pointer +152 ->
{u16 method, u16 param, u16 targetSpecies, u16 pad}, 8 B each, ended by method 0xFFFF or 0. Checked on this ROM 2026-12-05:
Bulbasaur's list is {4, 16, 2} (level 16 -> Ivysaur), names read Bulbasaur / Charizard / Pikachu at ids 1 / 6 / 25.
usage: python3 -I tools/character_mode/emit_species_db.py [ROM] [OUT]
"""
import json
import struct
import sys

ROM = sys.argv[1] if len(sys.argv) > 1 else "rom/seaglass v3.0.gba"
OUT = sys.argv[2] if len(sys.argv) > 2 else "tools/character_mode/data/species_db.json"
BASE, STRIDE, N = 0x088F0780, 208, 1525
NAME, NAT, EVOS, EVO_ENTRY = 44, 58, 152, 8
CH = {0x00: " ", 0xAB: "!", 0xAC: "?", 0xAD: ".", 0xAE: "-", 0xB0: "…", 0xB4: "'", 0xB5: "♂", 0xB6: "♀", 0xB8: ",",
      0xBA: "/", 0x1B: "é", 0xF0: ":"}


def dec(b):
    out = []
    for c in b:
        if c == 0xFF:
            break
        if 0xBB <= c <= 0xD4:
            out.append(chr(65 + c - 0xBB))
        elif 0xD5 <= c <= 0xEE:
            out.append(chr(97 + c - 0xD5))
        elif 0xA1 <= c <= 0xAA:
            out.append(chr(48 + c - 0xA1))
        else:
            out.append(CH.get(c, "?"))
    return "".join(out)


def main():
    r = open(ROM, "rb").read()
    o = lambda a: a - 0x08000000
    rec = lambda i: r[o(BASE) + i * STRIDE:o(BASE) + (i + 1) * STRIDE]
    assert dec(rec(25)[NAME:NAME + 12]) == "Pikachu" and dec(rec(1)[NAME:NAME + 12]) == "Bulbasaur", "layout check"
    sp = []
    for i in range(N):
        e = rec(i)
        name = dec(e[NAME:NAME + 13])
        regional = struct.unpack_from("<H", e, NAT)[0]
        ptr = struct.unpack_from("<I", e, EVOS)[0]
        evos = []
        if 0x08000000 <= ptr < 0x0A000000:
            for k in range(10):
                m, p, t = struct.unpack_from("<HHH", r, o(ptr) + EVO_ENTRY * k)
                if m in (0, 0xFFFF):
                    break
                if 0 < t < N:
                    evos.append(dict(method=m, param=p, target=t))
        # a named, numbered slot is in the game; natdex here = the hack's regional number (nonzero = present)
        sp.append(dict(id=i, name=name, natdex=regional if name and not name.startswith("?") and name.strip() else 0,
                       evos=evos))
    assert [e["target"] for e in sp[1]["evos"]] == [2], sp[1]["evos"]
    json.dump(dict(rom=ROM, layout=dict(table=hex(BASE), stride=STRIDE, name_off=NAME, regional_dex_off=NAT,
                                        evolutions_off=EVOS, evo_entry_stride=EVO_ENTRY), species=sp),
              open(OUT, "w"), indent=0)
    print("species", len(sp), "named with a number", sum(1 for s in sp if s["natdex"]))


if __name__ == "__main__":
    main()
