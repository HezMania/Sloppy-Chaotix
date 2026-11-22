 org $7F000
MM_ShouldSpawnPlacement equ $2A630
OPL_MakeItem equ $1E0C8
obRespawnNo equ $47
object_size equ $4A
respawn_addr equ $48
v_lvlobjspace equ $FFFFD940
v_objspace_end equ $FFFFF500
v_opl_data equ $FFFFF770
v_opl_screen equ $FFFFF76E
; Exact sorted-X activation scan for MM's six-byte editor placements.
; +A is an MM-only count in the tall-stage OPL buffer. Loaded-state bytes
; keep their original ordinal and lower seven bits; allocation order is exact.
MM_InitPlacementCount:
        movem.l d0/a1,-(sp)
        movea.l a0,a1
        moveq #0,d0
@count:
        cmpi.w #$FFFF,(a1)
        beq.s @done
        addq.w #1,d0
        addq.w #6,a1
        bra.s @count
@done:
        move.w d0,(v_opl_data+$A).w
        movem.l (sp)+,d0/a1
        rts

; Entry is the original @placement point, after live identities were rebuilt.
; A0=list, A2=state, A4=live bits; D4/D5 are the original word window origin.
MM_ScanPlacements:
        movem.l d3/d6-d7/a5-a6,-(sp)
        movea.l a0,a6
        moveq #0,d6
        move.w (v_opl_data+$A).w,d6
        bne.s @countReady
        ; Also support empty lists and direct initialized-loader test fixtures.
        cmpi.w #$FFFF,(a0)
        beq.w @done
        bsr.w MM_InitPlacementCount
        move.w (v_opl_data+$A).w,d6
@countReady:
        move.w d4,d0
        bsr.w MM_PlacementLowerBound
        move.w d0,-(sp)
        move.w d4,d0
        addi.w #768,d0
        bsr.w MM_PlacementLowerBound
        move.w (sp)+,d3
        move.w d0,d7
        moveq #1,d2
        movea.l a6,a0
        move.w d4,d0
        addi.w #768,d0
        bcs.s @wrapped
        ; Nonwrapping interval: prefix, inside, suffix. Do not clear suffix
        ; before allocations: the original stops immediately on failure.
        move.w d3,d0
        bsr.w MM_ClearOutsideCount
        move.w d7,d0
        bsr.w MM_PlacementPointer
        bsr.w MM_ProcessPlacementRange
        tst.w d0
        bne.s @done
        move.w d6,d0
        sub.w d7,d0
        bsr.w MM_ClearOutsideCount
        bra.s @done
@wrapped:
        ; A word-wrapped interval has two inside ranges. Keep source order:
        ; low prefix first, then outside middle, then high suffix.
        move.w d7,d0
        bsr.w MM_PlacementPointer
        bsr.w MM_ProcessPlacementRange
        tst.w d0
        bne.s @done
        move.w d3,d0
        sub.w d7,d0
        bsr.w MM_ClearOutsideCount
        move.w d6,d0
        bsr.w MM_PlacementPointer
        bsr.w MM_ProcessPlacementRange
@done:
        movem.l (sp)+,d3/d6-d7/a5-a6
        rts

; Unsigned lower_bound(target): first source X >= D0, result index in D0.
; Sorted order, including duplicate X values, is preserved.
MM_PlacementLowerBound:
        moveq #0,d1
        move.w d6,d3
@search:
        cmp.w d3,d1
        bhs.s @done
        move.w d1,d7
        add.w d3,d7
        lsr.w #1,d7
        move.w d7,d2
        add.w d2,d2
        lea (a6,d2.w),a5
        add.w d2,d2
        adda.w d2,a5
        cmp.w (a5),d0
        bls.s @upper
        move.w d7,d1
        addq.w #1,d1
        bra.s @search
@upper:
        move.w d7,d3
        bra.s @search
@done:
        move.w d1,d0
        rts

; A5 = source base + six*index. D0/D1 are scratch.
MM_PlacementPointer:
        move.w d0,d1
        add.w d0,d0
        add.w d1,d0
        add.w d0,d0
        lea (a6,d0.w),a5
        rts

; Clear only bit7 for D0 contiguous outside placements, in original order.
; Count-zero, odd starts and byte tails never access another state byte.
MM_ClearOutsideCount:
        tst.w d0
        beq.s @done
        movem.l d1/a3,-(sp)
        move.w d0,-(sp)
        lea 2(a2,d2.w),a3
        move.w a3,d1
        btst #0,d1
        beq.s @aligned
        andi.b #$7F,(a3)+
        subq.w #1,d0
@aligned:
        move.w d0,d1
        andi.w #3,d1
        lsr.w #2,d0
        subq.w #1,d0
        bmi.s @tail
@longs:
        andi.l #$7F7F7F7F,(a3)+
        dbf d0,@longs
@tail:
        subq.w #1,d1
        bmi.s @advance
@bytes:
        andi.b #$7F,(a3)+
        dbf d1,@bytes
@advance:
        move.w (sp)+,d1
        add.w d1,d2
        move.w d1,d0
        add.w d1,d1
        add.w d1,d0
        add.w d0,d0
        adda.w d0,a0
        movem.l (sp)+,d1/a3
@done:
        rts

; The source Y, active-identity, remembered-state and MM point filter policy
; is byte-for-byte equivalent to the existing tall-stage activation loop.
MM_ProcessPlacementRange:
        move.l a6,-(sp)
        lea (v_lvlobjspace).w,a6
@placement:
        cmpa.l a5,a0
        bhs.w @success
        move.w 2(a0),d0
        andi.w #$1FFF,d0
        sub.w d5,d0
        cmpi.w #480,d0
        bhs.w @outside
        move.w d2,d1
        lsr.w #3,d1
        btst d2,(a4,d1.w)
        bne.w @next
        tst.b 4(a0)
        bpl.s @spawn
        btst #7,2(a2,d2.w)
        bne.w @next
@spawn:
        move.b 4(a0),d0
        andi.w #$7F,d0
        cmpi.w #$65,d0
        beq.s @point
        cmpi.w #$67,d0
        blo.s @allocate
        cmpi.w #$6A,d0
        bls.s @point
        cmpi.w #$6E,d0
        blo.s @allocate
        cmpi.w #$6F,d0
        bhi.s @allocate
@point:
        jsr (MM_ShouldSpawnPlacement).l
        tst.w d0
        bne.s @outside
@allocate:
        bsr.w MM_MakePlacementItem
        tst.w d0
        bne.s @retry
        tst.l (a1)
        beq.s @cursorReady
        lea object_size(a1),a6
@cursorReady:
        bset #7,2(a2,d2.w)
        move.b d2,obRespawnNo(a1)
        lea 2(a2,d2.w),a3
        move.w a3,respawn_addr(a1)
        addq.w #1,d2
        bra.w @placement
@outside:
        bclr #7,2(a2,d2.w)
@next:
        addq.w #6,a0
        addq.w #1,d2
        bra.w @placement
@retry:
        move.w #-1,(v_opl_screen).w
        moveq #-1,d0
        movea.l (sp)+,a6
        rts
@success:
        moveq #0,d0
        movea.l (sp)+,a6
        rts

MM_MakePlacementItem:
        movea.l a6,a1
@scan:
        cmpa.w #(v_objspace_end&$FFFF),a1
        bhs.s @full
        tst.l (a1)
        beq.s @free
        lea object_size(a1),a1
        bra.s @scan
@free:
        movea.l a1,a6
        jmp (OPL_MakeItem+4).l
@full:
        moveq #-1,d0
        rts
