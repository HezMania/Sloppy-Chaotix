; Sonic 2 Tails follow, respawn, flight and panic AI.
TailsCPU_Control: ; a0=Tails
	move.b	(v_pad2).w,d0	; did the real player 2 hit something?
	andi.b	#btnUp|btnDn|btnL|btnR|btnB|btnC|btnA,d0
	beq.s	TC_Local0			; if not, branch
	move.w	#600,(v_tailscontrol).w ; give player 2 control for 10 seconds (minimum)
TC_Local0:
	lea	(v_player).w,a1 ; a1=character ; a1=Sonic
	move.w	(v_tailscpu).w,d0
	move.w	TailsCPU_States(pc,d0.w),d0
	jmp	TailsCPU_States(pc,d0.w)
; ===========================================================================
; off_1BAF4:
TailsCPU_States: 
	dc.w TailsCPU_Init-TailsCPU_States	; 0
	dc.w TailsCPU_Spawning-TailsCPU_States	; 2
	dc.w TailsCPU_Flying-TailsCPU_States	; 4
	dc.w TailsCPU_Normal-TailsCPU_States	; 6
	dc.w TailsCPU_Panic-TailsCPU_States	; 8

; ===========================================================================
; initial AI State
; ---------------------------------------------------------------------------
; loc_1BAFE:
TailsCPU_Init:
	move.w	#6,(v_tailscpu).w	; => TailsCPU_Normal
	move.b	#0,$33(a0)
	move.b	#id_Walk,obAnim(a0)
	move.w	#0,obVelX(a0)
	move.w	#0,obVelY(a0)
	move.w	#0,obInertia(a0)
	move.b	#0,obStatus(a0)
	move.w	#0,(v_tailsrespawn).w
	rts

; ===========================================================================
; AI State where Tails is waiting to respawn
; ---------------------------------------------------------------------------
; loc_1BB30:
TailsCPU_Spawning:
	move.b	(v_tailsinput).w,d0
	andi.b	#btnB|btnC|btnA|btnStart,d0
	bne.s	TailsCPU_Respawn
	move.w	(v_framecount).w,d0
	andi.w	#$3F,d0
	bne.s	return_1BB88
	tst.b	$33(a1)
	bne.s	return_1BB88
	move.b	obStatus(a1),d0
	andi.b	#$D2,d0
	bne.s	return_1BB88
; loc_1BB54:
TailsCPU_Respawn:
	move.w	#4,(v_tailscpu).w	; => TailsCPU_Flying
	move.w	obX(a1),d0
	move.w	d0,obX(a0)
	move.w	d0,(v_tailstargetx).w
	move.w	obY(a1),d0
	move.w	d0,(v_tailstargety).w
	subi.w	#$C0,d0
	move.w	d0,obY(a0)
	ori.w	#$8000,obGfx(a0)
	move.b	#0,obSpinDash(a0)
	move.w	#0,obSpinCharge(a0)

return_1BB88:
	rts

; ===========================================================================
; AI State where Tails pretends to be a helicopter
; ---------------------------------------------------------------------------
; loc_1BB8A:
TailsCPU_Flying:
	tst.b	obRender(a0)
	bmi.s	TailsCPU_FlyingOnscreen
	addq.w	#1,(v_tailsrespawn).w
	cmpi.w	#$12C,(v_tailsrespawn).w
	blo.s	TailsCPU_Flying_Part2
	move.w	#0,(v_tailsrespawn).w
	move.w	#2,(v_tailscpu).w	; => TailsCPU_Spawning
	move.b	#$81,$33(a0)
	move.b	#2,obStatus(a0)
	move.w	#0,obX(a0)
	move.w	#0,obY(a0)
	bsr.w Partner_RecoveryAnimation
	rts
; ---------------------------------------------------------------------------
; loc_1BBC8:
TailsCPU_FlyingOnscreen:
	move.w	#0,(v_tailsrespawn).w
; loc_1BBCE:
TailsCPU_Flying_Part2:
	lea	(v_tracksonic).w,a2
	move.w	#$10,d2
	lsl.b	#2,d2
	addq.b	#4,d2
	move.w	(v_trackpos).w,d3
	sub.b	d2,d3
	move.w	(a2,d3.w),(v_tailstargetx).w
	move.w	2(a2,d3.w),(v_tailstargety).w
	move.w	obX(a0),d0
	sub.w	(v_tailstargetx).w,d0
	beq.s	loc_1BC54
	move.w d0,d2
	bpl.s TC_Local1
	neg.w d2
TC_Local1:
	lsr.w	#4,d2
	cmpi.w	#$C,d2
	blo.s	TC_Local2
	moveq	#$C,d2
TC_Local2:
	move.b obVelX(a1),d1
	bpl.s TC_Local3
	neg.b d1
TC_Local3:
	add.b	d1,d2
	addq.w	#1,d2
	tst.w	d0
	bmi.s	loc_1BC40
	bset	#0,obStatus(a0)
	cmp.w	d0,d2
	blo.s	TC_Local4
	move.w	d0,d2
	moveq	#0,d0
TC_Local4:
	neg.w	d2
	bra.s	loc_1BC50
; ---------------------------------------------------------------------------

loc_1BC40:
	bclr	#0,obStatus(a0)
	neg.w	d0
	cmp.w	d0,d2
	blo.s	loc_1BC50
	move.b	d0,d2
	moveq	#0,d0

loc_1BC50:
	add.w	d2,obX(a0)

loc_1BC54:
	moveq	#1,d2
	move.w	obY(a0),d1
	sub.w	(v_tailstargety).w,d1
	beq.s	loc_1BC68
	bmi.s	loc_1BC64
	neg.w	d2

loc_1BC64:
	add.w	d2,obY(a0)

loc_1BC68:
	lea	(v_playerhistory).w,a2
	move.b	2(a2,d3.w),d2
	andi.b	#$D2,d2
	bne.s	return_1BCDE
	or.w	d0,d1
	bne.s	return_1BCDE
	move.w	#6,(v_tailscpu).w	; => TailsCPU_Normal
	move.b	#0,$33(a0)
	move.b	#id_Walk,obAnim(a0)
	move.w	#0,obVelX(a0)
	move.w	#0,obVelY(a0)
	move.w	#0,obInertia(a0)
	move.b	#2,obStatus(a0)
	move.w	#0,$42(a0)
	andi.w	#$7FFF,obGfx(a0)
	tst.b	obGfx(a1)
	bpl.s	TC_Local5
	ori.w	#$8000,obGfx(a0)
TC_Local5:
	move.b obRender(a1),d0
	andi.b #$40,d0
	andi.b #$BF,obRender(a0)
	or.b d0,obRender(a0)
return_1BCDE:
	rts

; ===========================================================================
; AI State where Tails follows the player normally
; ---------------------------------------------------------------------------
; loc_1BCE0:
TailsCPU_Normal:
	cmpi.b	#6,(v_player+obRoutine).w	; is Sonic dead?
	blo.s	TailsCPU_Normal_SonicOK		; if not, branch
	; Sonic's dead; fly down to his corpse
	move.w	#4,(v_tailscpu).w	; => TailsCPU_Flying
	move.b	#0,obSpinDash(a0)
	move.w	#0,obSpinCharge(a0)
	move.b	#$81,$33(a0)
	move.b	#2,obStatus(a0)
	bsr.w Partner_RecoveryAnimation
	rts
; ---------------------------------------------------------------------------
; loc_1BD0E:
TailsCPU_Normal_SonicOK:
	bsr.w	TailsCPU_CheckDespawn
	tst.w	(v_tailscontrol).w	; if CPU has control
	bne.w	TailsCPU_Normal_HumanControl		; (if not, branch)
	tst.b	$33(a0)			; and Tails isn't fully object controlled (&$80)
	bmi.w	TailsCPU_Normal_HumanControl		; (if not, branch)
	tst.w	$42(a0)			; and Tails' movement is locked (usually because he just fell down a slope)
	beq.s	TC_Local6					; (if not, branch)
	tst.w	obInertia(a0)			; and Tails is stopped, then...
	bne.s	TC_Local6					; (if not, branch)
	move.w	#8,(v_tailscpu).w	; => TailsCPU_Panic
TC_Local6:
	lea	(v_tracksonic).w,a1
	move.w	#$10,d1
	lsl.b	#2,d1
	addq.b	#4,d1
	move.w	(v_trackpos).w,d0
	sub.b	d1,d0
	move.w	(a1,d0.w),d2	; d2 = earlier x position of Sonic
	move.w	2(a1,d0.w),d3	; d3 = earlier y position of Sonic
	lea	(v_playerhistory).w,a1
	move.w	(a1,d0.w),d1	; d1 = earlier input of Sonic
	move.b	2(a1,d0.w),d4	; d4 = earlier obStatus of Sonic
	move.w	d1,d0
	btst	#5,obStatus(a0)	; is Tails pushing against something?
	beq.s	TC_Local7		; if not, branch
	btst	#5,d4		; was Sonic pushing against something?
	beq.w	TailsCPU_Normal_FilterAction_Part2 ; if not, branch elsewhere

; either Tails isn't pushing, or Tails and Sonic are both pushing
TC_Local7:	sub.w	obX(a0),d2
	beq.s	TailsCPU_Normal_Stand ; branch if Tails is already lined up horizontally with Sonic
	bpl.s	TailsCPU_Normal_FollowRight
	neg.w	d2

; Tails wants to go left because that's where Sonic is
; loc_1BD76: TailsCPU_Normal_FollowLeft:
	cmpi.w	#$10,d2
	blo.s	TC_Local8
	andi.w	#~(((btnL|btnR)<<8)|(btnL|btnR)),d1	; AND out Sonic's left/right input...
	ori.w	#(btnL<<8)|btnL,d1	; ...and give Tails his own
TC_Local8:
	tst.w	obInertia(a0)
	beq.s	TailsCPU_Normal_FilterAction
	btst	#0,obStatus(a0)
	beq.s	TailsCPU_Normal_FilterAction
	subq.w	#1,obX(a0)
	bra.s	TailsCPU_Normal_FilterAction
; ===========================================================================
; Tails wants to go right because that's where Sonic is
; loc_1BD98:
TailsCPU_Normal_FollowRight:
	cmpi.w	#$10,d2
	blo.s	TC_Local9
	andi.w	#~(((btnL|btnR)<<8)|(btnL|btnR)),d1	; AND out Sonic's left/right input
	ori.w	#(btnR<<8)|btnR,d1	; ...and give Tails his own
TC_Local9:
	tst.w	obInertia(a0)
	beq.s	TailsCPU_Normal_FilterAction
	btst	#0,obStatus(a0)
	bne.s	TailsCPU_Normal_FilterAction
	addq.w	#1,obX(a0)
	bra.s	TailsCPU_Normal_FilterAction
; ===========================================================================
; Tails is happy where he is
; loc_1BDBA:
TailsCPU_Normal_Stand:
	bclr	#0,obStatus(a0)
	move.b	d4,d0
	andi.b	#1,d0
	beq.s	TailsCPU_Normal_FilterAction
	bset	#0,obStatus(a0)

; Filter the action we chose depending on a few things
; loc_1BDCE:
TailsCPU_Normal_FilterAction:
	tst.b	(v_tailsjump).w
	beq.s	TC_Local10
	ori.w	#((btnB|btnC|btnA)<<8),d1
	btst	#1,obStatus(a0)
	bne.s	TailsCPU_Normal_SendAction
	move.b	#0,(v_tailsjump).w
TC_Local10:
	move.w	(v_framecount).w,d0
	andi.w	#$FF,d0
	beq.s	TC_Local11
	cmpi.w	#$40,d2
	bhs.s	TailsCPU_Normal_SendAction
TC_Local11:
	sub.w	obY(a0),d3
	beq.s	TailsCPU_Normal_SendAction
	bpl.s	TailsCPU_Normal_SendAction
	neg.w	d3
	cmpi.w	#$20,d3
	blo.s	TailsCPU_Normal_SendAction
; loc_1BE06:
TailsCPU_Normal_FilterAction_Part2:
	move.b	(v_framecount+1).w,d0
	andi.b	#$3F,d0
	bne.s	TailsCPU_Normal_SendAction
	cmpi.b	#id_Duck,obAnim(a0)
	beq.s	TailsCPU_Normal_SendAction
	ori.w	#((btnB|btnC|btnA)<<8)|(btnB|btnC|btnA),d1
	move.b	#1,(v_tailsjump).w

; Send the action we chose by storing it into player 2's input
; loc_1BE22:
TailsCPU_Normal_SendAction:
	move.w	d1,(v_tailsinput).w
	rts

; ===========================================================================
; Follow orders from controller 2
; and decrease the counter to when the CPU will regain control
; loc_1BE28:
TailsCPU_Normal_HumanControl:
	tst.w	(v_tailscontrol).w
	beq.s	TC_Local12	; don't decrease if it's already 0
	subq.w	#1,(v_tailscontrol).w
TC_Local12:
	rts

; ===========================================================================
; loc_1BE34:
TailsCPU_Despawn:
	move.w	#0,(v_tailscontrol).w
	move.w	#0,(v_tailsrespawn).w
	move.w	#2,(v_tailscpu).w	; => TailsCPU_Spawning
	move.b	#$81,$33(a0)
	move.b	#2,obStatus(a0)
	move.w	#$4000,obX(a0)
	move.w	#0,obY(a0)
	bsr.w Partner_RecoveryAnimation
	rts
; ===========================================================================
; sub_1BE66:
TailsCPU_CheckDespawn:
	tst.b	obRender(a0)
	bmi.s	TailsCPU_ResetRespawnTimer
	btst	#3,obStatus(a0)
	beq.s	TailsCPU_TickRespawnTimer

	moveq	#0,d0
	move.b	$41(a0),d0
	mulu.w #object_size,d0
	addi.l	#v_objspace,d0
	movea.l	d0,a3	; a3=object
	move.l	(v_tailsinteract).w,d0
	cmp.l	(a3),d0
	bne.s	BranchTo_TailsCPU_Despawn

; loc_1BE8C:
TailsCPU_TickRespawnTimer:
	addq.w	#1,(v_tailsrespawn).w
	cmpi.w	#$12C,(v_tailsrespawn).w
	blo.s	TailsCPU_UpdateObjInteract

BranchTo_TailsCPU_Despawn:
	bra.w	TailsCPU_Despawn
; ===========================================================================
; loc_1BE9C:
TailsCPU_ResetRespawnTimer:
	move.w	#0,(v_tailsrespawn).w
; loc_1BEA2:
TailsCPU_UpdateObjInteract:
	moveq	#0,d0
	move.b	$41(a0),d0
	mulu.w #object_size,d0
	addi.l	#v_objspace,d0
	movea.l	d0,a3	; a3=object
	move.l	(a3),(v_tailsinteract).w
	rts

; ===========================================================================
; AI State where Tails stops, drops, and spindashes in Sonic's direction
; ---------------------------------------------------------------------------
; loc_1BEB8:
TailsCPU_Panic:
	bsr.w	TailsCPU_CheckDespawn
	tst.w	(v_tailscontrol).w
	bne.w	return_1BF36
	tst.w	$42(a0)
	bne.s	return_1BF36
	tst.b	obSpinDash(a0)
	bne.s	TailsCPU_Panic_ChargingDash

	tst.w	obInertia(a0)
	bne.s	return_1BF36
	bclr	#0,obStatus(a0)
	move.w	obX(a0),d0
	sub.w	obX(a1),d0
	bcs.s	TC_Local13
	bset	#0,obStatus(a0)
TC_Local13:
	move.w	#(btnDn<<8)|btnDn,(v_tailsinput).w
	move.b	(v_framecount+1).w,d0
	andi.b	#$7F,d0
	beq.s	TailsCPU_Panic_ReleaseDash

	cmpi.b	#id_Duck,obAnim(a0)
	bne.s	return_1BF36
	move.w	#((btnDn|btnB|btnC|btnA)<<8)|(btnDn|btnB|btnC|btnA),(v_tailsinput).w
	rts
; ---------------------------------------------------------------------------
; loc_1BF0C:
TailsCPU_Panic_ChargingDash:
	move.w	#(btnDn<<8)|btnDn,(v_tailsinput).w
	move.b	(v_framecount+1).w,d0
	andi.b	#$7F,d0
	bne.s	TailsCPU_Panic_RevDash

; loc_1BF1C:
TailsCPU_Panic_ReleaseDash:
	move.w	#0,(v_tailsinput).w
	move.w	#6,(v_tailscpu).w	; => TailsCPU_Normal
	rts
; ---------------------------------------------------------------------------
; loc_1BF2A:
TailsCPU_Panic_RevDash:
	andi.b	#$1F,d0
	bne.s	return_1BF36
	ori.w	#((btnB|btnC|btnA)<<8)|(btnB|btnC|btnA),(v_tailsinput).w

return_1BF36:
	rts

; Both characters use the same catch-up motion; Sonic returns curled up.
Partner_RecoveryAnimation:
        move.b #32,obAnim(a0)
        jsr (Combi_TestTails).l
        bne.s @done
        move.b #id_Roll,obAnim(a0)
@done:
        rts
