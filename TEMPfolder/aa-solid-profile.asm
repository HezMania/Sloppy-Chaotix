 include "Constants.asm"
 include "Variables.asm"
 org $3F8000
AA_FastSolid:
 tst.b obSolid(a0)
 bne.w full
 move.b obStatus(a0),d0
 andi.b #$28,d0
 bne.w full
 btst #0,(v_playermode+1).w
 beq.s primary
 move.b (v_tails+obStatus).w,d0
 andi.b #$28,d0
 beq.s primary
 move.w a0,d0
 subi.w #v_objspace&$FFFF,d0
 mulu.w #886,d0
 swap d0
 cmp.b (v_tails+$41).w,d0
 beq.w full
primary:
 lea (v_player).w,a1
 bsr.w near
 bcs.w full
 btst #0,(v_playermode+1).w
 beq.w done
 lea (v_tails).w,a1
 bsr.w near
 bcs.w full
done:
 rts
full:
 jmp ($24772).l
near:
 moveq #0,d0
 move.b obWidth(a0),d0
 addi.w #11,d0
 move.w obX(a1),d1
 sub.w obX(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.s far
 moveq #0,d0
 move.b obHeight(a0),d0
 moveq #0,d1
 move.b obHeight(a1),d1
 add.w d1,d0
 addq.w #8,d0
 move.w obY(a1),d1
 sub.w obY(a0),d1
 add.w d0,d1
 add.w d0,d0
 cmp.w d0,d1
 bhi.s far
 ori #1,ccr
 rts
far:
 andi #$FE,ccr
 rts
