 org $7F000
Hybrid32X equ 1
DisplaySprite equ $1AEAC
Map_Ring equ $19592
Mars_QueueLostRing equ $1402
PlaySound_Special equ $111B4
RLoss_Delete equ $193DA
RLoss_FloorDist equ $1955E
RingLoss equ $19298
f_ringcount equ $FFFFFE1D
obColType equ $28
obFrame equ $22
obHeight equ $1E
obVelX equ $18
obVelY equ $1A
obX equ $10
obY equ $14
object equ $234A8
object_size equ $4A
sfx_RingLoss equ $C6
v_ani3_frame equ $FFFFFEC7
v_ani3_time equ $FFFFFEC6
v_lifecount equ $FFFFFE1B
v_limitbtm2 equ $FFFFF72E
v_lvlobjspace equ $FFFFD940
v_objspace_end equ $FFFFF500
v_rings equ $FFFFFE20
v_vbla_byte equ $FFFFFE0F
RLoss_Count:	; Routine 0
		movea.l	a0,a1
		moveq	#0,d5
		move.w	(v_rings).w,d5	; check number of rings you have
		moveq	#32,d0
		cmp.w	d0,d5		; do you have 32 or more?
		bcs.s	@belowmax	; if not, branch
		move.w	d0,d5		; if yes, set d5 to 32

	@belowmax:
		subq.w	#1,d5
		lea	(v_lvlobjspace).w,a2 ; monotonic allocation cursor for the burst
		move.b	#-1,(v_ani3_time).w
        lea RLoss_LaunchVelocities(pc),a3
        lea RLoss_LaunchXVelocities(pc),a4
        ; One shared four-long header, copied without touching fractional
        ; positions. Allocation preserves the original ascending slot order.
        move.l #RingLoss,d0
        if Hybrid32X
        move.l #$44020008,d1
        else
        move.l #$04020008,d1
        endc
        move.l #$018027B2,d2
        move.l #Map_Ring,d3
        move.w obX(a0),d4
        move.w obY(a0),d6
		bra.s	@makerings
; ===========================================================================

	@loop:
        movea.l a2,a1
@scan:
        cmpa.w #v_objspace_end&$FFFF,a1
        bhs.w @resetcounter
        tst.l (a1)
        beq.s @free
        lea object_size(a1),a1
        bra.s @scan
@free:
        lea object_size(a1),a2

@makerings:
        movem.l d0-d3,(a1)
        move.w #$0808,obHeight(a1)
        move.w d4,obX(a1)
        move.w d6,obY(a1)
		move.b	#$47,obColType(a1)
        ; Precomputed from the original sine/shift/mirror sequence.
        move.l (a3)+,obVelX(a1)
        move.l (a4)+,$30(a1)
		dbf	d5,@loop	; repeat for number of rings (max 31)

@resetcounter:
		move.w	#0,(v_rings).w	; reset number of rings to zero
		move.b	#$80,(f_ringcount).w ; update ring counter
		move.b	#0,(v_lifecount).w
		move.w #sfx_RingLoss,d0
        jsr (PlaySound_Special).l	; play ring loss sound

RLoss_Bounce:	; Routine 2
		move.b	(v_ani3_frame).w,obFrame(a0)
        ; Same 16.16 integration as SpeedToPos, without one call per ring.
        move.l $30(a0),d0
        add.l d0,obX(a0)
        move.w obVelY(a0),d0
        ext.l d0
        asl.l #8,d0
        add.l d0,obY(a0)
		addi.w	#$18,obVelY(a0)
		bmi.s	@chkdel
		move.b	(v_vbla_byte).w,d0
		add.b	d7,d0
		andi.b	#3,d0
		bne.s	@chkdel
        jsr (RLoss_FloorDist).l
		tst.w	d1
		bpl.s	@chkdel
		add.w	d1,obY(a0)
		move.w	obVelY(a0),d0
		asr.w	#2,d0
		sub.w	d0,obVelY(a0)
		neg.w	obVelY(a0)

	@chkdel:
		tst.b	(v_ani3_time).w
		bne.s @aliveTime
        jmp (RLoss_Delete).l
@aliveTime:
		move.w	(v_limitbtm2).w,d0
		addi.w	#$E0,d0
		cmp.w	obY(a0),d0	; has object moved below level boundary?
		bcc.s @aliveBounds
        jmp (RLoss_Delete).l
@aliveBounds:	; if yes, branch
		if Hybrid32X
		jmp	(Mars_QueueLostRing).l
		else
		bra.w	DisplaySprite
		endc
; ===========================================================================


RLoss_LaunchVelocities:
 dc.w $FF3C,$FC14
 dc.w $00C4,$FC14
 dc.w $FDC8,$FCB0
 dc.w $0238,$FCB0
 dc.w $FCB0,$FDC8
 dc.w $0350,$FDC8
 dc.w $FC14,$FF3C
 dc.w $03EC,$FF3C
 dc.w $FC14,$00C4
 dc.w $03EC,$00C4
 dc.w $FCB0,$0238
 dc.w $0350,$0238
 dc.w $FDC8,$0350
 dc.w $0238,$0350
 dc.w $FF3C,$03EC
 dc.w $00C4,$03EC
 dc.w $FF9E,$FE0A
 dc.w $0062,$FE0A
 dc.w $FEE4,$FE58
 dc.w $011C,$FE58
 dc.w $FE58,$FEE4
 dc.w $01A8,$FEE4
 dc.w $FE0A,$FF9E
 dc.w $01F6,$FF9E
 dc.w $FE0A,$0062
 dc.w $01F6,$0062
 dc.w $FE58,$011C
 dc.w $01A8,$011C
 dc.w $FEE4,$01A8
 dc.w $011C,$01A8
 dc.w $FF9E,$01F6
 dc.w $0062,$01F6
 dc.w $FFCF,$FF05
 dc.w $0031,$FF05
 dc.w $FF72,$FF2C
 dc.w $008E,$FF2C
 dc.w $FF2C,$FF72
 dc.w $00D4,$FF72
 dc.w $FF05,$FFCF
 dc.w $00FB,$FFCF
 dc.w $FF05,$0031
 dc.w $00FB,$0031
 dc.w $FF2C,$008E
 dc.w $00D4,$008E
 dc.w $FF72,$00D4
 dc.w $008E,$00D4
 dc.w $FFCF,$00FB
 dc.w $0031,$00FB
 dc.w $FF3C,$FC14
 dc.w $00C4,$FC14
 dc.w $FDC8,$FCB0
 dc.w $0238,$FCB0
 dc.w $FCB0,$FDC8
 dc.w $0350,$FDC8
 dc.w $FC14,$FF3C
 dc.w $03EC,$FF3C
 dc.w $FC14,$00C4
 dc.w $03EC,$00C4
 dc.w $FCB0,$0238
 dc.w $0350,$0238
 dc.w $FDC8,$0350
 dc.w $0238,$0350
 dc.w $FF3C,$03EC
 dc.w $00C4,$03EC
 dc.w $FF9E,$FE0A
 dc.w $0062,$FE0A
 dc.w $FEE4,$FE58
 dc.w $011C,$FE58
 dc.w $FE58,$FEE4
 dc.w $01A8,$FEE4
 dc.w $FE0A,$FF9E
 dc.w $01F6,$FF9E
 dc.w $FE0A,$0062
 dc.w $01F6,$0062
 dc.w $FE58,$011C
 dc.w $01A8,$011C
 dc.w $FEE4,$01A8
 dc.w $011C,$01A8
 dc.w $FF9E,$01F6
 dc.w $0062,$01F6
 dc.w $FFCF,$FF05
 dc.w $0031,$FF05
 dc.w $FF72,$FF2C
 dc.w $008E,$FF2C
 dc.w $FF2C,$FF72
 dc.w $00D4,$FF72
 dc.w $FF05,$FFCF
 dc.w $00FB,$FFCF
 dc.w $FF05,$0031
 dc.w $00FB,$0031
 dc.w $FF2C,$008E
 dc.w $00D4,$008E
 dc.w $FF72,$00D4
 dc.w $008E,$00D4
 dc.w $FFCF,$00FB
 dc.w $0031,$00FB
RLoss_LaunchXVelocities:
 dc.l $FFFF3C00
 dc.l $0000C400
 dc.l $FFFDC800
 dc.l $00023800
 dc.l $FFFCB000
 dc.l $00035000
 dc.l $FFFC1400
 dc.l $0003EC00
 dc.l $FFFC1400
 dc.l $0003EC00
 dc.l $FFFCB000
 dc.l $00035000
 dc.l $FFFDC800
 dc.l $00023800
 dc.l $FFFF3C00
 dc.l $0000C400
 dc.l $FFFF9E00
 dc.l $00006200
 dc.l $FFFEE400
 dc.l $00011C00
 dc.l $FFFE5800
 dc.l $0001A800
 dc.l $FFFE0A00
 dc.l $0001F600
 dc.l $FFFE0A00
 dc.l $0001F600
 dc.l $FFFE5800
 dc.l $0001A800
 dc.l $FFFEE400
 dc.l $00011C00
 dc.l $FFFF9E00
 dc.l $00006200
 dc.l $FFFFCF00
 dc.l $00003100
 dc.l $FFFF7200
 dc.l $00008E00
 dc.l $FFFF2C00
 dc.l $0000D400
 dc.l $FFFF0500
 dc.l $0000FB00
 dc.l $FFFF0500
 dc.l $0000FB00
 dc.l $FFFF2C00
 dc.l $0000D400
 dc.l $FFFF7200
 dc.l $00008E00
 dc.l $FFFFCF00
 dc.l $00003100
 dc.l $FFFF3C00
 dc.l $0000C400
 dc.l $FFFDC800
 dc.l $00023800
 dc.l $FFFCB000
 dc.l $00035000
 dc.l $FFFC1400
 dc.l $0003EC00
 dc.l $FFFC1400
 dc.l $0003EC00
 dc.l $FFFCB000
 dc.l $00035000
 dc.l $FFFDC800
 dc.l $00023800
 dc.l $FFFF3C00
 dc.l $0000C400
 dc.l $FFFF9E00
 dc.l $00006200
 dc.l $FFFEE400
 dc.l $00011C00
 dc.l $FFFE5800
 dc.l $0001A800
 dc.l $FFFE0A00
 dc.l $0001F600
 dc.l $FFFE0A00
 dc.l $0001F600
 dc.l $FFFE5800
 dc.l $0001A800
 dc.l $FFFEE400
 dc.l $00011C00
 dc.l $FFFF9E00
 dc.l $00006200
 dc.l $FFFFCF00
 dc.l $00003100
 dc.l $FFFF7200
 dc.l $00008E00
 dc.l $FFFF2C00
 dc.l $0000D400
 dc.l $FFFF0500
 dc.l $0000FB00
 dc.l $FFFF0500
 dc.l $0000FB00
 dc.l $FFFF2C00
 dc.l $0000D400
 dc.l $FFFF7200
 dc.l $00008E00
 dc.l $FFFFCF00
 dc.l $00003100
