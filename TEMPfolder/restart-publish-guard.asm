 org $DFB00
 dc.b $48,$E7,$FF,$F8
 tst.w ($FFFFFE02).w
 bne.s guard_return
 dc.b $0C,$78,$32,$10,$F5,$80
 jmp ($906).l
 guard_return:
 addq.w #1,($FFFFF5AC).w
 movem.l (sp)+,d0-d7/a0-a4
 rts
