Obj2_0044:
	move.b	$28(a6),d0
	bne.s	loc_89DA22
	move.b	#1,$28(a6)
	move.l	#unk_89D9A6,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$2900,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$1010,$22(a6)

loc_89DA22:
	jsr	CheckObjOnScreen
	bcc.s	locret_89DA30
	jsr	DespawnObject

locret_89DA30:
	rts


; =============== S U B R O U T I N E =======================================


