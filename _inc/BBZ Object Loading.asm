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
        ; LegacyS1 owns +8/+C pointers; the tall-stage loader never uses them.
        move.w #$FF80,(v_opl_data+8).w
        cmpi.b #id_MM,(v_zone).w
        bne.s @maskReady
        move.w #$FFC0,(v_opl_data+8).w
        jsr (MM_InitPlacementCount).l
@maskReady:
        clr.b (f_levelendobjects).w
        movea.l a0,a2
        jsr (OPL_FindEndObjects).l
        jsr (MM_LoadPersistentHulls).l
@initialized:
        ; Same16 cycles as the original pair of immediate128px masks.
        ; MM's64px frontier remains ahead of its exact112px top margin.
        move.w (v_opl_data+8).w,d0
        move.w (v_screenposx).w,d6
        and.w d0,d6
        move.w (v_screenposy).w,d7
        and.w d0,d7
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
        ; Original boss records reuse native byte47 and may intentionally
        ; keep an invisible controller at world0,0. Their source AI owns
        ; lifetimes; native frontier culling must not delete/recreate roots.
        cmpi.l #CB_Actor,(a0)
        beq.s @bossPlacement
        cmpi.l #CB_SSZPanelActor,(a0)
        beq.s @bossPlacement
        cmpi.l #EggBarrierActor,(a0)
        bne.s @nativePlacement
@bossPlacement:
        move.b (CB_PlacementIndex).w,d2
        beq.s @nextLive
        bra.s @remember
@nativePlacement:
        move.b obRespawnNo(a0),d2
        beq.s @nextLive
        cmpi.l #MM_Obj254,(a0)
        beq.s @remember
        cmpi.l #MM_Obj234,(a0)
        bne.s @ordinaryLive
        cmpi.b #8,$3C(a0)
        blo.s @remember
@ordinaryLive:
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
        cmpi.b #id_MM,(v_zone).w
        bne.s @placement
        jmp (MM_ScanPlacements).l
@placement:
        cmpi.w #$FFFF,(a0)
        beq.w @done
        move.w (a0),d0
        sub.w d4,d0
        cmpi.w #768,d0
        bhs.w @outsidePlacement
        move.w 2(a0),d0
        andi.w #$1FFF,d0
        sub.w d5,d0
        cmpi.w #480,d0
        bhs.w @outsidePlacement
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
        cmpi.b #id_MM,(v_zone).w
        bne.s @allocate
        move.b 4(a0),d0
        andi.w #$7F,d0
        cmpi.w #$65,d0
        beq.s @marinaPoint
        cmpi.w #$67,d0
        blo.s @allocate
        cmpi.w #$6A,d0
        bls.s @marinaPoint
        cmpi.w #$6E,d0
        blo.s @allocate
        cmpi.w #$6F,d0
        bhi.s @allocate
@marinaPoint:
        jsr (MM_ShouldSpawnPlacement).l
        tst.w d0
        bne.w @outsidePlacement
@allocate:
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
        bra.w @placement
@outsidePlacement:
        bclr #7,2(a2,d2.w) ; preserve collected-ring / broken-monitor bits
@nextPlacement:
        addq.w #6,a0
        addq.w #1,d2
        bra.w @placement
@retry:
        move.w #-1,(v_opl_screen).w
@done:
        rts

BBZ_GetObjectList:
        bsr.w BBZ_GetObjectListPhysical
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
        rts
BBZ_GetObjectListPhysical:
        cmpi.b #2,(v_egg_encounter).w
        blo.s @ordinaryEncounterList
        jmp (CB_GetObjectList).l
@ordinaryEncounterList:
        cmpi.b #id_WORLD,(v_zone).w
        bne.s @notWorld
        jmp (World_GetObjectList).l
@notWorld:
        cmpi.b #id_ISL,(v_zone).w
        bne.s @notIsland
        jmp (Island_GetObjectList).l
@notIsland:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @notCTTZ
        jmp (CTTZ_GetObjectList).l
@notCTTZ:
        cmpi.b #id_MM,(v_zone).w
        bne.s @notMarina
        jmp (MM_GetObjectList).l
@notMarina:
        cmpi.b #id_AA,(v_zone).w
        bne.s @notArena
        jmp (AA_GetObjectList).l
@notArena:
        cmpi.b #id_SSZ,(v_zone).w
        bne.s @notSlider
        jmp (SSZ_GetObjectList).l
@notSlider:
        jsr (BBZ_TimeOffset).l
        lea (BBZ_ObjectLists).l,a0
        movea.l (a0,d0.w),a0
        rts
