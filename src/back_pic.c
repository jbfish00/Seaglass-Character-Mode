/*
 * back_pic.c: the player's battle back sprite (2026-12-25) and front picture (2026-12-26) follow the character. The same file in
 * Seaglass and Lazarus;
 * tools/character_mode/trainer_pics.py has the measurements, builds the longer tables and patches the callers.
 *
 * Lazarus   CM_GetPlayerTrainerPicId replaces GetPlayerTrainerPicIdByOutfitGenderType (0x0818E7F8), which nearly every
 *           player picture goes through: back = draw, throw, Safari; front = trainer card, Hall of Fame, Continue screen...
 * Seaglass  CM_PlayerBackPicId is PlayerGetTrainerBackPicId's entry (0x0805FDA8). The intro throw and the Safari Zone's
 *           draw read the gender themselves; CM_IntroTrainerBallThrow / CM_SafariDrawTrainerPic replace them in the
 *           controller tables and do the same work with the character's row.
 *
 * Front pictures: only the call sites in OWN_CALLS (compared by return address) and the player's own trainer card follow the
 * character. The same engine functions also serve link partners, the new-game intro and the outfit menu; those stay stock.
 *
 * Character Mode off, a character without art, and link battles: the stock picture.
 */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;

#if !defined(BACK_IDS) || !defined(BACKS) || !defined(NUM_CHARACTERS) || !defined(FRONT_IDS) || !defined(OWN_CALLS)
#error "trainer_pics.py passes the table addresses and NUM_CHARACTERS"
#endif

#define FLAG_CHARACTER_MODE 0x2B0
#define BATTLE_TYPE_LINK    (1u << 1)
#define NONE                0xFFFF

#ifdef GAME_LAZARUS
#define VAR_CM_CHAR   0x40E0
#define FlagGet       ((u8 (*)(u16)) 0x081148A1)
#define GetVarPointer ((u16 *(*)(u16)) 0x08114601)
#else
#define VAR_CM_CHAR   0x40E4
#define FlagGet       ((u8 (*)(u16)) 0x0810D35D)
#define GetVarPointer ((u16 *(*)(u16)) 0x0810D0C1)
#endif
#define gBattleTypeFlags (*(volatile u32 *) 0x020002C0)

static u32 CharacterPic(const u16 *ids)
{
    u32 id;

    if (!FlagGet(FLAG_CHARACTER_MODE))
        return NONE;
    id = *GetVarPointer(VAR_CM_CHAR);
    if (id == 0 || id > NUM_CHARACTERS)
        return NONE;
    return ids[id - 1];
}

static u32 CharacterBackPic(void)
{
    return (gBattleTypeFlags & BATTLE_TYPE_LINK) ? NONE : CharacterPic((const u16 *) BACK_IDS);
}

static u32 FrontPic(u32 stock)
{
    u32 id = CharacterPic((const u16 *) FRONT_IDS);
    return id != NONE ? id : stock;
}

static u32 IsOwnPicture(u32 lr)
{
    const u32 *call = (const u32 *) OWN_CALLS;

    lr &= ~1u;
    if (lr == CARD_CALL)
        return *(const volatile u8 *) LINK_PLAYERS_RECEIVED == 0;      /* a link partner's card uses the same code */
    for (; *call; call++)
        if (*call == lr)
            return 1;
    return 0;
}

#define LR ((u32) __builtin_return_address(0))

/* PlayerGenderToFrontTrainerPicId: 71 / 72 */
u32 CM_FrontPicByGender(u32 gender)
{
    u32 stock = (gender & 0xFF) ? 72 : 71;
    return IsOwnPicture(LR) ? FrontPic(stock) : stock;
}

#ifdef GAME_LAZARUS
/* gOutfits[outfit] is 0x4C bytes, the pictures are u16 [gender][front, back] at +0x14; row 0 (no outfit) is the fallback. */
u32 CM_GetPlayerTrainerPicId(u32 outfit, u32 gender, u32 type)
{
    if (type == 1)
    {
        u32 id = CharacterBackPic();
        if (id != NONE)
            return id;
    }
    if (outfit > 15)
        outfit = 0;
    outfit = *(const u16 *) (0x085E4BEC + 0x4C * outfit + 0x14 + 4 * gender + 2 * type);
    return type == 0 && IsOwnPicture(LR) ? FrontPic(outfit) : outfit;
}

/* the player's half of the Elite Four / Champion transition */
u32 CM_MugshotPic(void)
{
    const u8 *save = *(const u8 *const *) 0x03003668;                                     /* gSaveBlock2Ptr */
    return FrontPic(*(const u8 *) (0x085E4BEC + 0x4C * (save[0x16] & 15) + 0x14 + 4 * save[8]));
}
#else
#define GENDER            (*(*(const u8 *const *) 0x030051BC + 8))                    /* gSaveBlock2Ptr->playerGender */
#define StartThrow        ((void (*)(u32, u32, const void *, u32, void *)) 0x080679E1)
#define DrawTrainerPic    ((void (*)(u32, u32, u32, u32, u32, u32)) 0x08066BC9)
#define THROW_PALETTE_TAG 0xD6F8
#define THROW_CALLBACK    ((void *) 0x0805E855)

#define gFacilityClassToPicIndex ((const u8 *) 0x088C8370)

/* PlayerGenderToFrontTrainerPicId_Debug(gender, getClass): only the Hall of Fame calls it */
u32 CM_HallOfFamePic(u32 gender, u32 getClass)
{
    gender &= 0xFF;
    return (getClass & 0xFF) == 1 ? FrontPic(gFacilityClassToPicIndex[gender ? 63 : 60]) : gender;
}

/* FacilityClassToPicIndex: the trainer card and the new-game intro */
u32 CM_FacilityClassPic(u32 class)
{
    u32 stock = gFacilityClassToPicIndex[class & 0xFFFF];
    return IsOwnPicture(LR) ? FrontPic(stock) : stock;
}

u32 CM_OrigPlayerBackPicId(void);

u32 CM_PlayerBackPicId(void)
{
    u32 id = CharacterBackPic();
    return id != NONE ? id : CM_OrigPlayerBackPicId();
}

/* the 8 replaced bytes, then on at +8 (its bmi reads the flags of the last lsls) */
__asm__(".thumb\n.syntax unified\n.align 2\n.global CM_OrigPlayerBackPicId\n.thumb_func\nCM_OrigPlayerBackPicId:\n"
        " ldr r3, 1f\n ldr r3, [r3]\n push {lr}\n ldr r0, 2f\n lsls r3, r3, #30\n bx r0\n .align 2\n1: .word 0x020002C0\n2: .word 0x0805FDB1\n");

static u32 BackPic(void)
{
    u32 id = CharacterBackPic();
    return id != NONE ? id : GENDER;
}

void CM_IntroTrainerBallThrow(u32 battler)
{
    StartThrow(battler, THROW_PALETTE_TAG, *(const void *const *) (BACKS + 24 * BackPic() + 12), 31, THROW_CALLBACK);
}

void CM_SafariDrawTrainerPic(u32 battler)
{
    u32 id = BackPic();
    DrawTrainerPic(battler, id, 0, 80, (28 - *(const u8 *) (BACKS + 24 * id)) * 4, 30);
}
#endif
