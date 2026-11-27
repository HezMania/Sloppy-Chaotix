; S3K-style terrain: 128x128 chunks, native S2/S3K block flags, byte chunk IDs.
; Layout row-pointer tables start at header+8 (FG) / header+10 (BG).

LoadLevelChunks128:
        cmpi.b #id_BBZ,(v_zone).w
        beq.s @kosChunks
        cmpi.b #id_SSZ,(v_zone).w
        blo.s @legacy
        lea (v_128x128).l,a1
        moveq #0,d1
        move.w #($8000/4)-1,d0
@clear:
        move.l d1,(a1)+
        dbf d0,@clear
        cmpi.b #id_MM,(v_zone).w
        bne.s @ordinaryChunks
        jmp (MM_UnpackChunks).l
@ordinaryChunks:
        cmpi.b #id_CTZ,(v_zone).w
        bne.s @kosChunks
        jmp (CTTZ_UnpackChunks).l
@kosChunks:
        lea (v_128x128).l,a1
        jmp (KosDec).l
        movem.l a0/a2,-(sp)
        jsr (SSZ_VariantOffset).l
        lea (SSZ_ChunkSizes).l,a2
        cmpi.b #id_AA,(v_zone).w
        bne.s @sizes
        lea (AA_ChunkSizes).l,a2
@sizes:
        move.l (a2,d0.w),d0
        lsr.w #2,d0
        subq.w #1,d0
        movem.l (sp)+,a0/a2
        lea (v_128x128).l,a1
        bra.s @copy
@legacy:
        lea (v_128x128).l,a1
        move.w #($8000/4)-1,d0
        if Hybrid32X
        jsr (Mars_MapA0).l
        endc
@copy:
		move.l (a0)+,(a1)+
		dbf d0,@copy
		rts

; Input d2=world Y, d3=world X. Output d1=byte at FG cell.
; Clobbers d0/a1; leaves coordinates intact.
LevelChunkAt128:
		lea (v_lvllayout+8).w,a1
		bra.s LevelLayoutByteAt128
LevelRegionAt128:
		lea (v_loopregions+8).w,a1
LevelLayoutByteAt128:
		move.w d2,d1
		lsr.w #5,d1
		andi.w #$7C,d1
        cmpi.b #id_AA,(v_zone).w
        bne.s @aaYReady
        move.w d2,d1
        lsr.w #5,d1
        andi.w #$FC,d1
@aaYReady:
		move.w d3,d0
		lsr.w #7,d0
		andi.w #$FF,d0
		cmp.w -8(a1),d0
		bhs.s @blank
		movea.w (a1,d1.w),a1
		moveq #0,d1
		move.b (a1,d0.w),d1
		rts
@blank:
		moveq #0,d1
		rts

; Select primary/secondary solidity using the object's loop collision plane.
; Sparse secondary descriptors preserve the few original loop shape/flip changes.
; Entries are chunk-buffer byte offset, alternate native block ID/flip word.
; Input a0=object, a1=native block. Output d0=S1 sensor word; clobbers d4.
ReadCollisionBlock128:
        move.w (a1),d0
        btst #6,obRender(a0)
        beq.s @primary
        ; Players use bit 6 for the loop plane. Other objects use it for
        ; 32X rendering, and still collide with the primary terrain.
        cmpa.w #v_player,a0
        beq.s @playerPlane
        cmpa.w #v_tails,a0
        bne.s @primary
@playerPlane:
        movem.l d1/a2,-(sp)
        move.w d0,d4
        andi.w #$C000,d4
        lsr.w #2,d4
        andi.w #$0FFF,d0
        move.w a1,d1
        cmpi.b #id_GHZ,(v_zone).w
        bne.s @secondary
        lea (GHZ_SecondaryBlocks).l,a2
@find:
        cmpi.w #$FFFF,(a2)
        beq.s @secondary
        cmp.w (a2),d1
        beq.s @override
        addq.l #4,a2
        bra.s @find
@override:
        move.w 2(a2),d0
@secondary:
        or.w d4,d0
        movem.l (sp)+,d1/a2
@primary:
        move.w d0,d4
        andi.w #$3C00,d4
        add.w d4,d4
        andi.w #$3FF,d0
        or.w d4,d0
        rts

ReadCollisionIndex:
        movea.l (v_collindex).w,a2
        btst #6,obRender(a0)
        beq.s @index
        cmpa.w #v_player,a0
        beq.s @playerPlane
        cmpa.w #v_tails,a0
        bne.s @index
@playerPlane:
        movea.l (v_collindex2).w,a2
@index:
        move.b (a2,d0.w),d0
        rts
