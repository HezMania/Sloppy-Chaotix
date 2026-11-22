 include "Constants.asm"
 include "Variables.asm"
 org $95000
Hook:
 move.w #$2700,sr
 movem.l Canaries(pc),d0-d7/a0-a6
 movea.w ($FFFFF5CC).w,a0
 tst.b ($FFFFF5CA).w
 beq.s Old
 move.w #$2700,sr
 jsr ($3A0D9C).l
 bra.s Save
Old:
 move.w #$2700,sr
 bsr.w OldHurt
Save:
 movem.l d0-d7/a0-a6,($FFFFA300).w
 move.w sr,($FFFFA33C).w
 move.w #1,($FFFFA33E).w
Stopped: bra.s Stopped
Canaries:
 dc.l $10203040,$11213141,$12223242,$13233343
 dc.l $14243444,$15253545,$16263646,$17273747
 dc.l $FFFFA280,$FFFFC380,$FFFFC390,$FFFFC3A0
 dc.l $FFFFC3B0,$FFFFC3C0,$FFFFD948
OldHurt:
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($3A0D6A).l
 jsr ($3A0D8C).l
 movea.l a0,a3
 movea.l a1,a0
 tst.l (a0)
 beq.s Done
 cmpi.b #4,obRoutine(a0)
 bhs.s Done
 tst.w flashtime(a0)
 bne.s Done
 tst.b (v_invinc).w
 bne.s Done
 lea -8(a6),a2
 jsr ($2497A).l
 movea.l a0,a1
 movea.l a3,a0
 jsr ($3A0C2A).l
 jsr ($3A0CE2).l
Done:
 movem.l (sp)+,d0-d7/a0-a6
 rts
