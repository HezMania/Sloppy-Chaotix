 org $7F000
Hook:
 move.l a6,-(sp)
 suba.l a6,a6
 tst.w ($FFFFFE08).w
 bne.s ready
 cmpi.b #12,($FFFFF600).w
 bne.s ready
 movea.w #1,a6
ready:
 bsr.s inner
 movea.l (sp)+,a6
 rts
inner:
 incbin "TEMPfolder/aa-buildsprites/prefix.bin"
 jmp ($1D176).l
 org $7F100
Draw:
 cmpa.w #0,a6
 beq.s native
 btst #6,d4
 bne.s shown
 cmpa.w #$D000,a0
 beq.s shown
 cmpa.w #$D4A0,a0
 beq.s shown
 cmpa.w #$D4EA,a0
 beq.s shown
native:
 jmp ($1D256).l
shown:
 jmp ($1D276).l
