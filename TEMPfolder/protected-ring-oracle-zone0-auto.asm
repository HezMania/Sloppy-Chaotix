 org $7F000
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d5
 cmp.w ($FFFFA3D2).w,d5
 beq.s wait
 move.w d5,($FFFFA3DE).w
 movea.l ($FFFFA3D4).w,a5
 jsr (a5)
 move.w ($FFFFA3C0).w,($FFFFD034).w
 move.w ($FFFFA3C2).w,($FFFFD4D4).w
 move.w ($FFFFA3C4).w,d0
 add.w d0,($FFFFD010).w
 move.w ($FFFFA3C6).w,d0
 add.w d0,($FFFFD014).w
 move.w ($FFFFA3C8).w,d0
 add.w d0,($FFFFD4B0).w
 move.w ($FFFFA3CA).w,d0
 add.w d0,($FFFFD4B4).w
 tst.w ($FFFFA3CE).w
 beq.s cached
 addi.w #128,($FFFFA200).w
 addi.w #128,($FFFFA204).w
cached:
 lea ($FFFFD000).w,a0
 cmpi.w #1,($FFFFA3CC).w
 beq.s partner
 jsr ($2394C).l
 cmpi.w #2,($FFFFA3CC).w
 bne.s done
partner:
 lea ($FFFFD4A0).w,a0
 jsr ($2394C).l
done:
 move.w ($FFFFA3DE).w,($FFFFA3D2).w
 bra.w wait
