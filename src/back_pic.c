/*
 * back_pic.c: the player's battle back sprite follows the character (2026-12-25). The same file in Seaglass and Lazarus;
 * tools/character_mode/trainer_pics.py has the measurements, builds the longer tables and patches the callers.
 *
 * Lazarus   CM_GetPlayerTrainerPicId replaces GetPlayerTrainerPicIdByOutfitGenderType (0x0818E7F8), which every player
 *           picture goes through: back = draw, throw, Safari; front = trainer card, Hall of Fame, ... (left stock here).
 * Seaglass  CM_PlayerBackPicId is PlayerGetTrainerBackPicId's entry (0x0805FDA8). The intro throw and the Safari Zone's
 *           draw read the gender themselves; CM_IntroTrainerBallThrow / CM_SafariDrawTrainerPic replace them in the
 *           controller tables and do the same work with the character's row.
 *
 * Character Mode off, a character without art, and link battles: the stock picture.
 */
typedef unsigned char u8;
typedef unsigned short u16;
typedef unsigned int u32;

#if !defined(BACK_IDS) || !defined(BACKS) || !defined(NUM_CHARACTERS)
#error "trainer_pics.py passes BACK_IDS, BACKS and NUM_CHARACTERS"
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

static u32 CharacterBackPic(void)
{
    u32 id;

    if ((gBattleTypeFlags & BATTLE_TYPE_LINK) || !FlagGet(FLAG_CHARACTER_MODE))
        return NONE;
    id = *GetVarPointer(VAR_CM_CHAR);
    if (id == 0 || id > NUM_CHARACTERS)
        return NONE;
    return ((const u16 *) BACK_IDS)[id - 1];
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
    return *(const u16 *) (0x085E4BEC + 0x4C * outfit + 0x14 + 4 * gender + 2 * type);
}
#else
#define GENDER            (*(*(const u8 *const *) 0x030051BC + 8))                    /* gSaveBlock2Ptr->playerGender */
#define StartThrow        ((void (*)(u32, u32, const void *, u32, void *)) 0x080679E1)
#define DrawTrainerPic    ((void (*)(u32, u32, u32, u32, u32, u32)) 0x08066BC9)
#define THROW_PALETTE_TAG 0xD6F8
#define THROW_CALLBACK    ((void *) 0x0805E855)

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
