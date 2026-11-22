 org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3AFEBC).l
 jsr ($3B1812).l

 jsr ($3B01C4).l
 jsr (BBZ_AnimateEarly).l
 jsr ($3B0262).l
 jsr ($3B029A).l
 jsr (Level_UploadHScroll).l
 jsr (Mars_UploadSprites).l
 tst.b (f_sonframechg).w
 beq.s CBMD_MainSonicReady
 jsr ($3B02D6).l
 clr.b (f_sonframechg).w
CBMD_MainSonicReady:
 jsr ($3B0840).l
 movem.l (v_screenposx).w,d0-d7
 movem.l d0-d7,(v_screenposx_dup).w
 jsr (CB_PublishTerrainCamera).l
 movem.l (v_fg_scroll_flags).w,d0-d1
 movem.l d0-d1,(v_fg_scroll_flags_dup).w
 jsr (Demo_Time).l

 jsr ($3AFF04).l
 lea ($FF3C00).l,a0
 jsr ($3B00FC).l
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
