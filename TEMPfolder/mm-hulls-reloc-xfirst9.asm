obRoutine: equ $5
obHeight: equ $1E
obWidth: equ $1F
obY: equ $14
obX: equ $10
obSubtype: equ $2C
obDelayAni: equ $25
obStatus: equ $2A
obSolid: equ $46
obVelY: equ $1A
obVelX: equ $18
obInertia: equ $1C
obAngle: equ $26
v_debuguse: equ $FFFFFE08
v_player: equ $FFFFD000
v_tails: equ $FFFFD4A0
v_objspace: equ $FFFFD000
v_mm_effects: equ $FFFFF560
v_playermode: equ $FFFFFF84
MM_ShipX: equ $FFFF9F20
MM_ShipY: equ $FFFF9F22
MM_MovedRooms: equ $FFFF9F28
object_size: equ $4A
Sonic_ResetOnFloor: equ $20B50
MM_Init: equ $29FEA
AA_StandingSlot: equ $26E50
MM_Sizes254: equ $2AC48
MM_HullActions: equ $2ACDC
 org $7F000
MM_Obj254:
 tst.b obRoutine(a0)
 bne.w @update
 jsr (MM_Init).l
 jsr (AA_StandingSlot).l
 moveq #0,d0
 move.b obSubtype(a0),d0
 add.w d0,d0
 lea (MM_Sizes254).l,a1
 move.w (a1,d0.w),d0
 move.b d0,obHeight(a0)
 lsr.w #8,d0
 move.b d0,obWidth(a0)
 moveq #0,d0
 move.b obSubtype(a0),d0
 mulu.w #6,d0
 lea (MM_HullActions).l,a1
 adda.w d0,a1
 move.l a1,$40(a0)
 move.w (a1),d0
 moveq #1,d1
 lsl.b d0,d1
 move.b d1,$38(a0)
@update:
 tst.b $3C(a0)
 bne.s @position
 move.b (MM_MovedRooms).w,d0
 and.b $38(a0),d0
 beq.s @position
 movea.l $40(a0),a1
 move.b #1,$3C(a0)
 move.w 2(a1),d0
 add.w d0,$34(a0)
 move.w 4(a1),d0
 add.w d0,$36(a0)
@position:
 move.w $34(a0),d0
 add.w (MM_ShipX).w,d0
 move.w d0,obX(a0)
 move.w $36(a0),d0
 add.w (MM_ShipY).w,d0
 move.w d0,obY(a0)
 clr.w $30(a0)
 bra.w MM_HullContacts
MM_HullContacts:
 clr.b $3F(a0)
 tst.l (v_mm_effects+8).w
 bne.s @captured
 lea (v_player).w,a1
 bsr.w MM_HullActor
 btst #0,(v_playermode+1).w
 beq.s @done
 lea (v_tails).w,a1
 bra.w MM_HullActor
@captured:
 ; Source carried actors have sprite_flags bit5, so the original collision
 ; entry returns before changing their position or standing ownership.
 tst.w (v_mm_effects+8).w
 bne.s @partner
 lea (v_player).w,a1
 bsr.w MM_HullActor
@partner:
 btst #0,(v_playermode+1).w
 beq.s @done
 tst.w (v_mm_effects+10).w
 bne.s @done
 lea (v_tails).w,a1
 bra.w MM_HullActor
@done:rts
MM_HullActor:
 clr.b $3F(a0)
 cmpi.b #4,obRoutine(a1)
 bhs.w @leave
 tst.w obVelY(a1)
 bmi.w @leave
 tst.w (v_debuguse).w
 bne.w @leave
 ; Ships are long, shallow and spread vertically. Reject the vertical
 ; interval first while retaining both inclusive edges of the source box.
 moveq #0,d0
 move.b obWidth(a1),d0
 moveq #0,d2
 move.b obWidth(a0),d2
 add.w d2,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 moveq #0,d0
 move.b obHeight(a1),d0
 moveq #0,d2
 move.b obHeight(a0),d2
 add.w d2,d0
 move.w d0,d3
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.w @leave
 cmpa.w #v_player&$FFFF,a1
 bne.s @face
 btst #3,obStatus(a1)
 beq.s @face
 move.b obDelayAni(a0),d1
 cmp.b $41(a1),d1
 beq.s @face
 moveq #0,d1
 move.b $41(a1),d1
 mulu.w #object_size,d1
 addi.l #v_objspace&$FFFFFF,d1
 movea.l d1,a2
 bclr #3,obStatus(a2)
 clr.b obSolid(a2)
@face:
 move.w d3,d0
 move.w obY(a0),d1
 cmp.w obY(a1),d1
 bge.s @above
 neg.w d0
@above:
 sub.w d0,d1
 addq.w #1,d1
 move.w d1,obY(a1)
 clr.w obVelY(a1)
 move.w obVelX(a1),obInertia(a1)
 btst #1,obStatus(a1)
 beq.s @grounded
 move.l a0,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movea.l (sp)+,a0
@grounded:
 clr.b obAngle(a1)
 bclr #1,obStatus(a1)
 bset #3,obStatus(a1)
 move.b obDelayAni(a0),$41(a1)
 move.b #1,$3F(a0)
 move.w $30(a0),d0
 add.w d0,obX(a1)
 addq.w #2,obY(a1)
 rts
@leave:
 move.b obDelayAni(a0),d0
 cmp.b $41(a1),d0
 bne.s @done
 bclr #3,obStatus(a1)
@done:rts

