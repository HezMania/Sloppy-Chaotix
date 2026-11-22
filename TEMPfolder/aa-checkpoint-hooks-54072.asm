 org $7FC00
MusicHook:
 jsr MusicCopy
 btst #7,($FFFFF600).w
 beq.s musicDone
 move.w d0,($FFFFA884).w
 move.b ($FFFFF600).w,($FFFFA886).w
musicDone:
 rts
MusicCopy:
 incbin "TEMPfolder/aa-checkpoint-getmusic-54072.bin"
 org $7FD00
PaletteHook:
 movem.l d0-d7/a0-a6,-(sp)
 jsr ($262DA).l
 lea ($FFFFFB80).w,a0
 lea ($FFFFA800).w,a1
 moveq #31,d0
copy:
 move.l (a0)+,(a1)+
 dbf d0,copy
 move.w ($FFFFFF98).w,($FFFFA880).w
 move.b #1,($FFFFA882).w
 movem.l (sp)+,d0-d7/a0-a6
 rts
 org $7FE00
VBlankHook:
 jsr ($7FF00).l
 tst.b ($FFFFF5C3).w
 beq.s done
 clr.b ($FFFFF5C3).w
 lea ($0000F2B0).w,a0
 jsr ($21A5C).l
 move.b #1,($FFFFA888).w
done:
 rts
