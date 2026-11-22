Obj2_025C:
	move.b	$28(a6),d0
	bne.s	loc_897EAC
	move.b	#1,$28(a6)
	move.l	#sub_897EBA,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$6200,$20(a6)
	move.w	#$8080,4(a6)

loc_897EAC:
	move.b	$2C(a6),d0
	beq.s	locret_897EB8
	jsr	DeleteObject

locret_897EB8:
	rts

; =============== S U B R O U T I N E =======================================


sub_897EBA:
	and.b	d0,d0
	bclr	d0,d0
