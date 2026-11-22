 include "Constants.asm"
 include "Variables.asm"

 org $154E10
EB_Record:
 move.w (v_mars_objectcount).w,d0
 cmpi.w #128,d0
 bhs.s EB_RecordDone
 addq.w #1,(v_mars_objectcount).w
 move.w d0,d1
 add.w d0,d0
 add.w d1,d0
 add.w d0,d0
 lea (v_mars_objectposes).w,a2
 adda.w d0,a2
 move.w d4,d0
 swap d0
 move.w d5,d0
 move.l d0,(a2)
 move.w d2,4(a2)
EB_Dirty:
 move.w #1,(v_mars_objectdirty).w
 cmpi.w #16,(v_mars_objectcount).w
 bhs.s EB_RecordDone
 move.l #-1,(v_mars_objectpairs).w
 move.l #-1,(v_mars_objectpairs+4).w
EB_RecordDone:
 rts

