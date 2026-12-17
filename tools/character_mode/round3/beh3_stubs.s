@ Behaviour round 3 stubs (Seaglass, 2026-12-11), placed at 0x0805DE18 by make_beh3.py; each `bl .` is patched to Random32.
    .syntax unified
    .thumb
    .text
@ Disable 4-7 (Gen IV): in r2 = byte +17 with the low nibble cleared; out r2 |= 4 + (Random() & 3), r0 = that value
    .thumb_func
disable_stub:
    push {r1, r2, r3, lr}
    bl .
    lsrs r0, r0, #16
    movs r1, #3
    ands r0, r1
    adds r0, #4
    pop {r1, r2, r3}
    orrs r2, r0
    pop {pc}
    .align 2
@ Encore 4-8 (Gen IV): out r3 = 4 + Random() % 5 ((Random()*5) >> 16); r0-r2 kept
    .thumb_func
encore_stub:
    push {r0, r1, r2, lr}
    bl .
    lsrs r0, r0, #16
    movs r3, #5
    muls r3, r0
    lsrs r3, r3, #16
    adds r3, #4
    pop {r0, r1, r2}
    pop {pc}
    .align 2
@ Taunt 3-5 (Gen IV): out r1 = 3 + Random() % 3; r0, r2, r3 kept
    .thumb_func
taunt_stub:
    push {r0, r2, r3, lr}
    bl .
    lsrs r0, r0, #16
    movs r1, #3
    muls r1, r0
    lsrs r1, r1, #16
    adds r1, #3
    pop {r0, r2, r3}
    pop {pc}
