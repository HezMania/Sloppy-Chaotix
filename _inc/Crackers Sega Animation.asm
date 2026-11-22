; Ported from scrackers-disasm-main/main.asm, SEGA animation and LZSS decoder.
CS_Sega_InitializeAnimation:
		tst.b	(v_jpadhold1).w		; is start button held?
		bpl.s	CS_Sega_ChooseAnimation		; if not, branch
		move.w	#$14,(cs_state).w		; go to title

CS_Sega_ChooseAnimation:
		move.w	(cs_animation).w,d0
		jmp	CS_Sega_AnimationTable(pc,d0.w)

CS_Sega_AnimationTable:
		bra.w	CS_Sega_MainAnimation		; $00
		bra.w	CS_Sega_AltAnimation		; $04
; ===========================================================================
; ---------------------------------------------------------------------------
; Sega Screen palette cycling startup routine
; ---------------------------------------------------------------------------

CS_SegaPaletteStart:
		tst.b	(v_jpadhold1).w
		bpl.s	CS_SegaPaletteStart_cycling
		move.w	#$14,(cs_state).w

CS_SegaPaletteStart_cycling:
		subq.w	#1,(cs_animstep).w
		bne.w	Crackers_Return
		moveq	#64-1,d0
		moveq	#64-1,d1
		moveq	#0,d2
		move.w	(cs_plane_a).w,d3
		jsr	(Crackers_ClearPlane).l
		moveq	#64-1,d0
		moveq	#64-1,d1
		moveq	#0,d2
		move.w	(cs_plane_b).w,d3
		jsr	(Crackers_ClearPlane).l
		move.w	#0,(cs_animstep).w	; clear colour number
		move.w	(v_pal_dry+4).w,(cs_timer).w		; save first colour to storage
		move.w	#cWhite,(v_pal_dry+4).w		; save white to colour palette
		sfx sfx_Sega,0,1,1
		addq.w	#4,(cs_state).w		; increase sub mode
		rts
; ===========================================================================
; ---------------------------------------------------------------------------
; Sega Screen palette cycling routine
; ---------------------------------------------------------------------------

CS_SegaPaletteCycle:
		tst.b	(v_jpadhold1).w
		bpl.s	CS_SegaPaletteCycle_do_cycle
		move.w	#$14,(cs_state).w

CS_SegaPaletteCycle_do_cycle:
		lea	(v_pal_dry+4).w,a0			; load palette address to a0
		move.w	(cs_animstep).w,d0	; load current colour number to d0
		add.w	d0,d0				; double it
		adda.w	d0,a0				; add to colour palette location
		move.w	(cs_timer).w,(a0)+		; reload original colour from storage
		move.w	(a0),(cs_timer).w		; save next current colour to storage
		move.w	#cWhite,(a0)			; save white to colour palette
		addq.w	#1,(cs_animstep).w	; increase colour number to next colour
		cmpi.w	#$C,(cs_animstep).w	; has colour number finished at C?
		bne.w	Crackers_Return			; if not, branch to return
		move.w	#$40,(cs_animstep).w	; set colour number to 40
		addq.w	#4,(cs_state).w		; increase sub mode
		rts
; ===========================================================================
; ---------------------------------------------------------------------------
;
; ---------------------------------------------------------------------------

CS_Sega_Shine:
        tst.b (v_jpadhold1).w
        bmi.s CS_Sega_GotoTitle
        subq.w #1,(cs_animstep).w
        bpl.w Crackers_Return
CS_Sega_GotoTitle:
        bsr.w Crackers_FadeOut
        move.b #id_Title,(v_gamemode).w
        rts

CS_SegaScrn_CheckRegion:
		move.b	(z80_version).l,d0		; load region version number
		rol.b	#2,d0				; roll left 2 bits
		andi.w	#2,d0				; get only the original 1st bit that was in version number
		move.w	CS_SegaTM_Palette(pc,d0.w),(v_pal_dry+$1E).w ; color a specific part of the palette depending on if you have a domestic or overseas model
		rts
; ---------------------------------------------------------------------------

CS_SegaTM_Palette:
		dc.w	cBlack,cWhite
; ===========================================================================
; ---------------------------------------------------------------------------
;
; ---------------------------------------------------------------------------

CS_loc_662A:
		lea	(vdp_data_port).l,a3
		movea.l	a4,a5

CS_loc_6632:
		movea.l	a5,a6
		adda.w	(cs_plane_a).w,a6
		subq.w	#6,a6
		jsr	(CS_sub_6F26).l
		disable_ints
		move.l	d0,4(a3)
		move.w	d6,d5
		move.w	#$8100,d0

CS_loc_664E:
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		dbf	d5,CS_loc_664E

		movea.l	a5,a6
		adda.w	(cs_plane_b).w,a6
		subq.w	#6,a6
		jsr	(CS_sub_6F26).l
		move.l	d0,4(a3)
		move.w	d6,d5
		move.w	#$8100,d0

CS_loc_667A:
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		move.b	(a0)+,d0
		move.w	d0,(a3)
		dbf	d5,CS_loc_667A

		enable_ints
		adda.w	d4,a5
		dbf	d7,CS_loc_6632

		rts
; ---------------------------------------------------------------------------

CS_loc_669A:
		movea.l	a4,a6
		adda.w	(cs_plane_a).w,a6
		subq.w	#8,a6

CS_loc_66A2:
		move.w	#$80F,d2
		lea	(vdp_data_port).l,a3

CS_loc_66AC:
		jsr	(CS_sub_6F26).l
		disable_ints
		move.l	d0,4(a3)
		move.w	d6,d5
		moveq	#0,d0
		move.l	d0,(a3)
		move.l	d0,(a3)

CS_loc_66C2:
		move.l	(a0)+,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		dbf	d5,CS_loc_66C2

		moveq	#0,d0
		move.l	d0,(a3)
		move.l	d0,(a3)
		enable_ints
		adda.w	d4,a6
		dbf	d7,CS_loc_66AC

		rts
; ---------------------------------------------------------------------------

CS_loc_6728:
		move.w	#$80F,d2
		lea	(vdp_data_port).l,a3
		movea.l	a4,a6
		adda.w	(cs_plane_a).w,a6

CS_loc_6738:
		jsr	(CS_sub_6F26).l
		disable_ints
		move.l	d0,4(a3)
		movea.l	a0,a1
		move.w	d6,d5

CS_loc_674A:
		move.l	(a1)+,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		dbf	d5,CS_loc_674A

		adda.w	d4,a6
		jsr	(CS_sub_6F26).l
		move.l	d0,4(a3)
		move.w	d6,d5

CS_loc_67BC:
		move.l	(a0)+,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		rol.l	#4,d1
		move.l	d1,d0
		move.w	d2,d0
		rol.l	#4,d0
		move.w	d0,(a3)
		move.w	d0,(a3)
		dbf	d5,CS_loc_67BC

		enable_ints
		adda.w	d4,a6
		dbf	d7,CS_loc_6738

		rts
; ===========================================================================
; ---------------------------------------------------------------------------
; this section maps the "SEGA" large letters on screen correctly
; ---------------------------------------------------------------------------

CS_Sega_MapTiles:
		lea	(vdp_data_port).l,a3		; load VDP address to a3
		moveq	#($200)/32-1,d7	; set repeat times
		disable_ints				; set the stack register (Stopping VBlank)
		locVRAM $F0*32,vdp_control_port-vdp_data_port(a3) ; set VDP to VRAM write mode
		moveq	#0,d0

; this is to set the art in such a way that each tile represents 1 pixel on screen
; (Repeats for pixel values 0 to F)

CS_DumpTileSizedPixel:
	rept 8
		move.l	d0,(a3)				; set value to VRAM
	endr
		addi.l	#$11111111,d0			; increase all nybbles by 1
		dbf	d7,CS_DumpTileSizedPixel		; repeat 10 times

		moveq	#0,d2
		moveq	#$10-1,d7			; set d7 repeat times

; this is to set the art in such a way that each tile represents 1/4 of a pixel on screen
; (Repeats for pixel values 0 to F [x 4 as there are 4 pixels in 1 tile])

CS_loc_6860:
		moveq	#0,d1
		moveq	#$10-1,d6			; set d6 repeat times

CS_loc_6864:
		move.l	d2,d0				; copy value 2 to d0
		move.w	d1,d0				; copy value 1 to d0
		move.l	d0,(a3)				; set values to VRAM
		move.l	d0,(a3)
		move.l	d0,(a3)
		move.l	d0,(a3)
		moveq	#0,d0				; clear end word of d0
		move.l	d0,(a3)				; set values to VRAM
		move.l	d0,(a3)
		move.l	d0,(a3)
		move.l	d0,(a3)
		addi.w	#$1111,d1			; increase all nybbles in value 1 by 1
		dbf	d6,CS_loc_6864			; repeat 10 times

		addi.l	#$11110000,d2			; increase all nybbles in value 2 by 1
		dbf	d7,CS_loc_6860			; repeat 10 times

		enable_ints				; set the stack register
		lea	Crackers_SegaArt(pc),a0		; load Crackers compressed Sega logo art address to a0
		lea	($FF0200&$FFFFFF).l,a1		; load Ram address to dump, to a1
		jsr	(CS_CracDec).l			; decompress the art and dump
; ---------------------------------------------------------------------------
; this part virtually copies the Sega art to a second location
; first location for Large SEGA letters, second location for small letters
; ---------------------------------------------------------------------------
		lea	($FF0200&$FFFFFF).l,a0		; load dumped art location to a0
		lea	($FF0A00&$FFFFFF).l,a1		; load second art location to a1
		move.l #$48000000,(a1)+			; set VDP settings first to second art location
		move.w	#$40,(a1)+			; then set repeat times to it
		moveq	#4-1,d6				; set repeat times

CS_loc_68B8:
		moveq	#($200)/$10-1,d7

CS_loc_68BA:
		move.l	(a0)+,(a1)+
		move.l	(a0)+,$7C(a1)
		move.l	(a0)+,$FC(a1)
		move.l	(a0)+,$17C(a1)
		dbf	d7,CS_loc_68BA

		lea	$180(a1),a1
		dbf	d6,CS_loc_68B8

		lea	($FF0A00&$FFFFFF).l,a1
		jsr	(CS_SegaToVDP).l
		lea	($FF0200&$FFFFFF).l,a0
		lea	($FF0A00&$FFFFFF).l,a1
		moveq	#$80-1,d6

CS_loc_68EE:
		moveq	#($20)/4-1,d7

CS_loc_68F0:
		move.w	(a0)+,d0
		move.w	d0,d1
		move.w	d0,-(sp)
		move.b	(sp)+,d0
		ror.b	#4,d0
		ror.w	#4,d0
		swap	d0
		move.w	d1,d0
		lsl.w	#8,d0
		move.b	d1,d0
		ror.b	#4,d0
		ror.w	#4,d0
		move.l	d0,(a1)+
		move.l	d0,$1C(a1)
		dbf	d7,CS_loc_68F0

		lea	32(a1),a1
		dbf	d6,CS_loc_68EE

		lea	($FF0A00&$FFFFFF).l,a0
		lea	($FF2A00&$FFFFFF).l,a1
		move.l #$40000001,(a1)+
		move.w	#$100,(a1)+
		moveq	#8-1,d6

CS_loc_6932:
		moveq	#$20-1,d7

CS_loc_6934:
		move.l	(a0)+,(a1)+
		move.l	(a0)+,$7C(a1)
		move.l	(a0)+,$FC(a1)
		move.l	(a0)+,$17C(a1)
		move.l	(a0)+,$1FC(a1)
		move.l	(a0)+,$27C(a1)
		move.l	(a0)+,$2FC(a1)
		move.l	(a0)+,$37C(a1)
		dbf	d7,CS_loc_6934

		lea	$380(a1),a1
		dbf	d6,CS_loc_6932

		lea	($FF2A00&$FFFFFF).l,a1
		jmp	(CS_SegaToVDP).l
; End of function CS_Sega_MapTiles

; ---------------------------------------------------------------------------

CS_Sega_MainAnimation:
		subq.w	#1,(cs_timer).w
		bne.w	Crackers_Return
		addq.w	#4,(cs_animstep).w
		move.w	(cs_animstep).w,d0

CS_Sega_MainAnimation_submodes:
		jmp	CS_Sega_MainAnimation_submodes(pc,d0.w)
; ---------------------------------------------------------------------------
		bra.w	CS_loc_69D2			; $00
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A36			; $04
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A88			; $08
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6AE6			; $0C
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6B70			; $10
; ---------------------------------------------------------------------------
		bra.w	CS_loc_69EC			; $14
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A3E			; $18
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A94			; $1C
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6AF0			; $20
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6B7C			; $24
; ---------------------------------------------------------------------------
		bra.w	CS_loc_69F4			; $28
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A46			; $2C
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6AA0			; $30
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6AFA			; $34
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6B88			; $38
; ---------------------------------------------------------------------------
		bra.w	CS_loc_69FC			; $3C
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6A4E			; $40
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6AAC			; $44
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6B04			; $48
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6B94			; $4C
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6BD8			; $50
; ---------------------------------------------------------------------------

CS_loc_69D2:
		move.w	#$8174,(vdp_control_port).l
		move.w	#$8174,(v_vdp_buffer1).w
		bsr.w	CS_SegaScrn_CheckRegion
		lea	($FF0200&$FFFFFF+$80).l,a0
		bra.s	CS_loc_6A02
; ---------------------------------------------------------------------------

CS_loc_69EC:
		lea	($FF0400&$FFFFFF+$80).l,a0
		bra.s	CS_loc_6A02
; ---------------------------------------------------------------------------

CS_loc_69F4:
		lea	($FF0600&$FFFFFF+$80).l,a0
		bra.s	CS_loc_6A02
; ---------------------------------------------------------------------------

CS_loc_69FC:
		lea	($FF0800&$FFFFFF+$80).l,a0

CS_loc_6A02:
		move.w	#8,(cs_timer).w
		lea	(v_spritetablebuffer).w,a1
		clr.l	(a1)+
		move.w	#$FFA0,(cs_hscroll).w
		move.w	#$FFA0,(cs_hscroll+2).w
		move.w	#$18,(cs_vscroll).w
		move.w	#$14,(cs_vscroll+2).w
		lea	(0).w,a4			; position of tilemap
		move.w	#$80,d4
		moveq	#3,d6
		moveq	#$F,d7
		bra.w	CS_loc_6728
; ---------------------------------------------------------------------------

CS_loc_6A36:
		lea	($FF0200&$FFFFFF).l,a0
		bra.s	CS_loc_6A54
; ---------------------------------------------------------------------------

CS_loc_6A3E:
		lea	($FF0400&$FFFFFF).l,a0
		bra.s	CS_loc_6A54
; ---------------------------------------------------------------------------

CS_loc_6A46:
		lea	($FF0600&$FFFFFF).l,a0
		bra.s	CS_loc_6A54
; ---------------------------------------------------------------------------

CS_loc_6A4E:
		lea	($FF0800&$FFFFFF).l,a0

CS_loc_6A54:
		move.w	#4,(cs_timer).w
		lea	(v_spritetablebuffer).w,a1
		clr.l	(a1)+
		move.w	#$FFA0,(cs_hscroll).w
		move.w	#$FFA0,(cs_hscroll+2).w
		move.w	#$18,(cs_vscroll).w
		move.w	#$14,(cs_vscroll+2).w
		lea	($20).w,a4			; position of tilemap
		move.w	#$80,d4
		moveq	#3,d6
		moveq	#$1F,d7
		bra.w	CS_loc_669A
; ---------------------------------------------------------------------------

CS_loc_6A88:
		lea	($FF0200&$FFFFFF).l,a0
		move.w	#$FFA0,d0
		bra.s	CS_loc_6AB6
; ---------------------------------------------------------------------------

CS_loc_6A94:
		lea	($FF0400&$FFFFFF).l,a0
		move.w	#$FFB0,d0
		bra.s	CS_loc_6AB6
; ---------------------------------------------------------------------------

CS_loc_6AA0:
		lea	($FF0600&$FFFFFF).l,a0
		move.w	#$FFC0,d0
		bra.s	CS_loc_6AB6
; ---------------------------------------------------------------------------

CS_loc_6AAC:
		lea	($FF0800&$FFFFFF).l,a0
		move.w	#$FFD0,d0

CS_loc_6AB6:
		move.w	#4,(cs_timer).w
		lea	(v_spritetablebuffer).w,a1
		clr.l	(a1)+
		move.w	d0,(cs_hscroll).w
		move.w	d0,(cs_hscroll+2).w
		move.w	#$118,(cs_vscroll).w
		move.w	#$114,(cs_vscroll+2).w
		lea	($1430).w,a4			; position of tilemap
		move.w	#$80,d4
		moveq	#3,d6
		moveq	#$F,d7
		bra.w	CS_loc_662A
; ---------------------------------------------------------------------------

CS_loc_6AE6:
		move.w	#$200,d7
		move.w	#$E0,d0
		bra.s	CS_loc_6B0C
; ---------------------------------------------------------------------------

CS_loc_6AF0:
		move.w	#$240,d7
		move.w	#$F0,d0
		bra.s	CS_loc_6B0C
; ---------------------------------------------------------------------------

CS_loc_6AFA:
		move.w	#$280,d7
		move.w	#$110,d0
		bra.s	CS_loc_6B0C
; ---------------------------------------------------------------------------

CS_loc_6B04:
		move.w	#$2C0,d7
		move.w	#$120,d0

CS_loc_6B0C:
		move.w	#4,(cs_timer).w
		move.w	#$A0,(cs_hscroll).w
		move.w	#$A0,(cs_hscroll+2).w
		move.w	#$118,(cs_vscroll).w
		move.w	#$114,(cs_vscroll+2).w
		lea	(v_spritetablebuffer).w,a0
		move.l	#$C80F01,(a0)+
		move.w	d7,(a0)+
		move.w	d0,(a0)+
		addi.w	#$10,d7
		move.l	#$C80F02,(a0)+
		move.w	d7,(a0)+
		addi.w	#$20,d0
		move.w	d0,(a0)+
		addi.w	#$10,d7
		move.l	#$E80F03,(a0)+
		move.w	d7,(a0)+
		subi.w	#$20,d0
		move.w	d0,(a0)+
		addi.w	#$10,d7
		move.l	#$E80F04,(a0)+
		move.w	d7,(a0)+
		addi.w	#$20,d0
		move.w	d0,(a0)
		rts
; ---------------------------------------------------------------------------

CS_loc_6B70:
		move.l	#$4000EF,d7
		lea	(v_spritetablebuffer+$20).w,a0
		bra.s	CS_loc_6B9E
; ---------------------------------------------------------------------------

CS_loc_6B7C:
		move.l	#$500105,d7
		lea	(v_spritetablebuffer+$28).w,a0
		bra.s	CS_loc_6B9E
; ---------------------------------------------------------------------------

CS_loc_6B88:
		move.l	#$60011B,d7
		lea	(v_spritetablebuffer+$30).w,a0
		bra.s	CS_loc_6B9E
; ---------------------------------------------------------------------------

CS_loc_6B94:
		move.l	#$700135,d7
		lea	(v_spritetablebuffer+$38).w,a0

CS_loc_6B9E:
		move.w	#4,(cs_timer).w
		move.w	#$A0,(cs_hscroll).w
		move.w	#$A0,(cs_hscroll+2).w
		move.w	#$118,(cs_vscroll).w
		move.w	#$114,(cs_vscroll+2).w
		move.w	#$D8,(a0)+
		addq.l	#2,a0
		move.l	d7,(a0)
		lea	(v_spritetablebuffer).w,a0
		clr.w	(a0)
		addq.l	#8,a0
		clr.w	(a0)
		addq.l	#8,a0
		clr.w	(a0)
		addq.l	#8,a0
		clr.w	(a0)
		rts
; ---------------------------------------------------------------------------

CS_loc_6BD8:
		lea	(v_spritetablebuffer).w,a0
		move.l	$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	$20(a0),(a0)+
		move.l	$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	$20(a0),(a0)+
		move.l	$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	$20(a0),(a0)+
		move.l	$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	$20(a0),(a0)
		move.w	#$10,(cs_animstep).w
		addq.w	#4,(cs_state).w
		rts
; ---------------------------------------------------------------------------

CS_Sega_AltAnimation:
		move.w	(cs_animstep).w,d0
		jmp	CS_Sega_AltAnimation_submodes(pc,d0.w)
; ---------------------------------------------------------------------------

CS_Sega_AltAnimation_submodes:
		bra.w	CS_SegaAlt_Setup			; $00
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6CFC			; $04
; ---------------------------------------------------------------------------
		bra.w	CS_SegaAlt_Scroll			; $08
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6CFC			; $0C
; ---------------------------------------------------------------------------
		bra.w	CS_SegaAlt_SmallScroll		; $10
; ---------------------------------------------------------------------------
		bra.w	CS_loc_6DDC			; $14
; ---------------------------------------------------------------------------
		bra.w	CS_SegaAlt_ClumpTogether		; $18
; ---------------------------------------------------------------------------
		bra.w	CS_SegaAlt_Shine			; $1C
; ---------------------------------------------------------------------------

CS_SegaAlt_Setup:
		move.w	#$9003,(vdp_control_port).l
		move.w	#$9003,(cs_vdp90).w
		lea	(vdp_data_port).l,a3
		movea.w	(cs_plane_a).w,a6
		lea	$BE(a6),a6
		move.l	#$A0F1A0F1,d2
		disable_ints
		moveq	#$20-1,d7

CS_loc_6C70:
		jsr	(CS_sub_6F26).l
		move.l	d0,4(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		adda.w	#$100,a6
		dbf	d7,CS_loc_6C70

		enable_ints
		addq.w	#4,(cs_animstep).w
		move.w	#$20,(cs_timer).w
		move.w	#$F8,(cs_hscroll).w
		move.w	#$18,(cs_vscroll).w
		move.w	#$F8,(cs_hscroll+2).w
		move.w	#$18,(cs_vscroll+2).w
		lea	($FF0200&$FFFFFF).l,a0
		movea.w	(cs_plane_a).w,a6
		bsr.w	CS_sub_6CF0
		lea	($FF0400&$FFFFFF).l,a0
		movea.w	(cs_plane_b).w,a6
		lea	$2C(a6),a6
		bsr.w	CS_sub_6CF0
		lea	($FF0600&$FFFFFF).l,a0
		movea.w	(cs_plane_a).w,a6
		lea	$58(a6),a6
		bsr.w	CS_sub_6CF0
		lea	($FF0800&$FFFFFF).l,a0
		movea.w	(cs_plane_b).w,a6
		lea	$8C(a6),a6
		; fall into CS_sub_6CF0

; =============== S U B	R O U T	I N E =======================================


CS_sub_6CF0:
		move.w	#$100,d4
		moveq	#3,d6
		moveq	#$1F,d7
		bra.w	CS_loc_66A2
; ---------------------------------------------------------------------------

CS_loc_6CFC:
		move.w	#$8174,(vdp_control_port).l
		move.w	#$8174,(v_vdp_buffer1).w
		subi.w	#$10,(cs_hscroll).w
		subi.w	#$10,(cs_hscroll+2).w
		subq.w	#1,(cs_timer).w
		bne.s	CS_loc_6CFC_return
		addq.w	#4,(cs_animstep).w

CS_loc_6CFC_return:
		rts
; ---------------------------------------------------------------------------

CS_SegaAlt_Scroll:
		lea	(vdp_data_port).l,a3
		moveq	#0,d2
		movea.w	(cs_plane_a).w,a6
		lea	$BE(a6),a6
		disable_ints
		moveq	#$20-1,d7

CS_loc_6D38:
		jsr	(CS_sub_6F26).l
		move.l	d0,4(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		move.l	d2,(a3)
		adda.w	#$100,a6
		dbf	d7,CS_loc_6D38

		enable_ints
		subi.w	#$10,(cs_hscroll).w
		subi.w	#$10,(cs_hscroll+2).w
		addq.w	#4,(cs_animstep).w
		move.w	#$20,(cs_timer).w
		rts
; ---------------------------------------------------------------------------

CS_SegaAlt_SmallScroll:
		bsr.w	CS_SegaScrn_CheckRegion
		disable_ints
		moveq	#64-1,d0
		moveq	#64-1,d1
		moveq	#0,d2
		move.w	(cs_plane_a).w,d3
		jsr	(Crackers_ClearPlane).l
		moveq	#64-1,d0
		moveq	#64-1,d1
		moveq	#0,d2
		move.w	(cs_plane_b).w,d3
		jsr	(Crackers_ClearPlane).l
		enable_ints
		lea	(CS_SegaAlt_SmallScroll_sprite_positions).l,a0
		lea	(v_spritetablebuffer).w,a1
	rept 8
		move.l	(a0)+,(a1)+
	endr
		addq.w	#4,(cs_animstep).w
		move.w	#$20,(cs_timer).w
		rts
; ---------------------------------------------------------------------------
CS_SegaAlt_SmallScroll_sprite_positions:
		dc.l $D80F01
		dc.l $40FFEF
		dc.l $D80F02
		dc.l $500005
		dc.l $D80F03
		dc.l $60001B
		dc.l $D80F00
		dc.l $700035
; ---------------------------------------------------------------------------

CS_loc_6DDC:
		addq.w	#8,(v_spritetablebuffer+6).w
		addq.w	#8,(v_spritetablebuffer+$E).w
		addq.w	#8,(v_spritetablebuffer+$16).w
		addq.w	#8,(v_spritetablebuffer+$1E).w
		subq.w	#1,(cs_timer).w
		bne.s	CS_loc_6DDC_return
		addq.w	#4,(cs_animstep).w
		move.w	#$21,(cs_timer).w

CS_loc_6DDC_return:
		rts
; ---------------------------------------------------------------------------

CS_SegaAlt_ClumpTogether:
		subq.w	#1,(cs_timer).w
		beq.s	CS_loc_6E40
		move.w	(cs_timer).w,d0
		move.w	d0,d1
		andi.w	#3,d1
		bne.s	CS_SegaAlt_ClumpTogether_return
		andi.w	#$1C,d0
		lea	(CS_byte_6E46).l,a0
		adda.w	d0,a0
		lea	(v_spritetablebuffer+6).w,a1
		move.b	(a0)+,d0
		ext.w	d0
		add.w	d0,(a1)
		move.b	(a0)+,d0
		ext.w	d0
		add.w	d0,8(a1)
		move.b	(a0)+,d0
		ext.w	d0
		add.w	d0,$10(a1)
		move.b	(a0)+,d0
		ext.w	d0
		add.w	d0,$18(a1)

CS_SegaAlt_ClumpTogether_return:
		rts
; ---------------------------------------------------------------------------

CS_loc_6E40:
		addq.w	#4,(cs_animstep).w
		rts
; ---------------------------------------------------------------------------
CS_byte_6E46:
		dc.b 0, 0, 0, 0
		dc.b $FE,$FF,$FF,0
		dc.b $FE,$FE,$FF,$FF
		dc.b $FE,$FF,$FF,0
		dc.b $FE,$FE,$FF,$FF
		dc.b 0, 0, 0, 0
		dc.b 2, 2, 2, 2
		dc.b 6, 4, 2, 0
		even
; ---------------------------------------------------------------------------

CS_SegaAlt_Shine:
		lea	(v_spritetablebuffer+$20).w,a0
		move.l	-$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	-$20(a0),(a0)+
		move.l	-$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	-$20(a0),(a0)+
		move.l	-$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	-$20(a0),(a0)+
		move.l	-$20(a0),d0
		move.b	3(a0),d0
		move.l	d0,(a0)+
		move.l	-$20(a0),(a0)
		move.b	#4,-$21(a0)
		move.w	#$10,(cs_animstep).w
		addq.w	#4,(cs_state).w
		rts
; ---------------------------------------------------------------------------

CS_sub_6F26:
		move.w	a6,d0
		lsl.l	#2,d0
		lsr.w	#2,d0
		ori.w	#$4000,d0
		swap	d0
		andi.w	#3,d0
		rts
; End of function CS_sub_6F26


; ===========================================================================
; ---------------------------------------------------------------------------
; subroutine to dump Sega Tile Data to VDPs VRAM
; ---------------------------------------------------------------------------

CS_SegaToVDP:
		move.l	(a0)+,d0			; load VDP settings to d0
		move.w	(a0)+,d7			; load no of repeats to d7
		lea	(vdp_data_port).l,a5		; load VDP address to a5
		move.w	sr,-(sp)			; move sr to stack pointer
		disable_ints				; set the stack register (Stopping VBlank)
		move.l	d0,4(a5)			; set VDP settings to VDP

CS_SegatoVDPRep:
	rept 8
		move.l	(a0)+,(a5)			; dump data to VRAM
	endr
		dbf	d7,CS_SegatoVDPRep			; repeat

		rte
; ===========================================================================

; ---------------------------------------------------------------------------
; Crackers Decompression Algorithm
; An LZSS variation with a pretty small window
; ---------------------------------------------------------------------------

; Usage:
; a0 = compressed data
; a1 = RAM to decompress to

CS_CracDec:
		movem.l	d1-d7/a2,-(sp)			; save registers d1 to d7 and a2.
		move.w	(a0)+,d7			; get first word and move it into d7
		move.w	d7,d2				; move first word value to d2
		andi.w	#$3FFF,d7			; AND first word by $3FFF
		eor.w	d7,d2				; XOR the AND'd word with the original word, resulting in 0 for d2 if $3FFF or below
		rol.w	#2,d2				; bit rotate d2 left twice (multiply by 4 and wrap around)
		moveq	#4,d1				; set d1 to 4
		sub.w	d2,d1				; subtract d2 from d1 (redundant if d2 = 0)
		moveq	#1,d2				; set d2 to 1
		lsl.w	d1,d2				; logical shift left d2 by d1
		subq.w	#1,d2				; subtract 1 from d2

CS_loc_8856:
		move.b	(a0)+,d5			; get next byte and move it into d5
		moveq	#8-1,d6				; set loop count to 8

CS_loc_885A:
		add.b	d5,d5				; multiply byte by 2
		bcs.w	CS_loc_8870			; if carry set is enabled or lower than the byte we just multiplied, branch
		move.b	(a0)+,(a1)+			; move bytes to the RAM buffer
		dbf	d6,CS_loc_885A			; loop 8 times
		dbf	d7,CS_loc_8856			; loop by the AND'd first word value
		movem.l	(sp)+,d1-d7/a2			; restore registers d1 to d7 and a2.
		rts					; return

CS_loc_8870:
		moveq	#0,d3				; clear entirety of d3
		move.b	(a0)+,d3			; get next byte and move it into d3
		move.w	d3,d4				; move d3 to d4
		lsr.w	d1,d3				; logical shift right d3 by d1
		and.w	d2,d4				; AND d4 by d2
		neg.w	d3				; negate d3
		lea	-1(a1,d3.w),a2			; load previous byte of the RAM buffer as a table with d3 into a2
		addq.w	#1,d4				; add 1 to d4

CS_loc_8882:
		move.b	(a2)+,(a1)+			; move table bytes into RAM buffer
		dbf	d4,CS_loc_8882			; loop by the value of d4
		dbf	d6,CS_loc_885A			; loop 8 times
		dbf	d7,CS_loc_8856			; loop by the AND'd first word value
		movem.l	(sp)+,d1-d7/a2			; restore registers d1 to d7 and a2.
		rts					; return
