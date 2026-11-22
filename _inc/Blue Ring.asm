; Blue ring monitor stores the next complete ring loss in one resident pickup.
; Global activation follows the shared team counter; the pickup owns its value.
BlueRing_Activate:
        move.b #1,(v_blue_ring).w
        sfx sfx_Shield,0,0,0
        rts

BlueRing_Spawn:
        move.w (v_rings).w,d0
        beq.w BlueRing_Delete
        clr.b (v_blue_ring).w
        move.w d0,$38(a0)
        clr.w (v_rings).w
        move.b #$80,(f_ringcount).w
        clr.b (v_lifecount).w
        move.l #BlueRing,(a0)
        move.b #$44,obRender(a0)
        move.b #2,obRoutine(a0)
        move.b #12,obActWid(a0)
        move.w #$180,obPriority(a0)
        move.w #$8000,obGfx(a0)
        move.l #Map_BlueRing,obMap(a0)
        move.w #$0C0C,obHeight(a0)
        clr.b obColType(a0)
        move.w #$100,obVelX(a0)
        move.w #-$400,obVelY(a0)
        move.w #30,$34(a0)
        move.w #256,$36(a0)
        move.w #sfx_RingLoss,d0
        jsr (PlaySound_Special).l
        bra.w BlueRing_Draw

BlueRing:
        cmpi.b #4,obRoutine(a0)
        beq.w BlueRing_Collect
        cmpi.b #6,obRoutine(a0)
        beq.w BlueRing_Sparkle
        subq.w #1,$36(a0)
        beq.w BlueRing_Delete
        tst.w $34(a0)
        beq.s @moving
        subq.w #1,$34(a0)
        bne.s @moving
        move.b #$5A,obColType(a0) ; existing 12x12 pickup collision extent
@moving:
        jsr (SpeedToPos).l
        addi.w #$18,obVelY(a0)
        bmi.s @bounds
        ; Reuse native/MM lost-ring floor logic with the larger foot radius.
        addq.w #4,obY(a0)
        jsr (RLoss_FloorDist).l
        subq.w #4,obY(a0)
        tst.w d1
        bpl.s @bounds
        add.w d1,obY(a0)
        move.w obVelY(a0),d0
        asr.w #2,d0
        sub.w d0,obVelY(a0)
        neg.w obVelY(a0)
@bounds:
        move.w (v_limitbtm2).w,d0
        addi.w #$E0,d0
        cmp.w obY(a0),d0
        blo.w BlueRing_Delete
BlueRing_Draw:
        moveq #0,d0
        move.b (v_framebyte).w,d0
        lsr.w #2,d0
        andi.w #3,d0
        addi.b #46,d0
        move.b d0,obFrame(a0)
        cmpi.w #64,$36(a0)
        bhs.s @show
        btst #2,(v_framebyte).w
        bne.s @hidden
@show:
        jmp (DisplaySprite).l
@hidden:
        rts

BlueRing_Collect:
        move.b #6,obRoutine(a0)
        clr.b obColType(a0)
        move.w #8,$3A(a0)
        move.w $38(a0),d0
        add.w d0,(v_rings).w
        bcc.s @countReady
        move.w #-1,(v_rings).w
@countReady:
        ori.b #1,(f_ringcount).w
        cmpi.w #100,(v_rings).w
        blo.s @sound
        bset #1,(v_lifecount).w
        bne.s @twoHundred
        jsr (ExtraLife).l
@twoHundred:
        cmpi.w #200,(v_rings).w
        blo.s @sound
        bset #2,(v_lifecount).w
        bne.s @sound
        jsr (ExtraLife).l
@sound:
        move.w #sfx_Ring,d0
        jsr (PlaySound_Special).l
BlueRing_Sparkle:
        subq.w #1,$3A(a0)
        bmi.s BlueRing_Delete
        move.w $3A(a0),d0
        lsr.w #2,d0
        andi.w #1,d0
        addi.b #77,d0
        move.b d0,obFrame(a0)
        jmp (DisplaySprite).l
BlueRing_Delete:
        jmp (DeleteObject).l

; Native fallback is empty: all six supplied views render on the 32X.
Map_BlueRing: dc.w 0
