; Exact native 64-byte tile-row pairs shared at build time.
; a0=8-word chunk index table,d4=worldY; a0 returns selected raw pair.
Terrain_GetRowPair:
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #3,d0
 moveq #0,d1
 move.w (a0,d0.w),d1
Terrain_GetPairByIndex:
 cmpi.b #3,(v_egg_encounter).w
 beq.s @sszArena
 cmpi.b #5,(v_egg_encounter).w
 beq.s @cttzArena
 cmpi.b #7,(v_egg_encounter).w
 beq.s @cttzArena
 cmpi.b #id_SSZ,(v_zone).w
 bne.s @rawPair
 lsl.l #5,d1
 lea (SSZ_RowPairs).l,a0
 adda.l d1,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 rts
@rawPair:
 lea (SSZ_RowPairs).l,a0
 cmpi.b #id_AA,(v_zone).w
 bne.s @cttz
 lea (AA_RowPairs).l,a0
 bra.s @ready
@cttz:
 cmpi.b #id_CTZ,(v_zone).w
 bne.s @mm
 lea (CTTZ_RowPairs).l,a0
 bra.s @ready
@mm:
 cmpi.b #id_MM,(v_zone).w
 bne.s @ready
 lea (MM_RowPairs).l,a0
 bra.s @ready
@sszArena:
 lea (CB_ArenaRowPairs).l,a0
 bra.s @ready
@cttzArena:
 lea (CB_ArenaRowPairs).l,a0
@ready:
 lsl.l #6,d1
 adda.l d1,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 rts
; Copy d0+1 horizontal blocks. Ordinary SSZ stripes contain exact block IDs;
; replacement arenas and the other zones retain contiguous top/bottom rows.
Terrain_CopyStrip:
 cmpi.b #id_SSZ,(v_zone).w
 bne.w @raw
 cmpi.b #3,(v_egg_encounter).w
 beq.w @raw
 movem.l d2/a4,-(sp)
 ; A stripe contains at most eight four-byte block offsets. Stage those
 ; offsets on the stack before selecting the block-art bank: the two
 ; dictionaries need not share a 1 MiB bank.
 suba.w #32,sp
 movea.l sp,a4
 move.w d0,d2
@stageIndices:
 move.l (a0)+,(a4)+
 dbf d2,@stageIndices
 move.l a0,-(sp)
 lea 4(sp),a0
 lea (SSZ_RowBlocks).l,a4
 if Hybrid32X
 jsr (Mars_MapA4).l
 endc
@indexed:
 move.l (a0)+,d1
 move.l (a4,d1.l),(a1)+
 move.l 4(a4,d1.l),(a5)+
 dbf d0,@indexed
 movea.l (sp)+,a0
 adda.w #32,sp
 movem.l (sp)+,d2/a4
 rts
@raw:
 move.l (a0)+,(a1)+
 move.l 28(a0),(a5)+
 dbf d0,@raw
 rts
; a0=chunk table,a1=left output,a3=right output,d7=16px rows.
Terrain_GatherColumn:
 movem.l d2/d7/a5,-(sp)
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #3,d0
 lea (a0,d0.w),a5
 ; Stage this chunk's remaining row indices before dictionary bank changes.
 suba.w #16,sp
 movea.l sp,a0
 move.w d7,d1
 subq.w #1,d1
@stageRows:
 move.w (a5)+,(a0)+
 dbf d1,@stageRows
 movea.l sp,a5
 move.w d5,d2
 andi.w #$70,d2
 lsr.w #2,d2
 subq.w #1,d7
 cmpi.b #id_SSZ,(v_zone).w
 bne.s @pair
 cmpi.b #3,(v_egg_encounter).w
 beq.s @pair
@indexedPair:
 moveq #0,d1
 move.w (a5)+,d1
 lsl.l #5,d1
 lea (SSZ_RowPairs).l,a0
 adda.l d1,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.l (a0,d2.w),d1
 lea (SSZ_RowBlocks).l,a0
 adda.l d1,a0
 if Hybrid32X
 jsr (Mars_MapA0).l
 endc
 move.w (a0),(a1)+
 move.w 2(a0),(a3)+
 move.w 4(a0),(a1)+
 move.w 6(a0),(a3)+
 dbf d7,@indexedPair
 adda.w #16,sp
 movem.l (sp)+,d2/d7/a5
 rts
@pair:
 moveq #0,d1
 move.w (a5)+,d1
 bsr.w Terrain_GetPairByIndex
 adda.w d2,a0
 move.w (a0),(a1)+
 move.w 2(a0),(a3)+
 move.w 32(a0),(a1)+
 move.w 34(a0),(a3)+
 dbf d7,@pair
 adda.w #16,sp
 movem.l (sp)+,d2/d7/a5
 rts
