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
typedef volatile unsigned short vu16;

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

/* ---- 2026-12-26: the end credits and the Frontier Pass's map. Both draw the hero from pictures of their own; the sprite's callback
 * is replaced (a data pointer), puts the character's map picture into the sprite's video memory once, then does the old one's work. */
struct Img { const u16 *data; u32 size; };                              /* bit 16 of size: all frames follow the first one */
struct OwPal { const u16 *data; u16 tag, pad; };
#define GetInfo           ((const u16 *(*)(u32)) 0x0811059D)            /* GetObjectEventGraphicsInfo, with ow_sprite.c's detour */
#define OwPals            (*(const struct OwPal *const *) 0x0810F038)   /* the present sObjectEventSpritePalettes */
#define TileStart         ((u32 (*)(u32)) 0x080055C9)
#define PaletteSlot       ((u32 (*)(u32)) 0x080057BD)
#define LoadPalette       ((void (*)(const u16 *, u32, u32)) 0x0817BD55)
#define Unfaded           ((const u16 *) 0x02018C90)
#define OBJ_VRAM          0x06010000
#define TAG_BICYCLE       1001
#define TAG_CREDITS_HERO  1002
#define TAG_PASS_HEAD     4

static const u16 *InfoPalette(const u16 *info)
{
    const struct OwPal *p = OwPals;
    while (p->tag != info[1])
        p++;
    return p->data;
}

static const u16 *Frame(const u16 *info, u32 k)
{
    const struct Img *im = *(const struct Img *const *) (info + 14);
    return (im->size >> 16) & 1 ? im->data + k * ((im->size & 0xFFFF) / 2) : im[k].data;
}

/* the character's info for one of the hero's graphics ids, 0 without one or when the sprite's palette is already theirs */
static const u16 *NewLook(u32 gfxId, u32 slot)
{
    const u16 *info, *pal;
    u32 k;

    if (CharacterPic((const u16 *) FRONT_IDS) == NONE)
        return 0;
    info = GetInfo(gfxId);
    if (info[1] < 0x1400)                                               /* the game's own sheet: its own pictures fit */
        return 0;
    pal = InfoPalette(info);
    for (k = 1; k < 16; k++)
        if (Unfaded[256 + slot * 16 + k] != pal[k])
            return info;
    return 0;
}

static void Clear(u32 tag, u32 bytes)
{
    vu16 *d = (vu16 *) (OBJ_VRAM + 32 * TileStart(tag));
    u32 k;
    for (k = 0; k < bytes / 2; k++)
        d[k] = 0;
}

/* seven (hero) or four (rival) 64x64 pictures = the 32x32 frames of the bike on the map, wheels where they were */
static void Riders(u32 tag, const u16 *info, u32 n)
{
    static const u8 ride[7] = { 7, 2, 8, 2, 2, 2, 2 };
    u32 f, row, k;

    Clear(tag, n * 2048);
    for (f = 0; f < n; f++)
    {
        const u16 *s = Frame(info, ride[f]);
        for (row = 0; row < 4; row++)
        {
            vu16 *d = (vu16 *) (OBJ_VRAM + 32 * (TileStart(tag) + f * 64 + (row + 3) * 8 + 2));
            for (k = 0; k < 64; k++)
                *d++ = *s++;
        }
    }
    LoadPalette(InfoPalette(info), 256 + 16 * PaletteSlot(tag), 32);
}

void CM_CreditsHero(void *sprite)
{
    u32 g = GENDER ? 1 : 0;
    const u16 *info = NewLook(g ? 91 : 63, PaletteSlot(TAG_CREDITS_HERO + g));
    if (info)
    {
        Riders(TAG_CREDITS_HERO + g, info, 7);
        Riders(TAG_CREDITS_HERO + !g, GetInfo(g ? 102 : 107), 4);       /* the rival, like the hero from the map */
        Clear(TAG_BICYCLE, 0x1000);                                     /* the separate bicycle both sat on */
    }
    ((void (*)(void *)) 0x080F3571)(sprite);
}

/* 16x16: the figure without its empty upper half (rows 15 to 30), in both pictures (hero, heroine) */
void CM_PassHead(void *sprite)
{
    u32 tag = TAG_PASS_HEAD + (GENDER ? 1 : 0), x, y;
    const u16 *info = NewLook(GENDER ? 89 : 0, PaletteSlot(tag));
    if (info)
    {
        const u8 *s = (const u8 *) Frame(info, 0);
        u32 w = info[4], x0 = w == 32 ? 8 : 0;
        Clear(TAG_PASS_HEAD, 0x100);
        for (y = 0; y < 16; y++)
            for (x = 0; x < 16; x++)
            {
                u32 X = x + x0, Y = y + 15, c = s[((Y >> 3) * (w >> 3) + (X >> 3)) * 32 + (Y & 7) * 4 + ((X & 7) >> 1)];
                u32 t = OBJ_VRAM + 32 * TileStart(TAG_PASS_HEAD) + ((y >> 3) * 2 + (x >> 3)) * 32 + (y & 7) * 4 + ((x & 7) >> 2) * 2;
                c = (X & 1 ? c >> 4 : c & 15) << ((x & 3) * 4);
                *(vu16 *) t |= c;
                *(vu16 *) (t + 128) |= c;
            }
        LoadPalette(InfoPalette(info), 256 + 16 * PaletteSlot(tag), 32);
    }
    ((void (*)(void *)) 0x08141345)(sprite);
}
#endif
