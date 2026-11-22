 org $95000
 dc.b $30,$39,$00,$A1,$51,$2A
 move.w sr,-(sp)
 movem.l d0-d1/a0,-(sp)
 cmpi.b #12,($FFFFF600).w
 bne.s done
 tst.b ($FFFFFF8D).w
 beq.s done
 lea ($FFFF7FF0).l,a0
 move.w ($A1518A).l,d0
 move.w d0,10(a0)
 move.w ($FFFF7BB6).l,12(a0)
 move.w ($FFFF7BA4).l,14(a0)
 andi.w #1,d0
 addq.w #1,(a0)
 cmpi.w #$FFFF,2(a0)
 beq.s initialize
 cmp.w 2(a0),d0
 beq.s held
 move.w d0,2(a0)
 addq.w #1,4(a0)
 clr.w 6(a0)
 bra.s done
held:
 addq.w #1,6(a0)
 move.w 6(a0),d1
 cmp.w 8(a0),d1
 bls.s done
 move.w d1,8(a0)
 bra.s done
initialize:
 move.w d0,2(a0)
done:
 movem.l (sp)+,d0-d1/a0
 move.w (sp)+,sr
 jmp ($8F8).l
