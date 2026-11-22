; Standalone Metal Sonic Kai starts at the completed retail introduction.
; Source inner-square geometry and angle are retained; native actors keep their
; normal controls/abilities while source hitboxes use the common player proxies.
CB_KaiCorners: equ CB_Work
CB_KaiAngle: equ CB_Work+$C
CB_KaiPlanes: equ CB_Work+$10
CB_KaiShapePointer: equ CB_Work+$62
CB_KaiFieldPointer: equ CB_Work+$64
CB_KaiInit:
 move.w #$10,6(a6)
 move.w #4,$24(a6)
 move.w #$C00,$26(a6)
 move.w #10,(v_rings).w
 move.w #6,d0
 jsr CB_Allocate
 bpl.s @fieldAllocated
 jmp CB_ControllerFault
@fieldAllocated:
 move.w #$80,6(a0)
 move.w #$200,8(a0)
 move.w #$200,$C(a0)
 move.w #$100,$3E(a0)
 move.w a0,(CB_KaiFieldPointer).w
 ; Main-fight RGB555 colors are initialized by the resident Kai bank. The
 ; source $BD palette belongs to the skipped pre-fight introduction.
 jsr (CB_KaiSeedTerrainCamera).l
 jsr (CB_KaiDeformTerrain).l
 rts

CB_KaiController:
 jmp CB_loc_8937F4
CB_KaiChild:
 moveq #0,d0
 move.b 7(a6),d0
 cmpi.b #$24,d0
 beq.s @done
 cmpi.b #$28,d0
 beq.w CB_loc_8AB852
 cmpi.b #$2C,d0
 beq.w CB_loc_8AB8A2
 cmpi.b #$30,d0
 beq.w CB_loc_8AB9F0
 jmp CB_ControllerFault
@done:rts
CB_KaiFlashActor:
 jmp CB_Obj3_0020
CB_KaiField:
 bsr.w CB_Obj2_0080
 lea (CB_PlayerProxy).w,a0
 movea.w (CB_NativePlayer).w,a1
 bsr.w CB_KaiContain
 lea (CB_PartnerProxy).w,a0
 movea.w (CB_NativePartner).w,a1
 bra.w CB_KaiContain

; Inverse-rotate the player's center into the original square's coordinates,
; constrain its four inner faces, then restore world coordinates. Source held
; actors bypass physics, including the retail defeat escape animation.
CB_KaiContain:
 btst #5,5(a0)
 bne.w @done
 cmpi.b #$E,7(a0)
 beq.w @done
 movem.l d0-d7,-(sp)
 moveq #0,d2
 move.w $36(a6),d2
 jsr CB_Sine
 move.w d0,d2
 move.w d1,d3
 move.w 8(a0),d4
 sub.w 8(a6),d4
 move.w $C(a0),d5
 sub.w $C(a6),d5
 move.w d4,d0
 muls.w d2,d0
 move.w d5,d6
 muls.w d3,d6
 add.l d6,d0
 asr.l #7,d0
 asr.l #7,d0
 move.w d5,d1
 muls.w d2,d1
 move.w d4,d6
 muls.w d3,d6
 sub.l d6,d1
 asr.l #7,d1
 asr.l #7,d1
 moveq #0,d7
 moveq #0,d6
 move.b $22(a0),d6
 neg.w d6
 addi.w #$100,d6
 cmp.w d6,d0
 ble.s @left
 move.w d6,d0
 clr.l $18(a0)
 ori.w #1,d7
@left:
 neg.w d6
 cmp.w d6,d0
 bge.s @floor
 move.w d6,d0
 clr.l $18(a0)
 ori.w #1,d7
@floor:
 moveq #0,d6
 move.b $23(a0),d6
 neg.w d6
 addi.w #$100,d6
 cmp.w d6,d1
 blt.s @ceiling
 tst.l $1C(a0)
 bmi.s @ceiling
 move.w d6,d1
 clr.l $1C(a0)
 bset #0,$25(a0)
 btst #1,obStatus(a1)
 beq.s @floorAngle
 bset #1,d7
@floorAngle:
 move.b $37(a6),obAngle(a1)
 ori.w #1,d7
@ceiling:
 neg.w d6
 cmp.w d6,d1
 bge.s @restore
 move.w d6,d1
 clr.l $1C(a0)
 ori.w #1,d7
@restore:
 tst.w d7
 beq.s @unstack
 move.w d0,d4
 muls.w d2,d4
 move.w d1,d6
 muls.w d3,d6
 sub.l d6,d4
 asr.l #7,d4
 asr.l #7,d4
 move.w d1,d5
 muls.w d2,d5
 move.w d0,d6
 muls.w d3,d6
 add.l d6,d5
 asr.l #7,d5
 asr.l #7,d5
 add.w 8(a6),d4
 add.w $C(a6),d5
 move.w d4,8(a0)
 move.w d5,$C(a0)
 clr.w $A(a0)
 clr.w $E(a0)
 btst #1,d7
 beq.s @unstack
 move.w obVelX(a1),obInertia(a1)
 jsr (CB_CommitOne).l
 movem.l a0-a6,-(sp)
 movea.l a1,a0
 jsr (Sonic_ResetOnFloor).l
 movem.l (sp)+,a0-a6
 jsr (CB_SyncOne).l
@unstack:
 movem.l (sp)+,d0-d7
@done:rts
CB_KaiFlash:
 movem.l d0-d7/a0-a6,-(sp)
 move.w d7,d0
 andi.w #3,d0
 bne.s @rgb
 lea (v_pal_dry).w,a0
 moveq #63,d7
@md:
 move.w (a0),d1
 move.w d1,d2
 move.w d1,d3
 andi.w #$E00,d1
 andi.w #$E0,d2
 andi.w #$E,d3
 cmpi.w #$E00,d1
 beq.s @green
 addi.w #$200,d1
@green:
 cmpi.w #$E0,d2
 beq.s @blue
 addi.w #$20,d2
@blue:
 cmpi.w #$E,d3
 beq.s @join
 addq.w #2,d3
@join:
 or.w d3,d1
 or.w d2,d1
 move.w d1,(a0)+
 dbf d7,@md
@rgb:
 jsr (CB_FadeToWhite).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
; One original Mode-B field packet. Projection runs on the SH2 processors.
; Two C001 metadata records carry signed anchorX/Y and original angle/scale.
CB_QueueKaiField:
 cmpi.w #125,(v_mars_objectcount).w
 bhi.s @done
 move.w d3,-(sp)
 move.w $3A(a6),d4
 move.w $3C(a6),d5
 move.w #$C001,d2
 jsr (EB_Record).l
 move.w $36(a6),d4
 move.w $3E(a6),d5
 move.w #$C001,d2
 jsr (EB_Record).l
 move.w (sp)+,d2
 ori.w #$C423,d2
 move.w 8(a6),d4
 move.w $C(a6),d5
 jmp (EB_Record).l
@done:rts
