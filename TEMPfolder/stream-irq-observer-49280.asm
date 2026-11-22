 org $95000
IRQ_BBZ_UploadArt:
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 cmpi.b #1,($FF7EFB).l
 bne.w NoIRQ_BBZ_UploadArt
 cmpi.w #$4D44,($FF7D00).l
 bne.w NoIRQ_BBZ_UploadArt
 tst.b ($FF7D78).l
 beq.w NoIRQ_BBZ_UploadArt
 move.w ($FFFFF5AA).l,-(sp)
 move.w ($FFFF7B82).l,-(sp)
 move.w #$4250,($FFFFF5AA).l
 move.w #2,($FFFF7B82).l
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
Before_BBZ_UploadArt:move.l (a0)+,(a1)+
 dbf d0,Before_BBZ_UploadArt
 pea Returned_BBZ_UploadArt(pc)
 move.w #$2700,-(sp)
 jmp ($10992).l
Returned_BBZ_UploadArt:
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
After_BBZ_UploadArt:cmpm.l (a0)+,(a1)+
 beq.s Equal_BBZ_UploadArt
 move.w #1,($FF7F72).l
Equal_BBZ_UploadArt:dbf d0,After_BBZ_UploadArt
 addq.w #1,($FF7F70).l
 move.w (sp)+,($FFFF7B82).l
 move.w (sp)+,($FFFFF5AA).l
NoIRQ_BBZ_UploadArt:
 movem.l (sp)+,d0-a6
 move.w (sp)+,ccr
 jmp ($1C62A).l
IRQ_MM_UploadStagedStrip:
 move.w sr,-(sp)
 movem.l d0-a6,-(sp)
 cmpi.b #1,($FF7EFB).l
 bne.w NoIRQ_MM_UploadStagedStrip
 cmpi.w #$4D44,($FF7D00).l
 bne.w NoIRQ_MM_UploadStagedStrip
 tst.b ($FF7D78).l
 beq.w NoIRQ_MM_UploadStagedStrip
 move.w ($FFFFF5AA).l,-(sp)
 move.w ($FFFF7B82).l,-(sp)
 move.w #$4250,($FFFFF5AA).l
 move.w #2,($FFFF7B82).l
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
Before_MM_UploadStagedStrip:move.l (a0)+,(a1)+
 dbf d0,Before_MM_UploadStagedStrip
 pea Returned_MM_UploadStagedStrip(pc)
 move.w #$2700,-(sp)
 jmp ($10992).l
Returned_MM_UploadStagedStrip:
 lea ($FF7D00).l,a0
 lea ($FF7F00).l,a1
 moveq #7,d0
After_MM_UploadStagedStrip:cmpm.l (a0)+,(a1)+
 beq.s Equal_MM_UploadStagedStrip
 move.w #1,($FF7F72).l
Equal_MM_UploadStagedStrip:dbf d0,After_MM_UploadStagedStrip
 addq.w #1,($FF7F70).l
 move.w (sp)+,($FFFF7B82).l
 move.w (sp)+,($FFFFF5AA).l
NoIRQ_MM_UploadStagedStrip:
 movem.l (sp)+,d0-a6
 move.w (sp)+,ccr
 jmp ($1D706).l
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
