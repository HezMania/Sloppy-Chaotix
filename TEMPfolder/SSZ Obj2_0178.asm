Obj2_0178:
	moveq	#0,d0
	move.b	$29(a6),d0
	add.w	d0,d0
	add.w	d0,d0
	jsr	loc_89D06E(pc,d0.w)
	rts
; -------------------------------------------------------------------------

loc_89D06E:
	bra.w	loc_89D09A
; -------------------------------------------------------------------------
	bra.w	loc_89D0D8
; -------------------------------------------------------------------------
	bra.w	loc_89D108
; -------------------------------------------------------------------------
	bra.w	loc_89D14A
; -------------------------------------------------------------------------
	bra.w	loc_89D194
; -------------------------------------------------------------------------
	bra.w	loc_89D1E6
; -------------------------------------------------------------------------
	bra.w	loc_89D238
; -------------------------------------------------------------------------
	bra.w	loc_89D268
; -------------------------------------------------------------------------
	bra.w	loc_89D2C0
; -------------------------------------------------------------------------
	bra.w	loc_89D3A0
; -------------------------------------------------------------------------
	bra.w	loc_89D3D0
; -------------------------------------------------------------------------

loc_89D09A:
	move.b	$28(a6),d0
	bne.s	loc_89D0C0
	move.l	#unk_89D0D0,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$1080,4(a6)
	move.w	#$2900,$20(a6)
	move.b	#1,$28(a6)

loc_89D0C0:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D0CE
	jsr	DespawnObject

locret_89D0CE:
	rts
; -------------------------------------------------------------------------
unk_89D0D0:
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	0
	dc.b	0
	dc.b	0
	dc.b	4
	dc.b	$81
; -------------------------------------------------------------------------

loc_89D0D8:
	move.b	$28(a6),d0
	bne.s	loc_89D0F8
	move.l	#$60,$10(a6)
	move.w	#$1080,4(a6)
	move.w	#$100,$20(a6)
	move.b	#1,$28(a6)

loc_89D0F8:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D106
	jsr	DespawnObject

locret_89D106:
	rts
; -------------------------------------------------------------------------

loc_89D108:
	move.b	$28(a6),d0
	bne.s	loc_89D12E
	move.l	#unk_89D13E,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$880,4(a6)
	move.w	#$6600,$20(a6)
	move.b	#1,$28(a6)

loc_89D12E:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D13C
	jsr	DespawnObject

locret_89D13C:
	rts
; -------------------------------------------------------------------------
unk_89D13E:
	dc.b	$E8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$20
	dc.b	0
	dc.b	2
	dc.b	$80
; -------------------------------------------------------------------------

loc_89D14A:
	move.b	$28(a6),d0
	bne.s	loc_89D170
	move.l	#unk_89D180,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$880,4(a6)
	move.w	#$6600,$20(a6)
	move.b	#1,$28(a6)

loc_89D170:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D17E
	jsr	DespawnObject

locret_89D17E:
	rts
; -------------------------------------------------------------------------
unk_89D180:
	dc.b	$C8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$E8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$40
	dc.b	0
	dc.b	2
	dc.b	$80
; -------------------------------------------------------------------------

loc_89D194:
	move.b	$28(a6),d0
	bne.s	loc_89D1BA
	move.l	#unk_89D1CA,$10(a6)
	move.b	#1,$10(a6)
	move.w	#$880,4(a6)
	move.w	#$6600,$20(a6)
	move.b	#1,$28(a6)

loc_89D1BA:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D1C8
	jsr	DespawnObject

locret_89D1C8:
	rts
; -------------------------------------------------------------------------
unk_89D1CA:
	dc.b	$A8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$C8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$E8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	8
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$28
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$48
	dc.b	0
	dc.b	3
	dc.b	0
	dc.b	$60
	dc.b	0
	dc.b	2
	dc.b	$80
; -------------------------------------------------------------------------

loc_89D1E6:
	move.b	$28(a6),d0
	bne.s	loc_89D20C
	move.l	#$60,$10(a6)
	move.w	#$8080,4(a6)
	move.w	#$400,$20(a6)
	move.b	#1,$28(a6)
	move.w	#$1008,$22(a6)

loc_89D20C:
	movea.w	p1_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#3,d0
	jsr	sub_88F980
	jsr	CheckObjOnScreen
	bcc.s	locret_89D236
	jsr	DespawnObject

locret_89D236:
	rts
; -------------------------------------------------------------------------

loc_89D238:
	move.b	$28(a6),d0
	bne.s	loc_89D258
	move.l	#$2A,$10(a6)
	move.w	#$2080,4(a6)
	move.w	#$1700,$20(a6)
	move.b	#1,$28(a6)

loc_89D258:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D266
	jsr	DespawnObject

locret_89D266:
	rts
; -------------------------------------------------------------------------

loc_89D268:
	move.b	$28(a6),d0
	bne.s	loc_89D294
	move.l	#unk_9D85B0,$10(a6)
	move.w	#0,$20(a6)
	move.w	#$8080,4(a6)
	move.w	#0,$26(a6)
	move.w	#$8080,4(a6)
	move.w	#$1010,$22(a6)

loc_89D294:
	movea.w	p1_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	movea.w	p2_object,a0
	move.w	#1,d0
	jsr	sub_88F980
	jsr	CheckObjOnScreen
	bcc.s	locret_89D2BE
	jsr	DespawnObject

locret_89D2BE:
	rts
; -------------------------------------------------------------------------

loc_89D2C0:
	move.b	$28(a6),d0
	bne.s	loc_89D2F0
	move.b	#1,$28(a6)
	move.w	#$1080,4(a6)
	move.w	#0,$10(a6)
	move.b	#3,$12(a6)
	move.b	#$5F,$13(a6)
	move.w	#$203,$20(a6)
	move.w	#$6010,$22(a6)

loc_89D2F0:
	move.w	8(a6),d0
	move.w	$C(a6),d1
	moveq	#0,d2
	moveq	#0,d3
	move.b	$22(a6),d2
	move.b	$23(a6),d3
	sub.w	d2,d0
	sub.w	d3,d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,$30(a6)
	move.w	d1,$32(a6)
	move.w	8(a6),d0
	move.w	$C(a6),d1
	moveq	#0,d2
	moveq	#0,d3
	move.b	$22(a6),d2
	move.b	$23(a6),d3
	add.w	d2,d0
	sub.w	d3,d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,$34(a6)
	move.w	d1,$36(a6)
	move.w	8(a6),d0
	move.w	$C(a6),d1
	moveq	#0,d2
	moveq	#0,d3
	move.b	$22(a6),d2
	move.b	$23(a6),d3
	add.w	d2,d0
	add.w	d3,d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,$38(a6)
	move.w	d1,$3A(a6)
	move.w	8(a6),d0
	move.w	$C(a6),d1
	moveq	#0,d2
	moveq	#0,d3
	move.b	$22(a6),d2
	move.b	$23(a6),d3
	sub.w	d2,d0
	add.w	d3,d1
	sub.w	cam_x_target,d0
	sub.w	cam_y_target,d1
	move.w	d0,$3C(a6)
	move.w	d1,$3E(a6)
	jsr	CheckObjOnScreen
	bcc.s	locret_89D39E
	jsr	DespawnObject

locret_89D39E:
	rts
; -------------------------------------------------------------------------

loc_89D3A0:
	move.b	$28(a6),d0
	bne.s	loc_89D3C0
	move.l	#unk_9D85E0,$10(a6)
	move.w	#$600,d0
	subi.w	#$48,d0
	move.w	d0,$20(a6)
	move.w	#$8080,4(a6)

loc_89D3C0:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D3CE
	jsr	DespawnObject

locret_89D3CE:
	rts
; -------------------------------------------------------------------------

loc_89D3D0:
	move.b	$28(a6),d0
	bne.s	loc_89D3F8
	move.l	#unk_9D85B6,$10(a6)
	move.w	#$600,d0
	subi.w	#$48,d0
	subi.w	#$10,d0
	ori.w	#$6000,d0
	move.w	d0,$20(a6)
	move.w	#$8080,4(a6)

loc_89D3F8:
	jsr	CheckObjOnScreen
	bcc.s	locret_89D406
	jsr	DespawnObject

locret_89D406:
	rts
; -------------------------------------------------------------------------
