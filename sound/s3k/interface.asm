; 68000 interface to the S3K Z80 driver. Preserve Sonic 1 game sound IDs.
; Z80 writes are atomic with respect to interrupts and wait for bus ownership.
UpdateMusic:
		rts ; Sequencing now runs on the Z80's own vertical interrupt.

PlaySound:
		movem.l d0-d1/a0-a1,-(sp)
        jsr (Super_MusicOverride).l
		lea (z80_ram+S3K_zMusicNumber).l,a0
		bra.s S3K_SoundRequest
PlaySound_Special:
		movem.l d0-d1/a0-a1,-(sp)
		lea (z80_ram+S3K_zSFXNumber0).l,a0
		bra.s S3K_SoundRequest
PlaySound_Unused:
		movem.l d0-d1/a0-a1,-(sp)
		lea (z80_ram+S3K_zSFXNumber1).l,a0
S3K_SoundRequest:
		move.w sr,-(sp)
		ori.w #$700,sr
		stopZ80
		waitZ80
		cmpi.b #bgm_Speedup,d0
		beq.s @speedup
		cmpi.b #bgm_Slowdown,d0
		beq.s @slowdown
		andi.w #$FF,d0
		lea S3K_CommandMap(pc),a1
		move.b (a1,d0.w),d1
		beq.s @done
		move.b d1,(a0)
		bra.s @done
@speedup:
		move.b #3,(z80_ram+S3K_zTempoSpeedupSave).l
		cmpi.b #7,(z80_ram+S3K_zFadeToPrevFlag).l ; 1-up keeps its own normal tempo
		beq.s @done
		move.b #3,(z80_ram+S3K_zTempoSpeedup).l
		bra.s @done
@slowdown:
		clr.b (z80_ram+S3K_zTempoSpeedup).l
		clr.b (z80_ram+S3K_zTempoSpeedupSave).l ; expiry during a 1-up must also update its return state
@done:
		startZ80
		move.w (sp)+,sr
		movem.l (sp)+,d0-d1/a0-a1
		rts

S3K_PauseMusic:
		move.w sr,-(sp)
		ori.w #$700,sr
		stopZ80
		waitZ80
		move.b #1,(z80_ram+S3K_zPauseFlag).l
		startZ80
		move.w (sp)+,sr
		rts
S3K_ResumeMusic:
		move.w sr,-(sp)
		ori.w #$700,sr
		stopZ80
		waitZ80
		move.b #$80,(z80_ram+S3K_zPauseFlag).l
		startZ80
		move.w (sp)+,sr
		rts

; External native commands remain stable; only the Z80 SFX range moved.
S3K_CommandMap:
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$01,$02,$03,$04,$05,$06,$07,$08,$09,$0A,$0B,$0C,$0D,$0E,$0F
		dc.b $10,$11,$12,$13,$14,$15,$16,$17,$18,$19,$1A,$1B,$1C,$1D,$1E,$1F
		dc.b $42,$43,$44,$45,$46,$47,$48,$49,$4A,$4B,$4C,$4D,$4E,$4F,$50,$51
		dc.b $52,$53,$54,$55,$56,$40,$58,$59,$5A,$5B,$5C,$5D,$5E,$5F,$60,$61
		dc.b $62,$63,$64,$65,$66,$67,$68,$69,$6A,$6B,$6C,$6D,$6E,$6F,$41,$71
		dc.b $72,$73,$74,$00,$20,$21,$22,$23,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $E1,$FF,$00,$00,$E2,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
		dc.b $00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00,$00
