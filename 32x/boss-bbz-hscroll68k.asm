; Publish only after the original complete fill. Preserve all outgoing state.
CB_BBZPublishHScrollKey:
 move.w sr,-(sp)
 movem.l d0/a0,-(sp)
 cmpi.b #2,(v_egg_encounter).w
 bne.s @done ; Ordinary terrain owns these low-RAM addresses.
 jsr (CB_BBZHScrollEligible).l
 bne.s @invalidate
 lea (CB_BBZGeneratedHScroll).l,a0
 move.w (BPN_Epoch).l,(a0)
 move.w (v_screenposx).w,2(a0)
 move.w (v_bgscreenposy).w,4(a0)
 move.w #CB_BBZScrollKeyMagic,6(a0)
 bra.s @done
@invalidate:
 clr.w (CB_BBZGeneratedHScroll+6).l
 clr.w (CB_BBZSealedHScroll+6).l
@done:
 movem.l (sp)+,d0/a0
 move.w (sp)+,ccr
 rts

CB_BBZHScrollCodeEnd:
