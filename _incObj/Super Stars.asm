; Original Sonic 2 Obj7E cadence and mirrored star artwork; resident 32X poses.
; Running already passed the speed gate; rolling can carry either speed.
; Inactive standing/walking actors incur no additional callback or checks.
SuperStars_TrySpawn:
 tst.b (v_super_active+1).w
 bne.s @done
 movem.l d0-d1/a1,-(sp)
 move.w obInertia(a0),d0
 bpl.s @speed
 neg.w d0
@speed:
 cmpi.w #$800,d0
 blo.s @restore
 bsr.s SuperStars_Spawn
@restore:
 movem.l (sp)+,d0-d1/a1
@done:rts

SuperStars_Spawn:
 jsr (FindFreeObj).l
 bne.s @done
 move.b #1,(v_super_active+1).w
 move.l #SuperStars,(a1)
 move.l #Map_SuperStars,obMap(a1)
 move.b #$44,obRender(a1)
 move.b #48,obActWid(a1)
 move.w #$80,obPriority(a1)
@done:rts

SuperStars:
 tst.b (v_super_active).w
 bne.s @alive
 jmp (DeleteObject).l
@alive:
 tst.w (v_super_transform).w
 bne.w @reset
 lea (v_player).w,a2
 move.b obSubtype(a2),d0
 addq.b #1,d0
 cmp.b (v_super_active).w,d0
 beq.s @actor
 lea (v_tails).w,a2
@actor:
 tst.b $30(a0)
 beq.s @start
 subq.b #1,obTimeFrame(a0)
 bpl.s @follow
 move.b #1,obTimeFrame(a0)
 addq.b #1,obFrame(a0)
 cmpi.b #6,obFrame(a0)
 blo.s @follow
 clr.b obFrame(a0)
 clr.b $30(a0)
 move.b #1,$31(a0)
 rts
@follow:
 tst.b $31(a0)
 bne.s @display
 bra.s @position
@start:
 tst.b (f_lockctrl).w
 bne.s @reset
 tst.b (f_lockmulti).w
 bne.s @reset
 move.w obInertia(a2),d0
 bpl.s @speed
 neg.w d0
@speed:
 cmpi.w #$800,d0
 blo.s @reset
 clr.b obFrame(a0)
 move.b #1,$30(a0)
@position:
 move.w obX(a2),obX(a0)
 move.w obY(a2),obY(a0)
 move.w obGfx(a2),obGfx(a0)
@display:
 cmpi.b #5,obFrame(a0)
 bhs.s @done
 jmp (DisplaySprite).l
@reset:
 clr.b (v_super_active+1).w
 jmp (DeleteObject).l
@done:rts
Map_SuperStars: dc.w 0
