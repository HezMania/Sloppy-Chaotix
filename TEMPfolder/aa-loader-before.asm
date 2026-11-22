; Tall, branching stages require both axes to participate in activation.
; Keep S1 persistence bytes, rebuilding live placement identities before each
; source-cell scan so shared ring children cannot create duplicate groups.
BBZ_LoadObjects:
        tst.b (v_opl_routine).w
        bne.s @initialized
        move.b #2,(v_opl_routine).w
        lea (v_objstate).w,a1
        moveq #0,d0
        moveq #$5F,d1
@clear:
        move.l d0,(a1)+
        dbf d1,@clear
        move.w #$101,(v_objstate).w
        move.w #-1,(v_opl_screen).w
        move.w #-1,(v_bbz_opl_y).w
        bsr.w BBZ_GetObjectList
        move.l a0,(v_opl_data).w
        move.l a0,(v_opl_data+4).w
        clr.b (f_levelendobjects).w
        movea.l a0,a2
        jsr (OPL_FindEndObjects).l
@initialized:
        move.w (v_screenposx).w,d6
        andi.w #$FF80,d6
        move.w (v_screenposy).w,d7
        andi.w #$FF80,d7
        cmp.w (v_opl_screen).w,d6
        bne.s @scan
        cmp.w (v_bbz_opl_y).w,d7
        beq.w @done
@scan:
        move.w d6,(v_opl_screen).w
        move.w d7,(v_bbz_opl_y).w
        lea (v_bbz_activeplacements).w,a4
        moveq #0,d0
        moveq #7,d1
@clearActive:
        move.l d0,(a4)+
        dbf d1,@clearActive
        lea (v_bbz_activeplacements).w,a4
        lea (v_lvlobjspace).w,a0
        moveq #95,d7
@live:
        tst.l (a0)
        beq.s @nextLive
        moveq #0,d2
        move.b obRespawnNo(a0),d2
        beq.s @nextLive
        move.w obY(a0),d0
        tst.b $3C(a0)
        beq.s @currentY
        cmpi.l #RingsRegular,(a0)
        beq.s @ringY
        cmpi.l #Rings,(a0)
        bne.s @currentY
@ringY:
        move.w $3A(a0),d0
@currentY:
        sub.w (v_screenposy).w,d0
        addi.w #192,d0
        cmpi.w #608,d0
        blo.s @remember
        jsr (DeleteObject).l
        bra.s @nextLive
@remember:
        move.w d2,d1
        lsr.w #3,d1
        bset d2,(a4,d1.w)
@nextLive:
        lea object_size(a0),a0
        dbf d7,@live
        bsr.w BBZ_GetObjectList
        lea (v_objstate).w,a2
        moveq #1,d2
        move.w (v_screenposx).w,d4
        subi.w #128,d4
        move.w (v_screenposy).w,d5
        subi.w #128,d5
@placement:
        cmpi.w #$FFFF,(a0)
        beq.s @done
        move.w (a0),d0
        sub.w d4,d0
        cmpi.w #768,d0
        bhs.s @outsidePlacement
        move.w 2(a0),d0
        andi.w #$1FFF,d0
        sub.w d5,d0
        cmpi.w #480,d0
        bhs.s @outsidePlacement
        move.w d2,d1
        lsr.w #3,d1
        btst d2,(a4,d1.w)
        bne.s @nextPlacement
        ; Defeated objects keep their loaded flag until their placement leaves
        ; this region. A camera-cell rescan must not immediately resurrect them.
        tst.b 4(a0)
        bpl.s @spawn
        btst #7,2(a2,d2.w)
        bne.s @nextPlacement
@spawn:
        ; Mark only successful allocations; the generic wrapper marks first
        ; and also returns success when it skipped an already-loaded object.
        jsr (OPL_MakeItem).l
        tst.w d0
        bne.s @retry
        bset #7,2(a2,d2.w)
        move.b d2,obRespawnNo(a1) ; also identify editor placements without the remember bit
        lea 2(a2,d2.w),a3
        move.w a3,respawn_addr(a1)
        addq.w #1,d2
        bra.s @placement
@outsidePlacement:
        bclr #7,2(a2,d2.w) ; preserve collected-ring / broken-monitor bits
@nextPlacement:
        addq.w #6,a0
        addq.w #1,d2
        bra.s @placement
@retry:
        move.w #-1,(v_opl_screen).w
@done:
        rts

BBZ_GetObjectList:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notArena
        jmp (AA_GetObjectList).l
@notArena:
        cmpi.b #id_SSZ,(v_zone).w
        beq.w SSZ_GetObjectList
        jsr (BBZ_TimeOffset).l
        lea (BBZ_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
