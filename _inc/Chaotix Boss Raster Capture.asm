; Capture the original source raster command producers without deferring their
; reads or acknowledgements into the following simulation frame.
CBMD_SourceRaster:
 movem.l d0-d7/a0-a3,-(sp)
 cmpa.l #CB_sub_8BB196,a0
 beq.s @twoPairs
 cmpa.l #CB_sub_8BC702,a0
 beq.s @eightPairs
 cmpa.l #CB_sub_8BC9AA,a0
 beq.s @columns
 ; An unrecognized direct writer must be visible to the correctness oracle.
 ; Preserve legacy output rather than silently dropping it; overlap cannot
 ; activate with this sticky capture error.
 move.w #2,(CBMD_Error).l
 tst.b (CBMD_MainInProgress).l
 bne.w @done ; Unknown writers cannot touch active-display hardware.
 jsr (a0)
 bra.w @done
@twoPairs:
 lea (CB_Work+$22).w,a1
 tst.w (a1)
 beq.w @done
 moveq #1,d7
 moveq #0,d6
 bra.s @pairs
@eightPairs:
 lea (CB_Work+$22).w,a1
 moveq #7,d7
 moveq #1,d6
@pairs:
 tst.w d6
 beq.s @emit
 tst.l (a1)
 beq.s @clear
@emit:
 move.l (a1)+,d2
 movea.l a1,a0
 moveq #4,d1
 move.w (CBMD_Stride).l,d3
 jsr (CBMD_Capture).l
 addq.l #4,a1
 dbf d7,@pairs
@clear:
 clr.l (CB_Work+$22).w
 bra.s @done
@columns:
 lea (CB_Work+$22).w,a1
 move.w (CB_CameraProxy+$1A).w,d6
 moveq #19,d7
 clr.l -(sp)
@column:
 move.w (a1)+,d5
 beq.s @next
 move.w d5,d2
 swap d2
 move.w d6,d2
 movea.l sp,a0
 moveq #4,d1
 move.w (CBMD_Stride).l,d3
 jsr (CBMD_Capture).l
 addi.w #$80,d5
 move.w d5,d2
 swap d2
 move.w d6,d2
 jsr (CBMD_Capture).l
@next:
 dbf d7,@column
 addq.l #4,sp
@done:
 movem.l (sp)+,d0-d7/a0-a3
 rts
