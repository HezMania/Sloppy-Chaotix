; Original BBZ Obj3_0058/$4800 floor pieces. These were Mega Drive sprites.
; Art/map are imported from Art_BBZBossGround/unk_9BE486 without new artwork.
; Default standalone entry is the original post-intro state: counter6,
; Y=$53C, phase8, display only. The real stage terrain supplies floor $4DC.
;
; Native fields: $30.b source phase(0,4,8), $25 standing slot. Ordinary
; player/partner standing ownership remains the shared S1 convention.
CB_BBZ_LoadBridgeArt:
        movem.l d0-d7/a0-a6,-(sp)
        lea (CB_BBZ_BridgeArt).l,a0
        locVRAM $B800
        jsr (NemDec).l
        movem.l (sp)+,d0-d7/a0-a6
        rts

CB_BBZ_SpawnBridge:
        movem.l d0-d7/a0-a6,-(sp)
        move.w #$E10,d6
        moveq #4,d7
@piece:
        ; Debug revisits must never duplicate these five resident sprites.
        lea (v_lvlobjspace).w,a1
        moveq #95,d5
@scan:
        cmpi.l #CB_BBZ_Bridge,(a1)
        bne.s @nextSlot
        cmp.w obX(a1),d6
        beq.s @nextPiece
@nextSlot:
        lea object_size(a1),a1
        dbf d5,@scan
        jsr (FindFreeObj).l
        bne.s @nextPiece
        move.l #CB_BBZ_Bridge,(a1)
        move.w d6,obX(a1)
        move.w #$4A0,obY(a1)
        cmpi.b #6,(CB_IntroBridgeCounter).w
        bcs.s @nextPiece
        move.w #$53C,obY(a1)
        move.b #8,$30(a1)
@nextPiece:
        addi.w #$40,d6
        dbf d7,@piece
        movem.l (sp)+,d0-d7/a0-a6
        rts

CB_BBZ_Bridge:
        cmpi.b #2,(v_egg_encounter).w
        bne.w @delete
        tst.b obRoutine(a0)
        bne.s @update
        move.b #2,obRoutine(a0)
        move.b #4,obRender(a0)
        move.b #32,obActWid(a0)
        move.b #32,obWidth(a0)
        move.b #96,obHeight(a0)
        move.w #$85C0,obGfx(a0)
        move.w #3*$80,obPriority(a0)
        move.l #CB_BBZ_BridgeMap,obMap(a0)
        jsr (AA_StandingSlot).l
@update:
        cmpi.b #8,$30(a0)
        beq.w @display
        tst.b $30(a0)
        bne.s @sink
        bsr.w @contact
        tst.b (CB_IntroBridgeCounter).w
        beq.s @display
        move.b #4,$30(a0)
        bra.s @display
@sink:
        ; Preserve the two original RNG calls and asymmetric0..3px step.
        jsr (RandomNumber).l
        tst.w d0
        bmi.s @contactAndDraw
        jsr (RandomNumber).l
        asr.b #3,d0
        ext.w d0
        andi.w #3,d0
        add.w d0,obY(a0)
        cmpi.w #$53C,obY(a0)
        bcs.s @contactAndDraw
        addq.b #1,(CB_IntroBridgeCounter).w
        move.b #8,$30(a0)
        bsr.w @releaseBoth
        bra.s @display
@contactAndDraw:
        bsr.w @contact
@display:
        cmpi.b #8,$30(a0)
        beq.s @queue
        tst.b $31(a0)
        beq.s @done
@queue:
        jmp (DisplaySprite).l
@delete:
        bsr.w @releaseBoth
        jmp (DeleteObject).l

@contact:
        ; The source gates contact by the current camera, not unloading or
        ; deleting bridge pieces that happen to be outside its viewing range.
        move.w obX(a0),d0
        subi.w #$150,d0
        cmp.w (v_screenposx).w,d0
        bge.s @hidden
        move.w (v_screenposy).w,d0
        cmpi.w #$300,d0
        blo.s @hidden
        cmpi.w #$480,d0
        bhs.s @hidden
        move.b #1,$31(a0)
        ; Reuse native two-player object solidity and its standing bookkeeping
        ; during the optional intro. Post-intro phase8 never calls this path.
        jmp (SSZ_Solid).l
@hidden:
        clr.b $31(a0)
        bsr.s @releaseBoth
        rts

@releaseBoth:
        lea (v_player).w,a1
        bsr.s @releaseOne
        lea (v_tails).w,a1
        bsr.s @releaseOne
        clr.b obSolid(a0)
        bclr #3,obStatus(a0)
        rts
@releaseOne:
        btst #3,obStatus(a1)
        beq.s @done
        move.b obDelayAni(a0),d0
        cmp.b $41(a1),d0
        bne.s @done
        bclr #3,obStatus(a1)
        bset #1,obStatus(a1)
        clr.b $41(a1)
@done:
        rts
