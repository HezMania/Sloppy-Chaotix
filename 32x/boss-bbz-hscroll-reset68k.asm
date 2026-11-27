; Called only through owned lifecycle reset after active producers are drained.
CB_BBZInvalidateHScrollKeys:
 move.w sr,-(sp)
 clr.w (CB_BBZGeneratedHScroll+6).l
 clr.w (CB_BBZSealedHScroll+6).l
 move.w (sp)+,ccr
 rts
CB_BBZHScrollResetEnd:
