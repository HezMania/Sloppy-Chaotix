 org $95000
IRQ_CBMD_TryVRAM:
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 cmpi.b #1,($FF7EFB).l
 bne.w NoIRQ_CBMD_TryVRAM
 cmpi.w #$4D44,($FF7D00).l
 bne.w NoIRQ_CBMD_TryVRAM
 tst.b ($FF7D78).l
 beq.w NoIRQ_CBMD_TryVRAM
 move.w ($FFFFF5AA).l,-(sp)
 move.w ($FFFF7B82).l,-(sp)
 move.w #$4250,($FFFFF5AA).l
 move.w #2,($FFFF7B82).l
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
Before_CBMD_TryVRAM:move.l (a0)+,(a1)+
 dbf d0,Before_CBMD_TryVRAM
 pea Returned_CBMD_TryVRAM(pc)
 move.w #$2700,-(sp)
 jmp ($10992).l
Returned_CBMD_TryVRAM:
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
After_CBMD_TryVRAM:cmpm.l (a0)+,(a1)+
 beq.s Equal_CBMD_TryVRAM
 move.w #1,($FF7F72).l
Equal_CBMD_TryVRAM:dbf d0,After_CBMD_TryVRAM
 addq.w #1,($FF7F70).l
 move.w (sp)+,($FFFF7B82).l
 move.w (sp)+,($FFFFF5AA).l
NoIRQ_CBMD_TryVRAM:
 movem.l (sp)+,d0-a6
 move.w (sp)+,ccr
 jsr ($3B03AA).l
 bne.s Inactive_CBMD_TryVRAM
 jmp ($3B00C0).l
Inactive_CBMD_TryVRAM:rts
Bus_0:
 move.w sr,-(sp)
 addq.w #1,($FF7F74).l
 move.w (sp)+,ccr
 move.w #$0,($A11100).l
 rts
Bus_256:
 move.w sr,-(sp)
 addq.w #1,($FF7F74).l
 move.w (sp)+,ccr
 move.w #$100,($A11100).l
 rts
