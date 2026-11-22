 org $7F000
 cmpi.w #$BEEF,($FFFFA3D0).w
 beq.s enter
 jmp ($7F500).l
enter:
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D2).w,d5
 cmp.w ($FFFFA3D4).w,d5
 beq.s wait
 move.w d5,($FFFFA3D4).w
 clr.w ($FFFFA3E0).w
 movea.l ($FFFFA3D8).w,a5
 jsr (a5)
 move.w d7,($FFFFA3E2).w
 move.l a0,($FFFFA3E4).w
 move.w ($FFFFA3D4).w,($FFFFA3D6).w
 bra.s wait
 org $7F100
Callback:
 moveq #0,d2
 bsr.w Log
 addq.w #1,$32(a0)
 moveq #0,d0
 move.b $2D(a0),d0
 cmpi.w #1,d0
 beq.s selfDelete
 cmpi.w #2,d0
 beq.s allocate
 cmpi.w #3,d0
 beq.s deleteTarget
 cmpi.w #4,d0
 beq.s spawnTarget
 cmpi.w #5,d0
 beq.s freeze
 cmpi.w #6,d0
 beq.s thaw
 cmpi.w #7,d0
 beq.s visibility
 rts
selfDelete:clr.l (a0)
 rts
allocate:
 jsr ($1E152).l
 bne.s done
 bra.s spawn
getTarget:
 moveq #0,d0
 move.w $30(a0),d0
 mulu.w #74,d0
 lea ($FFFFD000).w,a1
 adda.w d0,a1
 rts
deleteTarget:
 bsr.s getTarget
 clr.l (a1)
 rts
spawnTarget:
 bsr.s getTarget
 tst.l (a1)
 bne.s done
spawn:
 move.l #Callback,(a1)
 clr.b $2D(a1)
 move.b #$A5,$2C(a1)
 rts
freeze:move.b #6,($FFFFD005).w
 rts
thaw:move.b #2,($FFFFD005).w
 rts
visibility:
 bsr.s getTarget
 eori.b #$80,4(a1)
done:rts
 org $7F200
DisplayRecorder:
 moveq #1,d2
 bsr.s Log
 rts
Log:
 movem.l d0-d2/a1,-(sp)
 moveq #0,d1
 move.w ($FFFFA3E0).w,d1
 mulu.w #6,d1
 lea ($FFFFB000).w,a1
 adda.w d1,a1
 move.l a0,d0
 subi.l #$FFFFD000,d0
 divu.w #74,d0
 move.w d0,(a1)
 move.w d7,2(a1)
 move.w d2,4(a1)
 addq.w #1,($FFFFA3E0).w
 movem.l (sp)+,d0-d2/a1
 rts
