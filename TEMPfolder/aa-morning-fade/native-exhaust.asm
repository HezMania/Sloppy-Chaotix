 org $7F400
 movem.l d0-d7/a0-a6,-(sp)
 move.l #$1AD94,(a0)
 lea ($7F800).l,a3
 movea.l #$7FC00,a4
 suba.l a6,a6
target:
 lea ($7F800).l,a2
current:
 move.w (a3),d0
 lea ($FFFFA800).w,a1
 moveq #63,d1
fill:
 move.w d0,(a1)+
 dbf d1,fill
 bsr.w restore
 lea ($FFFFA800).w,a0
 jsr ($7F200).l
 tst.w d7
 sne ($FFFFF5E8).w
 lea ($FFFFFB00).w,a0
 lea ($FFFFA880).w,a1
 moveq #31,d0
save:
 move.l (a0)+,(a1)+
 dbf d0,save
 bsr.w restore
 lea ($FFFFA800).w,a0
 jsr ($7F000).l
 tst.w d7
 sne d0
 cmp.b ($FFFFF5E8).w,d0
 bne.w fail
 lea ($FFFFFB00).w,a0
 lea ($FFFFA880).w,a1
 moveq #63,d0
compare:
 move.w (a0)+,d1
 cmp.w (a1)+,d1
 bne.w fail
 dbf d0,compare
 adda.w #64,a6
 move.l a6,($FFFFF5E2).w
 adda.w #128,a2
 cmpa.l a4,a2
 blo.w current
 addq.l #2,a3
 cmpa.l a4,a3
 blo.w target
 ; Once all64 pairs are equal, the confirmation call must return false.
 lea ($FFFFFB00).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 lea ($FFFFA800).w,a0
 jsr ($7F000).l
 tst.w d7
 bne.s fail
 move.w #1,($FFFFF5E0).w
 bra.s done
fail:
 move.w #2,($FFFFF5E0).w
 move.l a3,($FFFFF5EA).w
 move.l a2,($FFFFF5EE).w
done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
restore:
 movea.l a2,a0
 lea ($FFFFFB00).w,a1
 moveq #31,d0
restoreloop:
 move.l (a0)+,(a1)+
 dbf d0,restoreloop
 rts
