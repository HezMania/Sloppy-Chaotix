MM_Init: equ $2A4D4
MM_FaceRight: equ $2A52A
SpeedToPos: equ $1B00A
MM_Display: equ $2A4E4
MM_Frame_0E0_0: equ $6
obRoutine equ 5
obWidth equ $1F
obHeight equ $1E
obColType equ $28
obVelX equ $18
obX equ $10
obFrame equ $22
v_player equ $FFFFD000
 org $7F000
MM_Obj0E0:
 tst.b obRoutine(a0)
 bne.s @move
 jsr (MM_Init).l
 move.b #8,obWidth(a0)
 move.b #8,obHeight(a0)
 move.b #$0B,obColType(a0)
 move.w #$200,obVelX(a0)
 move.w (v_player+obX).w,d0
 cmp.w obX(a0),d0
 bhs.s @facing
 neg.w obVelX(a0)
@facing:jsr (MM_FaceRight).l
@move:
 jsr (SpeedToPos).l
 move.w $30(a0),d0
 addq.w #1,$30(a0)
 ; floor(counter/5) mod4 equals the original20tick animation for every
 ; unsigned16bit counter, including wrap. The reciprocal is exact.
 mulu.w #$CCCD,d0
 swap d0
 lsr.w #2,d0
 andi.w #3,d0
 addi.w #MM_Frame_0E0_0,d0
 move.b d0,obFrame(a0)
 jmp (MM_Display).l
