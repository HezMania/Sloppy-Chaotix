 org $7FA00
 move.w ($FFFFF700).w,d1
 andi.w #$FF80,d1
 subi.w #128,d1
 move.w ($FFFFF704).w,d3
 andi.w #$FF80,d3
 subi.w #128,d3
 move.w $20(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.s current
 move.w $26(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 blo.s keep
current:
 move.w $10(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.s delete
 move.w $14(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 bhs.s delete
keep:rts
delete:jmp ($3FC994).l
