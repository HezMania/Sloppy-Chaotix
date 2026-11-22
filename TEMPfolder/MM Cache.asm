MM_CacheEntry:
 move.w d4,d0
 andi.w #$80,d0
 lsr.w #5,d0
 move.w d5,d1
 lsr.w #7,d1
 andi.w #3,d1
 or.w d1,d0
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 lsl.w #2,d0
 move.w a6,d1
 andi.w #$2000,d1
 beq.s @fg
 addi.w #96,d0
@fg:
 lea ($FF6400).l,a3
 adda.w d0,a3
 cmp.l (a3),d2
 beq.s @same
 move.l d2,(a3)
 clr.l 4(a3)
 clr.l 8(a3)
@same:rts
MM_CacheRow:
        bsr.w MM_CacheEntry
        move.l 4(a3),d0
        and.l 8(a3),d0
        not.l d0
        bne.s @notFull
        rts
@notFull:
        move.l a2,-(sp)
        lea (MM_RowCoverageMasks).l,a2
        move.w d5,d0
        andi.w #$70,d0
        lsr.w #1,d0
        add.w d7,d0
        subq.w #1,d0
        move.b (a2,d0.w),d0
        move.w d4,d1
        andi.w #$70,d1
        lsr.w #4,d1
        lea 4(a3,d1.w),a3
        moveq #0,d1
        move.b (a3),d1
        and.b d0,d1
        cmp.b d0,d1
        beq.s @covered
        or.b d0,(a3)
        bset #31,d3
@covered:
        movea.l (sp)+,a2
        rts
MM_CacheColumn:
 bsr.w MM_CacheEntry
 move.l a2,-(sp)
 lea (MM_ColumnCoverageMasks).l,a2
 move.w d5,d0
 andi.w #$70,d0
 lsr.w #2,d0
 move.l (a2,d0.w),d2
 lea (MM_YCoverageMasks).l,a2
 move.w d4,d0
 andi.w #$70,d0
 lsr.w #1,d0
 add.w d7,d0
 subq.w #1,d0
 lsl.w #3,d0
 adda.w d0,a2
 move.l (a2),d1
 and.l d2,d1
 move.l 4(a3),d0
 and.l d1,d0
 cmp.l d1,d0
 bne.s @miss
 move.l 4(a2),d1
 and.l d2,d1
 move.l 8(a3),d0
 and.l d1,d0
 cmp.l d1,d0
 beq.s @covered
@miss:
 move.l (a2),d1
 and.l d2,d1
 or.l d1,4(a3)
 move.l 4(a2),d1
 and.l d2,d1
 or.l d1,8(a3)
 bset #31,d3
@covered:
 movea.l (sp)+,a2
 rts
MM_RowCoverageMasks: dc.b 1,3,7,15,31,63,127,255,2,6,14,30,62,126,254,254,4,12,28,60,124,252,252,252,8,24,56,120,248,248,248,248,16,48,112,240,240,240,240,240,32,96,224,224,224,224,224,224,64,192,192,192,192,192,192,192,128,128,128,128,128,128,128,128
        even
MM_ColumnCoverageMasks: dc.l $01010101,$02020202,$04040404,$08080808,$10101010,$20202020,$40404040,$80808080
MM_YCoverageMasks:
 dc.b 255,0,0,0,0,0,0,0
 dc.b 255,255,0,0,0,0,0,0
 dc.b 255,255,255,0,0,0,0,0
 dc.b 255,255,255,255,0,0,0,0
 dc.b 255,255,255,255,255,0,0,0
 dc.b 255,255,255,255,255,255,0,0
 dc.b 255,255,255,255,255,255,255,0
 dc.b 255,255,255,255,255,255,255,255
 dc.b 0,255,0,0,0,0,0,0
 dc.b 0,255,255,0,0,0,0,0
 dc.b 0,255,255,255,0,0,0,0
 dc.b 0,255,255,255,255,0,0,0
 dc.b 0,255,255,255,255,255,0,0
 dc.b 0,255,255,255,255,255,255,0
 dc.b 0,255,255,255,255,255,255,255
 dc.b 0,255,255,255,255,255,255,255
 dc.b 0,0,255,0,0,0,0,0
 dc.b 0,0,255,255,0,0,0,0
 dc.b 0,0,255,255,255,0,0,0
 dc.b 0,0,255,255,255,255,0,0
 dc.b 0,0,255,255,255,255,255,0
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,255,255,255,255,255,255
 dc.b 0,0,0,255,0,0,0,0
 dc.b 0,0,0,255,255,0,0,0
 dc.b 0,0,0,255,255,255,0,0
 dc.b 0,0,0,255,255,255,255,0
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,255,255,255,255,255
 dc.b 0,0,0,0,255,0,0,0
 dc.b 0,0,0,0,255,255,0,0
 dc.b 0,0,0,0,255,255,255,0
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,255,255,255,255
 dc.b 0,0,0,0,0,255,0,0
 dc.b 0,0,0,0,0,255,255,0
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,255,255,255
 dc.b 0,0,0,0,0,0,255,0
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,255,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
 dc.b 0,0,0,0,0,0,0,255
