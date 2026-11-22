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
 move.w obVelX(a0),d0
 asr.w #8,d0
 move.w d0,$3E(a0)
 moveq #0,d0
 move.w $30(a0),d0
 divu.w #20,d0
 swap d0
 andi.l #$FFFF,d0
 divu.w #5,d0
 addi.b #MM_Frame_0E0_0,d0
 move.b d0,$3C(a0)
 swap d0
 moveq #5,d1
 sub.b d0,d1
 move.b d1,$3D(a0)
@move:
 move.w $3E(a0),d0
 add.w d0,obX(a0)
 move.b $3C(a0),obFrame(a0)
 addq.w #1,$30(a0)
 beq.s @reset
 subq.b #1,$3D(a0)
 bne.s @draw
 move.b #5,$3D(a0)
 addq.b #1,$3C(a0)
 cmpi.b #MM_Frame_0E0_0+4,$3C(a0)
 blo.s @draw
@reset:
 move.b #MM_Frame_0E0_0,$3C(a0)
 move.b #5,$3D(a0)
@draw:
 jmp (MM_Display).l
