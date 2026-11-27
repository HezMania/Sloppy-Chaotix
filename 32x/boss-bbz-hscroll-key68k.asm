; BBZ boss-only stable-table ownership. Two independent epoch keys prevent a
; generated RAM table from being confused with an owned, successfully sealed DMA.
CB_BBZGeneratedHScroll equ $FF7D50
CB_BBZSealedHScroll equ $FF7D58
CB_BBZScrollKeyMagic equ $4248

; Shared eligibility; Z=1 only in the audited BBZ boss producer context.
CB_BBZHScrollEligible:
 cmpi.b #2,(v_egg_encounter).w
 bne.s @done
 cmpi.b #4,(v_act).w
 bne.s @done
 tst.w (BPN_UseFIFO).l
 beq.s @inactive
 jmp (BPN_MainCaptureEnabled).l
@inactive:
 andi #$FB,ccr
@done:rts

; Called after BBZ background Y and scroll flags have already been updated.
; Only D0/D2/A2 are scratch on a miss; original @scroll overwrites all three.
CB_BBZCheckHScrollKey:
 bsr.s CB_BBZHScrollEligible
 bne.s @done
 lea (CB_BBZGeneratedHScroll).l,a2
 cmpi.w #CB_BBZScrollKeyMagic,6(a2)
 bne.s @done
 move.w (BPN_Epoch).l,d0
 cmp.w (a2),d0
 bne.s @done
 move.w (v_screenposx).w,d0
 cmp.w 2(a2),d0
 bne.s @done
 move.w (v_bgscreenposy).w,d0
 cmp.w 4(a2),d0
@done:rts

; Tail entry: reconstruct every original scratch register and its last-MOVE CCR.
; The table and bgscroll buffer remain identical because the key is unchanged.
CB_BBZReuseHScroll:
 lea (v_bgscroll_buffer).w,a0
 lea (v_hscrolltablebuffer+$380).w,a1
 move.w (v_screenposx).w,d5
 move.w (v_bgscreenposy).w,d2
 move.w d2,d3
 andi.w #7,d3
 neg.w d3
 addq.w #8,d3
 move.w d3,d6
 lsr.w #3,d2
 lea (BBZ_Parallax).l,a2
 adda.w d2,a2
 adda.w #28,a2
 moveq #8,d3
 sub.w d6,d3
 beq.s @edge
 addq.w #1,a2
 move.w #$FFFF,d3
@edge:
 moveq #0,d2
 move.b -1(a2),d2
 move.l #$FFFF,d7
 move.l (v_hscrolltablebuffer+$37C).w,d0
 tst.w d3
 beq.s @done ; Aligned original path ends with SUB.W zero, not a tile MOVE.
 tst.l d0
@done:rts

CB_BBZHScrollKeyCodeEnd:

; Used only after successful owned EndCapture/current-epoch validation.
CB_BBZCopySealedHScrollKey:
 move.l (a1),8(a1)
 move.l 4(a1),12(a1)
 rts
CB_BBZHScrollSealCodeEnd:
