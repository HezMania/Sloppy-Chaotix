; Exact side effects of an unchanged896-byte owned H-scroll DMA.
; No physical VDP write or mutable deferred source pointer is introduced.
CB_BBZReuseHScrollDMA:
 jsr (CBMD_NoteDMA).l
 move.w #$83,(v_vdp_buffer2).w
 andi #$EF,ccr ; Original896-byte capture exits with X=0.
 jsr (CBMD_CheckActive).l
 rts
CB_BBZHScrollDMAEnd:
