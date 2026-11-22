MM_HullActor:
 clr.b $3F(a0)
 ; Ships are long, shallow and spread vertically. Reject the vertical
 ; interval first while retaining both inclusive edges of the source box.
 moveq #0,d0
 move.b obHeight(a1),d0
 moveq #0,d2
 move.b obHeight(a0),d2
 add.w d2,d0
 move.w d0,d3
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 cmpi.b #4,obRoutine(a1)
 bhs.w @leave
 tst.w obVelY(a1)
 bmi.w @leave
 tst.w (v_debuguse).w
 bne.w @leave
 moveq #0,d0
 move.b obWidth(a1),d0
 moveq #0,d2
 move.b obWidth(a0),d2
 add.w d2,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 cmpa.w #v_player&$FFFF,a1
 bne.s @face
 btst #3,obStatus(a1)
 beq.s @face
 move.b obDelayAni(a0),d1
 cmp.b $41(a1),d1
 beq.s @face
 moveq #0,d1
 move.b $41(a1),d1
 mulu.w #object_size,d1
 addi.l #v_objspace&$FFFFFF,d1
 movea.l d1,a2
 bclr #3,obStatus(a2)
 clr.b obSolid(a2)
@face:
 move.w d3,d0
 move.w obY(a0),d1
 cmp.w obY(a1),d1
 bge.s @above
 neg.w d0
@above:
 sub.w d0,d1
 addq.w #1,d1
 move.w d1,obY(a1)
 clr.w obVelY(a1)
 move.w obVelX(a1),obInertia(a1)
 btst #1,obStatus(a1)
 beq.s @grounded
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movea.l (sp)+,a0
@grounded:
 clr.b obAngle(a1)
 bclr #1,obStatus(a1)
 bset #3,obStatus(a1)
 move.b obDelayAni(a0),$41(a1)
 move.b #1,$3F(a0)
 move.w $30(a0),d0
 add.w d0,obX(a1)
 addq.w #2,obY(a1)
 rts
@leave:
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.s @done
 bclr #3,obStatus(a1)
@done:rts

