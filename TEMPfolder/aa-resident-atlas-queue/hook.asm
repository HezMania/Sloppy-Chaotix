 org $7FC00
LoadHook:
 jsr ($1696A).l
 cmpi.b #4,($FFFFFE10).w
 bne.s skip
 movem.l d0-d7/a0-a6,-(sp)
 lea ($87000).l,a0
 lea ($FFFF9000).w,a1
 move.w #639,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.b #1,($FFFFFF9F).w
 movem.l (sp)+,d0-d7/a0-a6
skip:
 jmp ($16824).l
 org $7FD00
ReadyHook:
 tst.b ($FFFFFF9F).w
 beq.s done
 incbin "TEMPfolder/aa-resident-atlas-queue/original-prefix.bin"
 jmp ($2655A).l
done:
 rts
 org $7FE00
FastUpload:
 move.l a5,-(sp)
 jsr ($1B67E).l
 movea.l (sp)+,a5
 rts
