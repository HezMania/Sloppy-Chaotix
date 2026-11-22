; Original controller records live at +8 inside ordinary S3K74-byte slots.
; Engine render byte stays zero: the boss owns its player collision responses.
; Only the adapters below translate actors, allocation and presentation.
EB_Work: equ $FFFF9E80 ; 128 bytes, above MM's native animation atlas
EB_Tail: equ EB_Work+124
EB_PlayerPointer: equ EB_Work+120
EB_PartnerPointer: equ EB_Work+122
EB_Bounds: dc.w 4,$EC0,$EC0,$30,$30,$60
EB_Start: dc.w $F60,$EC
EB_ObjectList: dc.w $F60,$B0
 dc.b id_EggBarrier,0
 dc.w $FFFF

EggBarrier:
 tst.b (v_egg_encounter).w
 beq.s @outsideEncounter
 cmpi.b #7,(v_egg_encounter).w
 bls.s @validEncounter
@outsideEncounter:
 jmp (DeleteObject).l ; debug placement outside an encounter has no render bank
@validEncounter:
 cmpi.b #1,(v_egg_encounter).w
 beq.s @egg
 jmp (ChaotixBoss).l
@egg:
 ; Debug camera travel can revisit the encounter's layout entry. Never
 ; reset shared boss work while a root from that entry is still alive.
 movem.l d0-d1/a1,-(sp)
 lea (v_lvlobjspace).w,a1
 moveq #95,d1
@existingRoot:
 cmpi.l #EggBarrierActor,(a1)
 bne.s @nextRoot
 cmpi.w #$110,14(a1)
 bne.s @nextRoot
 tst.b $2C(a1)
 beq.s @duplicate
@nextRoot:
 lea object_size(a1),a1
 dbf d1,@existingRoot
 movem.l (sp)+,d0-d1/a1
 move.b obRespawnNo(a0),(CB_PlacementIndex).w
 move.b #1,(f_lockscreen).w ; confine players to the visible arena
 movem.l d7/a0/a6,-(sp)
 jsr (ClearPLC).l
 lea (EB_Work).w,a1
 moveq #31,d0
@clear: clr.l (a1)+
 dbf d0,@clear
 move.l #EggBarrierActor,(a0)
 lea 8(a0),a6
 move.w a6,(EB_Tail).w
 move.w #$110,6(a6)
 move.w #bgm_EggBarrier,d0
 jsr (PlaySound).l
 movem.l (sp)+,d7/a0/a6

 bra.s EggBarrierActor
@duplicate:
 movem.l (sp)+,d0-d1/a1
 jmp (DeleteObject).l

EggBarrierActor:
 movem.l d7/a0/a6,-(sp)
 lea 8(a0),a6
 cmpi.w #$110,6(a6)
 bne.s @explosion
 move.w #v_player,(EB_PlayerPointer).w
 clr.w (EB_PartnerPointer).w
 tst.l (v_tails).w
 beq.s @dispatch
 move.w #v_tails,(EB_PartnerPointer).w
@dispatch:
 moveq #0,d0
 move.b $24(a6),d0
 lea EB_off_8B88F4(pc),a1
 adda.w d0,a1
 adda.w (a1),a1
 jsr (a1)
 lea -8(a6),a0
 tst.l (a0)
 beq.s @done
 move.w 8(a6),d0
 sub.w (v_screenposx).w,d0
 move.w d0,$14(a6)
 move.w $C(a6),d0
 sub.w (v_screenposy).w,d0
 move.w d0,$16(a6)
 bsr.w EB_Queue
@done:
 movem.l (sp)+,d7/a0/a6
 rts
@explosion:
 move.w 8(a6),d2
 move.w $C(a6),d3
 jsr (DeleteObject).l
 move.w d2,obX(a0)
 move.w d3,obY(a0)
 move.b #2,obRoutine(a0)
 move.l #ExplosionItem,(a0)
 bra.s @done

EB_Allocate:
 movem.l d1-d3/a1,-(sp)
 jsr (FindFreeObj).l
 bne.s @full
 move.l #EggBarrierActor,(a1)
 lea 8(a1),a0
 movea.w (EB_Tail).w,a1
 move.w a0,(a1)
 move.w a1,2(a0)
 move.w a0,(EB_Tail).w
 moveq #0,d0
 movem.l (sp)+,d1-d3/a1
 rts
@full:
 moveq #-1,d0
 movem.l (sp)+,d1-d3/a1
 tst.l d0
 rts
EB_Delete:
 movem.l d0-d1/a0-a1,-(sp)
 move.w (a6),d0
 beq.s @tail
 movea.w d0,a1
 move.w 2(a6),2(a1)
@tail:
 cmpa.w (EB_Tail).w,a6
 bne.s @previous
 move.w 2(a6),(EB_Tail).w
@previous:
 move.w 2(a6),d1
 beq.s @clear
 movea.w d1,a1
 move.w d0,(a1)
@clear:
 lea -8(a6),a0
 jsr (DeleteObject).l
 movem.l (sp)+,d0-d1/a0-a1
 rts
EB_FreeCount:
 movem.l d1/a0,-(sp)
 lea (v_lvlobjspace).w,a0
 moveq #95,d1
 moveq #0,d0
@loop:
 tst.l (a0)
 bne.s @next
 addq.w #1,d0
@next: lea object_size(a0),a0
 dbf d1,@loop
 movem.l (sp)+,d1/a0
 rts
EB_Move:
 move.l $18(a6),d0
 add.l d0,8(a6)
 move.l $1C(a6),d0
 add.l d0,$C(a6)
 rts
EB_Sine:
 move.l a0,-(sp)
 lea EB_OriginalSine(pc),a0
 move.w d2,d0
 add.w d0,d0
 andi.w #$1FE,d0
 move.w (a0,d0.w),d1
 addi.w #128,d0
 andi.w #$1FF,d0
 move.w (a0,d0.w),d0
 ; Match Chaotix CalcSine: D0=cosine, D1=sine; preserve upper words.
 movea.l (sp)+,a0
 rts
EB_OriginalSine: incbin "32x/generated/aa-original-sine.bin"
EB_Sound:
 jmp (PlaySound_Special).l
EB_NoOp: rts
EB_Finish:
 clr.b (v_egg_encounter).w
 jmp (Pause_RequestWorld).l

; C set on body overlap, with the original 5/3px bounce response for attacks.
; Engine actors remain in their own format, including radius and hurt state.
EB_OverlapBounce:
 cmpa.w #0,a0
 beq.s @miss
 tst.l (a0)
 beq.s @miss
 cmpi.b #4,obRoutine(a0)
 bhs.s @miss
 tst.b $33(a0)
 bne.s @miss
 move.w obX(a0),d0
 sub.w 8(a6),d0
 moveq #0,d2
 move.b $22(a6),d2
 bpl.s @width
 neg.b d2
@width:
 addq.w #8,d2
 add.w d2,d0
 add.w d2,d2
 cmp.w d2,d0
 bhi.s @miss
 move.w obY(a0),d1
 sub.w $C(a6),d1
 moveq #0,d2
 move.b $23(a6),d2
 bpl.s @height
 neg.b d2
@height:
 moveq #0,d3
 move.b obHeight(a0),d3
 add.w d3,d2
 add.w d2,d1
 add.w d2,d2
 cmp.w d2,d1
 bhi.s @miss
 bsr.s EB_IsAttacking
 beq.s @hit
 neg.w obVelY(a0)
 bset #1,obStatus(a0)
@hit: ori #1,ccr
 rts
@miss: andi #$FE,ccr
 rts
EB_IsAttacking:
 cmpa.w #0,a0
 beq.s @no
 cmpi.b #id_Roll,obAnim(a0)
 beq.s @yes
 tst.b (v_invinc).w
 bne.s @yes
@no: ori #4,ccr
 rts
@yes: andi #$FB,ccr
 rts
EB_Hurt:
 cmpa.w #0,a0
 beq.s @done
 tst.w flashtime(a0)
 bne.s @done
 tst.b (v_invinc).w
 bne.s @done
 movem.l a1-a2,-(sp)
 lea -8(a6),a2
 jsr (HurtSonic).l
 movem.l (sp)+,a1-a2
@done:rts
EB_PointOverlap:
 bsr.w EB_OverlapBounce
 rts
EB_Floor:
 ; The source escape animation bounces against the flat boss-room floor.
 cmpi.w #$10C,d1
 blt.s @above
 moveq #1,d0
 rts
@above: moveq #0,d0
 rts

 include "32x/egg-queue68k.asm"
 include "_inc/Egg Barrier Source.asm"
