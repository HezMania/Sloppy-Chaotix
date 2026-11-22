 org $FF7E00
 move.w #$2700,sr
 lea ($FF3C00).l,a0
 jsr ($3AFEBC).l
 jsr ($3B190E).l
 st ($FF7D78).l
BBZ_AnimateEarly equ $1BFDC
Level_UploadHScroll equ $10A40
Mars_UploadSprites equ $826
f_sonframechg equ $FFFFF767
v_screenposx equ $FFFFF700
v_screenposx_dup equ $FFFFFF10
CB_PublishTerrainCamera equ $3AFB14
v_fg_scroll_flags equ $FFFFF754
v_fg_scroll_flags_dup equ $FFFFFF30
Demo_Time equ $10CC4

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

 clr.b ($FF7D78).l
 jsr ($3AFF04).l
 move.w #2,($FF7EFC).l
AwaitReplay: tst.b ($FF7EFA).l
 beq.s AwaitReplay
 tst.w ($FF7D18).l
 bne.s Completed
 lea ($FF3C00).l,a0
 jsr ($3B00FC).l
Completed:
 move.w #1,($FF7EFC).l
Stopped: bra.s Stopped
