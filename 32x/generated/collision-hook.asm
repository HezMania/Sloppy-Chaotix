 org $7FF00
 tst.w ($FFFFCFD8).w
 beq.w done
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($22F9C).l
 lea ($FFFFD000).w,a0
 tst.w ($FFFFCFDA).w
 beq.s actor
 lea ($FFFFD4A0).w,a0
actor:
 move.w ($FFFFCFDC).w,d0
 add.w d0,$10(a0)
 move.w ($FFFFCFDE).w,d0
 add.w d0,$14(a0)
 add.w #128,($FFFFA200).w
 add.w #128,($FFFFA204).w
 jsr ($22B62).l
 clr.w ($FFFFCFD8).w
 movem.l (sp)+,d0-d7/a0-a6
done:
 rts
