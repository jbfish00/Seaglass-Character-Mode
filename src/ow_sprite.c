/*
 * ow_sprite.c — the player's walk/run sprite follows the character
 * (2026-10-03, ../game_plans/overworld_sprites.md).
 *
 * Linked on its own at OW_CODE_ADDR (tools/character_mode/seaglass_ow_player.py
 * has the measurements). Two entry points:
 *
 *   CM_GetObjectEventGraphicsInfo  GetObjectEventGraphicsInfo (0x0811059C)
 *       jumps here from an 8-byte entry trampoline. For one of the player's
 *       ids (OW_IDS: both genders x every state) with Character Mode on and a
 *       sprite for the character, it returns that character's graphics info for
 *       that state. Everything else goes to CM_OrigGetObjectEventGraphicsInfo,
 *       which replays the 8 overwritten bytes and resumes the original at +8.
 *       Since 2026-12-25 the bikes, surf, underwater, field move, fishing and
 *       watering ids are in the list too; before, those states stayed stock.
 *   CM_RefreshPlayerAvatar  ObjectEventSetGraphicsId(player, its current id),
 *       the game's own sprite swap (what mounting the bike uses), so the new
 *       look shows at once without a reload.
 *   CM_SweepThenRefresh  the activation script's callnative: the party sweep
 *       it always ran (CM_SweepPartyToPCNative, SWEEP_PARTY), then the
 *       refresh. Folding both into the one existing callnative keeps the entry
 *       script's length, which naming_open.ss pins. The debug off code
 *       (CMDBGOFF) doesn't refresh: the stock look returns at the next map load.
 */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;

#if !defined(OW_INFO_TABLE) || !defined(NUM_CHARACTERS) || !defined(GET_INFO_RESUME) \
    || !defined(SWEEP_PARTY) || !defined(OW_IDS)
#error "the injector passes OW_INFO_TABLE, OW_IDS, NUM_CHARACTERS, GET_INFO_RESUME and SWEEP_PARTY"
#endif

#define FLAG_CHARACTER_MODE 0x2B0
#define VAR_CM_CHAR         0x40E4

#define FlagGet       ((u8 (*)(u16)) 0x0810D35D)
#define GetVarPointer ((u16 *(*)(u16)) 0x0810D0C1)
#define ObjectEventSetGraphicsId ((void (*)(u8 *, u16)) 0x08110269)
#define OBJECT_EVENTS ((u8 *) 0x0200564C)                           /* gObjectEvents, stride 0x24 */
#define OBJECT_EVENT_SIZE 0x24
#define OBJECT_EVENT_COUNT 16
#define OBJECT_EVENT_GFX_ID 4                                       /* u16 graphicsId */
#define OBJ_ACTIVE    (1u << 0)
#define OBJ_IS_PLAYER (1u << 16)                                    /* in the u32 flags word at +0 */

/* The player's graphics ids, by state (2026-12-25): OW_IDS = {u16 graphics id, u16 state} pairs, 0xFFFF ends it; state 0 =
 * on foot, then the builder's STATES order (bike / ride, surf, underwater, field move, fishing, watering, ...).
 * OW_INFO_TABLE[state][character - 1] = that character's graphics info, 0 = the stock player's. */
#define OW_INFOS ((const void *const *) OW_INFO_TABLE)
#define IDS      ((const u16 *) OW_IDS)

const void *CM_OrigGetObjectEventGraphicsInfo(u16 graphicsId);

const void *CM_GetObjectEventGraphicsInfo(u16 graphicsId)
{
    const u16 *p;

    for (p = IDS; p[0] != 0xFFFF; p += 2)
    {
        if (p[0] != graphicsId)
            continue;
        if (FlagGet(FLAG_CHARACTER_MODE))
        {
            u16 id = *GetVarPointer(VAR_CM_CHAR);
            const void *info;
            if (id != 0 && id <= NUM_CHARACTERS && (info = OW_INFOS[p[1] * NUM_CHARACTERS + id - 1]) != 0)
                return info;
        }
        break;
    }
    return CM_OrigGetObjectEventGraphicsInfo(graphicsId);
}

/* The player's object is found by its isPlayer bit, not through
 * gPlayerAvatar.objectEventId: read from the activation script, that index
 * named the Pokemon follower (measured 2026-10-03, the follower's sprite was
 * the one re-set). */
void CM_RefreshPlayerAvatar(void)
{
    u32 i;

    for (i = 0; i < OBJECT_EVENT_COUNT; i++)
    {
        u8 *obj = OBJECT_EVENTS + i * OBJECT_EVENT_SIZE;
        u32 flags = *(u32 *) obj;
        if ((flags & (OBJ_ACTIVE | OBJ_IS_PLAYER)) == (OBJ_ACTIVE | OBJ_IS_PLAYER))
        {
            ObjectEventSetGraphicsId(obj, *(u16 *) (obj + OBJECT_EVENT_GFX_ID));
            return;
        }
    }
}

void CM_SweepThenRefresh(void)
{
    ((void (*)(void)) SWEEP_PARTY)();
    CM_RefreshPlayerAvatar();
}

/* The original's first 8 bytes, replayed (r2 = its literal 0xFF060000), then a
 * jump to the rest of it. r1 is free there: the original sets it before every
 * read. Its own `pop {pc}` returns to our caller. */
#define STR_(x) #x
#define STR(x) STR_(x)
__asm__(
    "    .syntax unified\n"
    "    .text\n"
    "    .align 2\n"
    "    .global CM_OrigGetObjectEventGraphicsInfo\n"
    "    .thumb_func\n"
    "CM_OrigGetObjectEventGraphicsInfo:\n"
    "    ldr r2, 1f\n"
    "    mov ip, r2\n"
    "    lsls r3, r0, #16\n"
    "    lsrs r0, r3, #16\n"
    "    ldr r1, 2f\n"
    "    bx r1\n"
    "    .align 2\n"
    "1:  .word 0xFF060000\n"
    "2:  .word " STR(GET_INFO_RESUME) "\n"
    "    .syntax divided\n");
