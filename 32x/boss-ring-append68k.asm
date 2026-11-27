; The caller's full-record latch owns dirty/all-pair publication already.
; Reproduce EB_Record's append registers, overflow and outgoing CCR exactly.
; Every ring pose, including hidden ones, is still appended up to the same cap.
BPN_AppendFullLostRing:
 move.w (v_mars_objectcount).w,d0
 cmpi.w #128,d0
 bhs.s @done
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
 jmp (BPN_RecordTail).l
@done:rts
BPN_RingAppendROMEnd:
