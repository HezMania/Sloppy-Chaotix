; Techno Tower terrain integration. The player retains this engine's physics.
TTZ_Return:
        rts

TTZ_Deform:
        moveq #0,d0
        move.w (v_screenposx).w,d0
        mulu.w #19,d0
        divu.w #27,d0
        cmpi.w #$4C0,d0
        bls.s @x
        move.w #$4C0,d0
@x:
        move.w (v_bgscreenposx).w,d2
        move.w d0,(v_bgscreenposx).w
        move.w d0,(v_bgscreenposx_dup).w
        eor.w d0,d2
        btst #4,d2
        beq.s @y
        move.w (v_scrshiftx).w,d2
        bmi.s @left
        bset #3,(v_bg1_scroll_flags).w
        bra.s @y
@left:
        bset #2,(v_bg1_scroll_flags).w
@y:
        moveq #0,d1
        move.w (v_screenposy).w,d1
        mulu.w #3,d1
        lsr.l #2,d1
        cmpi.w #$B20,d1
        bls.s @vertical
        move.w #$B20,d1
@vertical:
        move.w (v_bgscreenposy).w,d2
        move.w d1,(v_bgscreenposy).w
        move.w d1,(v_bgscrposy_dup).w
        eor.w d1,d2
        btst #4,d2
        beq.s @scroll
        tst.w (v_scrshifty).w
        bmi.s @up
        bset #1,(v_bg1_scroll_flags).w
        bra.s @scroll
@up:
        bset #0,(v_bg1_scroll_flags).w
@scroll:
        move.w (v_screenposx).w,d0
        neg.w d0
        swap d0
        move.w (v_bgscreenposx).w,d0
        neg.w d0
        lea (v_hscrolltablebuffer).w,a1
        moveq #27,d1
@line:
        rept 8
        move.l d0,(a1)+
        endr
        dbf d1,@line
        rts

; A single rectangular background plane, rather than GHZ's three scroll bands.
TTZ_DrawBackground:
        cmpi.b #3,(v_egg_encounter).w
        beq.w BBZ_DrawBackground
        cmpi.b #5,(v_egg_encounter).w
        beq.w BBZ_DrawBackground
        cmpi.b #7,(v_egg_encounter).w
        beq.w BBZ_DrawBackground
        cmpi.b #id_BBZ,(v_zone).w
        beq.w BBZ_DrawBackground
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_DrawBackground).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        beq.w BBZ_DrawBackground
        cmpi.b #id_CTZ,(v_zone).w
        beq.w BBZ_DrawBackground
        cmpi.b #id_AA,(v_zone).w
        beq.w BBZ_DrawBackground
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @nativeBackground
        jmp (SSZ_DrawBackground).l
@nativeBackground:
        bclr #0,(a2)
        beq.s @bottom
        moveq #-16,d4
        moveq #-16,d5
        bsr.w Calc_VRAM_Pos
        moveq #-16,d4
        moveq #-16,d5
        bsr.w DrawBlocks_LR
@bottom:
        bclr #1,(a2)
        beq.s @left
        move.w #224,d4
        moveq #-16,d5
        bsr.w Calc_VRAM_Pos
        move.w #224,d4
        moveq #-16,d5
        bsr.w DrawBlocks_LR
@left:
        bclr #2,(a2)
        beq.s @right
        moveq #-16,d4
        moveq #-16,d5
        bsr.w Calc_VRAM_Pos
        moveq #-16,d4
        moveq #-16,d5
        bsr.w DrawBlocks_TB
@right:
        bclr #3,(a2)
        beq.s @done
        moveq #-16,d4
        move.w #320,d5
        bsr.w Calc_VRAM_Pos
        moveq #-16,d4
        move.w #320,d5
        bsr.w DrawBlocks_TB
@done:
        rts

TTZ_Animate:
        move.w (v_framecount).w,d0
        andi.w #3,d0
        bne.s @background
        move.w (v_framecount).w,d0
        lsr.w #2,d0
        andi.w #1,d0
        lsl.w #2,d0
        movea.l @fans(pc,d0.w),a1
        locVRAM $23E0
        moveq #15,d1
        jsr (LoadTiles).l
@background:
        btst #0,(v_framecount+1).w
        bne.s @done
        move.w (v_framecount).w,d0
        lsr.w #1,d0
        andi.w #3,d0
        lsl.w #2,d0
        movea.l @turbines(pc,d0.w),a1
        locVRAM $4F40
        moveq #31,d1
        jmp (LoadTiles).l
@done:
        rts
@fans: dc.l TTZ_Fan1,TTZ_Fan2
@turbines: dc.l TTZ_Turbine1,TTZ_Turbine2,TTZ_Turbine3,TTZ_Turbine4

; Crackers' placement types are retained in subtype. Native player speeds are
; expressed in the engine's 8.8 format, including diagonal spring launches.
TTZSpring:
        tst.b obRoutine(a0)
        bne.s @active
        move.b #2,obRoutine(a0)
        move.l #Map_TTZSpring,obMap(a0)
        move.w #$380,obGfx(a0)
        move.w #4*$80,obPriority(a0)
        move.b #24,obActWid(a0)
        move.b #4,obRender(a0)
        moveq #0,d0
        move.b obSubtype(a0),d0
        cmpi.w #$D,d0
        blo.s @frame
        subi.w #$D,d0
        ori.w #$2000,obGfx(a0)
@frame:
        cmpi.w #4,d0
        blo.s @setframe
        subq.w #1,d0
@setframe:
        move.b d0,obFrame(a0)
@active:
        ; Sonic 2 collision/launch, keeping Crackers' placement and artwork.
        tst.w $32(a0)
        beq.s @touch
        subq.w #1,$32(a0)
@touch:
        lea (v_player).w,a1
        bsr.w @tryPlayer
        btst #0,(v_playermode+1).w
        beq.w @display
        lea (v_tails).w,a1
        bsr.w @tryPlayer
        bra.w @display
@tryPlayer:
        moveq #0,d0
        move.b obSubtype(a0),d0
        move.w #$1000,d3
        cmpi.w #$D,d0
        blo.s @direction
        subi.w #$D,d0
        move.w #$A00,d3
@direction:
        moveq #0,d2
        cmpi.w #2,d0
        beq.s @up
        tst.w d0
        bne.s @diagonal
        move.w d3,d2
        moveq #0,d3
        bra.s @launch
@diagonal:
        move.w #$A8F,d2
        cmpi.w #6,d0
        bne.s @up
        neg.w d2
@up:
        tst.w d2
        beq.s @negate
        move.w #$A8F,d3
@negate:
        neg.w d3
@launch:
        jmp (Spring2_ActorGameplay).l
@display:
        bsr.w DisplaySprite
        out_of_range DeleteObject
        rts

TTZSpikes:
        tst.b obRoutine(a0)
        bne.s @display
        move.b #2,obRoutine(a0)
        move.l #Map_TTZSpikes,obMap(a0)
        move.w #$23E0,obGfx(a0)
        move.w #4*$80,obPriority(a0)
        move.b #20,obActWid(a0)
        if Hybrid32X
        move.b #$44,obRender(a0)
        else
        move.b #4,obRender(a0)
        endc
        move.b #$84,obColType(a0)
        cmpi.b #$16,obSubtype(a0)
        bne.s @diagonal
        move.b #1,obFrame(a0)
@diagonal:
        cmpi.b #$19,obSubtype(a0)
        bne.s @display
        move.w #$23F0,obGfx(a0)
        move.b #2,obFrame(a0)
@display:
        bsr.w DisplaySprite
        out_of_range DeleteObject
        rts

