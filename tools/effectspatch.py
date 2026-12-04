"""Legacy move-effects tier (user ruling 2026-11-30) for the pokeemerald-expansion binaries (Spirits, Dreamstone, Lazarus,
Seaglass). One file in 4 repos (expansion-kit/tools, Lazarus + Seaglass tools): keep identical.

rows (tools/character_mode/legacy_effects.json, from game_plans/legacy_balance_2026-11-26/move_effects_exp.py): per move
{hack_move_id, move, power, effect_from, effect_to, n_from, n_to, array_from, array_to} in the MoveInfo record:
effect u16 at +8, power = 9 bits at bit 7 of the u16 at +10, numAdditionalEffects = 2 bits at geom neff (byte, bit),
additionalEffects pointer at geom effptr, entries of 4 bytes.
apply(): every row is checked first (power, effect, count, the array it points at); nothing is written if any row fails.
A changed array goes through movepatch's pool (an identical array some move already points at, else the effect-array block).
verify(): the built record reads the row's `to` (the array reads array_to through its pointer)."""
import struct

GBA = 0x08000000


def _rec(rom, t, S, i, g):
    r = t + S * i
    nb, nbit = g["neff"]
    p = struct.unpack_from("<I", rom, r + g["effptr"])[0]
    n = (struct.unpack_from("<I", rom, r + nb)[0] >> nbit) & 3
    arr = bytes(rom[p - GBA:p - GBA + 4 * n]) if n and GBA <= p < GBA + len(rom) else b""
    return dict(r=r, effect=struct.unpack_from("<H", rom, r + 8)[0], power=(struct.unpack_from("<H", rom, r + 10)[0] >> 7) & 0x1FF,
                n=n, arr=arr, ptr=p)


def problems(rom, table_off, rows, g, want="from"):
    S = g["stride"]
    bad = []
    for x in rows:
        c = _rec(rom, table_off, S, x["hack_move_id"], g)
        if c["power"] != x["power"]:
            bad.append("%s #%d: power %d, row says %d (wrong table?)" % (x["move"], x["hack_move_id"], c["power"], x["power"]))
        elif want == "from" and c["ptr"] != x["ptr_from"]:
            bad.append("%s #%d: array pointer %#x, row says %#x" % (x["move"], x["hack_move_id"], c["ptr"], x["ptr_from"]))
        elif (c["effect"], c["n"], c["arr"].hex()) != (x["effect_" + want], x["n_" + want], x["array_" + want]):
            bad.append("%s #%d: effect %d n %d array %s, row %s is effect %d n %d array %s" % (
                x["move"], x["hack_move_id"], c["effect"], c["n"], c["arr"].hex(), want, x["effect_" + want], x["n_" + want], x["array_" + want]))
    return bad


def apply(rom, table_off, rows, g, arrays):
    """arrays(bytes) -> GBA pointer (movepatch._array_pool's lookup)"""
    bad = problems(rom, table_off, rows, g, "from")
    assert not bad, "legacy effects: " + "; ".join(bad)
    S = g["stride"]
    nb, nbit = g["neff"]
    for x in rows:
        r = table_off + S * x["hack_move_id"]
        struct.pack_into("<H", rom, r + 8, x["effect_to"])
        w = struct.unpack_from("<I", rom, r + nb)[0]
        struct.pack_into("<I", rom, r + nb, (w & ~(3 << nbit) & 0xFFFFFFFF) | (x["n_to"] << nbit))
        if x["array_to"] != x["array_from"]:
            struct.pack_into("<I", rom, r + g["effptr"], arrays(bytes.fromhex(x["array_to"])))
    assert not problems(rom, table_off, rows, g, "to"), "legacy effects: read-back differs"
    return dict(rows=len(rows))


def touched(table_off, rows, g):
    """file offsets of every record byte the tier may change: effect u16, the 4 bytes holding the count, the pointer"""
    S = g["stride"]
    nb = g["neff"][0]
    out = set()
    for x in rows:
        r = table_off + S * x["hack_move_id"]
        out |= {r + 8, r + 9} | set(range(r + nb, r + nb + 4)) | set(range(r + g["effptr"], r + g["effptr"] + 4))
    return out


def mask(rom, table_off, rows, g):
    """(copy of rom with every row put back to its `from` state: effect id, count, array pointer; problems list of rows that
    did not read their `to`). Lets the other move-table checkers keep their untouched-byte checks."""
    bad = problems(rom, table_off, rows, g, "to")
    b = bytearray(rom)
    S = g["stride"]
    nb, nbit = g["neff"]
    for x in rows:
        r = table_off + S * x["hack_move_id"]
        struct.pack_into("<H", b, r + 8, x["effect_from"])
        w = struct.unpack_from("<I", b, r + nb)[0]
        struct.pack_into("<I", b, r + nb, (w & ~(3 << nbit) & 0xFFFFFFFF) | (x["n_from"] << nbit))
        struct.pack_into("<I", b, r + g["effptr"], x["ptr_from"])
    return b, bad


def pool(rom, table_off, g, n_moves=800):
    """movepatch's array pool over the part of g['alloc'] that is still blank (the best-version pass may already have put
    arrays at the block's start); an identical array some move already points at is reused."""
    import movepatch
    s, cap = g["alloc"]
    o = s - GBA
    used = max((i for i in range(o, o + cap) if rom[i] != 0xFF), default=o - 1)
    start = ((used + 1 + 3) & ~3) + GBA
    return movepatch._array_pool(rom, table_off, n_moves, dict(g, alloc=(start, s + cap - start)))
