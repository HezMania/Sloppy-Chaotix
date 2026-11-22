; Exact native 64-byte tile-row pairs shared at build time.
; a0=8-word chunk index table,d4=worldY; a0 returns selected raw pair.
Terrain_GetRowPair:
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
 rts
; Copy d0+1 horizontal blocks. Ordinary SSZ stripes contain exact block IDs;
; replacement arenas and the other zones retain contiguous top/bottom rows.
Terrain_CopyStrip:
 cmpi.b #id_SSZ,(v_zone).w
 bne.s @raw
 cmpi.b #3,(v_egg_encounter).w
 beq.s @raw
 move.l a4,-(sp)
 lea (SSZ_RowBlocks).l,a4
@indexed:
 move.l (a0)+,d1
 move.l (a4,d1.l),(a1)+
 move.l 4(a4,d1.l),(a5)+
 dbf d0,@indexed
 movea.l (sp)+,a4
 rts
@raw:
 move.l (a0)+,(a1)+
 move.l 28(a0),(a5)+
 dbf d0,@raw
 rts
; a0=chunk table,a1=left output,a3=right output,d7=16px rows.
Terrain_GatherColumn:
 movem.l d2/d7/a5,-(sp)
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #3,d0
 lea (a0,d0.w),a5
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
 move.l (a0,d2.w),d1
 lea (SSZ_RowBlocks).l,a0
 adda.l d1,a0
 move.w (a0),(a1)+
 move.w 2(a0),(a3)+
 move.w 4(a0),(a1)+
 move.w 6(a0),(a3)+
 dbf d7,@indexedPair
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
 movem.l (sp)+,d2/d7/a5
 rts
