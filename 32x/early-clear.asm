; Restore the hidden bank while the native CPU starts its next physics update.
; Only the master uses auto-fill; the slave remains free to receive packets.
EarlyClearBBZBank:
        mov.l #LevelLayout,r0
        mov.l @r0,r0
        cmp/eq #5,r0
        bt EarlyClearDone
        sts.l pr,@-r15
        mov.l r10,@-r15
        mov.l r11,@-r15
        mov.l r12,@-r15
        ; Restoration consumes the old dirty boxes. Invalidate labels they
        ; touch before losing those boxes, using this bank's old HUD origin.
        mov.l #HudBank,r0
        jsr @r0
        nop
        mov.l #HudActorOverlap,r0
        jsr @r0
        nop
        tst r0,r0
        bf EarlyClearHudHit
        mov.l @(4,r4),r5
        mov.l @(8,r4),r6
        add #-16,r5
        add #-8,r6
        mov.l #HudObjectsAtOrigin,r0
        jsr @r0
        nop
        tst r0,r0
        bt EarlyClearHudReady
EarlyClearHudHit:
        mov.l #HudBank,r0
        jsr @r0
        nop
        mov #1,r0
        mov.l r0,@(52,r4)
EarlyClearHudReady:
        mov.l #$20000000+AutoClearMode,r1
        mov #1,r0
        mov.l r0,@r1
        mov.l #RestoreActors,r0
        jsr @r0
        nop
        mov r13,r0
        shll2 r0
        mov.l #$20000000+ObjectRectCounts,r1
        add r0,r1
        mov.l @r1,r12
        mov #0,r0
        mov.l r0,@r1
        mov r13,r0
        shll8 r0
        shll r0
        mov r0,r2
        shll r0
        add r2,r0
        mov.l #$20000000+ObjectRects,r11
        add r0,r11
        tst r12,r12
        bt EarlyClearComplete
EarlyClearObject:
        mov.l #$20000000+ObjectRestoreScratch,r4
        mov.l @r11,r0
        mov.l r0,@(4,r4)
        mov.l @(4,r11),r0
        mov.l r0,@(8,r4)
        mov.l @(8,r11),r0
        mov.l r0,@(12,r4)
        mov.l #RestoreRect,r0
        jsr @r0
        nop
        add #12,r11
        dt r12
        bf EarlyClearObject
EarlyClearComplete:
        mov.l #$20000000+AutoClearMode,r1
        mov #0,r0
        mov.l r0,@r1
        mov.l @r15+,r12
        mov.l @r15+,r11
        mov.l @r15+,r10
        lds.l @r15+,pr
EarlyClearDone:
        rts
        nop
        lits
AutoClearMode: dc.l 0

; VDP auto-fill is confined to a single 256-word page per row. Wait for FEN
; before every operation and before allowing either CPU to touch the bank.
HardwareClearRect:
        mov.l #$2000410A,r4
HardwareClearReady:
        mov.w @r4,r0
        tst #2,r0
        bf HardwareClearReady
        mov.l #$24000000,r1
        sub r1,r2
        shlr r2
        mov r7,r0
        shlr r0
        add #-1,r0
        mov.l #$20004104,r1
        mov.w r0,@r1
        add #2,r1
        mov.w #256,r5
        mov #0,r6
HardwareClearRow:
        mov.w @r4,r0
        tst #2,r0
        bf HardwareClearRow
        mov.w r2,@r1
        mov r6,r0
        mov.w r0,@(2,r1)
        add r5,r2
        dt r3
        bf HardwareClearRow
HardwareClearWait:
        mov.w @r4,r0
        tst #2,r0
        bf HardwareClearWait
        rts
        nop
        lits

