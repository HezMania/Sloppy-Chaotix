; ---------------------------------------------------------------------------
; Subroutine to	pause the game
; ---------------------------------------------------------------------------

; ||||||||||||||| S U B	R O U T	I N E |||||||||||||||||||||||||||||||||||||||


PauseGame:
		nop	
		tst.b	(v_lives).w	; do you have any lives	left?
		beq.s	Unpause		; if not, branch
		tst.w	(f_pause).w	; is game already paused?
		bne.s	Pause_StopGame	; if yes, branch
		btst	#bitStart,(v_jpadpress1).w ; is Start button pressed?
		beq.s	Pause_DoNothing	; if not, branch

Pause_StopGame:
        jsr (BPN_PauseBarrier).l
		move.w	#1,(f_pause).w	; freeze time

		bsr.w S3K_PauseMusic

Pause_Loop:
		move.b	#$10,(v_vbla_routine).w
		bsr.w	WaitForVBla
        btst #bitA,(v_jpadpress1).w
        bne.w Pause_BackToWorld
        btst #bitB,(v_jpadpress1).w
        bne.w Pause_BackToTitle
        tst.b (f_slomocheat).w
        beq.s Pause_ChkStart
        btst #bitC,(v_jpadhold1).w
        bne.s Pause_SlowMo

Pause_ChkStart:
		btst	#bitStart,(v_jpadpress1).w ; is Start button pressed?
		beq.s	Pause_Loop	; if not, branch

Pause_EndMusic:

		bsr.w S3K_ResumeMusic

Unpause:
        jsr (BPN_PauseResume).l
		move.w	#0,(f_pause).w	; unpause the game

Pause_DoNothing:
		rts	
; ===========================================================================

Pause_SlowMo:
		move.w	#1,(f_pause).w

		bsr.w S3K_ResumeMusic
		rts	
; End of function PauseGame

; Navigation is a cold exit: PauseGame has exactly one caller, the main level
; loop. Discard its return PC, then return GM_Level to MainGameLoop so no old
; player/object update can complete a stage after the paused quit request.
Pause_BackToWorld:
        bsr.w Pause_RequestWorld
        bra.s Pause_LeaveLevel
Pause_BackToTitle:
        jsr (BPN_SceneBarrier).l
        clr.b (v_egg_encounter).w
        clr.w (v_world_pending).w
        clr.b (v_world_active).w
        move.b #id_Title,(v_gamemode).w
        clr.w (f_restart).w
Pause_LeaveLevel:
        jsr (Super_Revert).l
        bclr #1,(BPN_DebugResume).w
        bsr.w S3K_ResumeMusic
        clr.w (f_pause).w
        clr.w (v_debuguse).w
        clr.b (v_lastlamp).w
        clr.w (f_demo).w
        clr.b (v_jpadpress1).w
        addq.l #4,sp
        rts

; Abort the visit without advancing attraction progress or time of day.
; Commit the destination only when the next GM_Level starts.
Pause_RequestWorld:
        jsr (BPN_SceneBarrier).l
        clr.b (v_egg_encounter).w
        move.w #id_WORLD*$100,(v_world_pending).w
        move.b #2,(v_world_active).w
        move.b #id_Level,(v_gamemode).w
        move.w #1,(f_restart).w
        rts
