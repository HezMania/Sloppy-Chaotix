 org $FFA400
 move.l #$192B0,(a0)
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($1E152).l
 bne.w noCheckpoint
 movea.l a1,a2
 moveq #0,d0
 moveq #17,d1
clearCheckpoint:
 move.l d0,(a2)+
 dbf d1,clearCheckpoint
 move.w d0,(a2)
 move.l #$2238A,(a1)
 move.w ($FFFFF700).w,d0
 addi.w #224,d0
 move.w d0,$10(a1)
 move.w d0,($FFFFA3E0).w
 move.w ($FFFFF704).w,d0
 addi.w #112,d0
 move.w d0,$14(a1)
 move.w d0,($FFFFA3E2).w
 move.b #31,$2C(a1)
 move.w a1,($FFFFA3F0).w
noCheckpoint:
 jsr ($1E152).l
 bne.w noShield
 movea.l a1,a2
 moveq #0,d0
 moveq #17,d1
clearShield:
 move.l d0,(a2)+
 dbf d1,clearShield
 move.w d0,(a2)
 move.l #$21656,(a1)
 move.b #1,($FFFFFE2C).w
 move.w a1,($FFFFA3F2).w
noShield:
 addq.w #1,($FFFFA3FE).w
 movem.l (sp)+,d0-d7/a0-a6
 jmp ($192B0).l
