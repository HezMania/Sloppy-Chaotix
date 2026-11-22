Obj2_0050:
	move.b	$28(a6),d0
	bne.s	loc_89D7B2
	move.b	#1,$28(a6)
	move.l	#unk_89D932,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$2900,$20(a6)
	move.w	#$1080,4(a6)
	move.w	#$1018,$22(a6)
	move.w	#0,$26(a6)
	clr.w	$38(a6)
	clr.l	$2C(a6)

loc_89D7B2:
	move.w	$38(a6),d0
	bne.s	loc_89D7EA
	moveq	#6,d0
	jsr	AllocateObject
	bmi.s	loc_89D7EA
	move.w	8(a6),8(a0)
	move.w	$C(a6),$C(a0)
	move.w	#$4C,6(a0)
	move.w	#0,$28(a0)
	move.b	#0,$2C(a0)
	move.w	#$2900,$20(a0)
	move.w	a0,$38(a6)

loc_89D7EA:
	lea	unk_89D838,a0
	lea	off_89D84E,a1
	jsr	sub_89BA24
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	jsr	CheckObjOnScreen
	bcc.s	locret_89D836
	move.w	$38(a6),d0
	beq.s	loc_89D830
	movea.w	$38(a6),a0
	move.b	#1,$2C(a0)

loc_89D830:
	jsr	DespawnObject

locret_89D836:
	rts

; -------------------------------------------------------------------------
unk_89D838:
	dc.b	3
	dc.b	0
	dc.b	3
	dc.b	1
	dc.b	3
	dc.b	2
	dc.b	3
	dc.b	3
	dc.b	3
	dc.b	4
	dc.b	3
	dc.b	5
	dc.b	3
	dc.b	6
	dc.b	3
	dc.b	7
	dc.b	3
	dc.b	8
	dc.b	$81
	dc.b	0
	dc.b	3
	dc.b	0
off_89D84E:
	dc.l	unk_89D932
	dc.l	unk_89D93E
	dc.l	unk_89D94A
	dc.l	unk_89D956
	dc.l	unk_89D962
	dc.l	unk_89D96E
	dc.l	unk_89D97A
	dc.l	unk_89D986
	dc.l	unk_89D992

; =============== S U B R O U T I N E =======================================


