CB_Sine: equ $3A09F4
CB_CommitOne: equ $3A0C70
CB_SyncOne: equ $3A0B7A
Sonic_ResetOnFloor: equ $2237A
obAngle: equ $26
obStatus: equ $2A
obVelX: equ $18
obInertia: equ $1C
 org $FFFFA680
CB_KaiMathWrapper:
 lea ($FFFFA980).w,a6
 jmp CB_KaiContain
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
