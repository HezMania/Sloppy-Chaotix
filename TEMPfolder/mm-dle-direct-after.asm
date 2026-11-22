 org $7F800
Hybrid32X equ 1
id_Level equ 12
DynamicLevelEvents equ $16DBE
MM_Deform equ $2A25A
Mars_Publish equ $8D2
ScrollHoriz equ $15F8C
ScrollVertical equ $16026
f_nobgscroll equ $FFFFF744
v_bg1_scroll_flags equ $FFFFF756
v_bg2_scroll_flags equ $FFFFF758
v_bg3_scroll_flags equ $FFFFF75A
v_bg3screenposx equ $FFFFF718
v_bg3screenposx_dup_unused equ $FFFFF620
v_bg3screenposy equ $FFFFF71C
v_bg3screenposy_dup_unused equ $FFFFF61E
v_bgscreenposx equ $FFFFF708
v_bgscreenposx_dup_unused equ $FFFFF61C
v_bgscreenposy equ $FFFFF70C
v_bgscrposy_dup equ $FFFFF618
v_fg_scroll_flags equ $FFFFF754
v_gamemode equ $FFFFF600
v_mars_earlypublished equ $FFFFF598
v_mars_seq equ $FFFFF58E
v_screenposx equ $FFFFF700
v_screenposy equ $FFFFF704
v_scrposx_dup equ $FFFFF61A
v_scrposy_dup equ $FFFFF616
v_zone equ $FFFFFE10
        cmpi.b #5,(v_zone).w
        beq.s runMM
        tst.b (f_nobgscroll).w
        beq.s nativeScroll
        rts
nativeScroll:
        jmp ($15E1E).l
runMM:

		tst.b	(f_nobgscroll).w
		beq.s	@bgscroll
		rts	
; ===========================================================================

	@bgscroll:
		clr.w	(v_fg_scroll_flags).w
		clr.w	(v_bg1_scroll_flags).w
		clr.w	(v_bg2_scroll_flags).w
		clr.w	(v_bg3_scroll_flags).w
		jsr (ScrollHoriz).l
		jsr (ScrollVertical).l
		nop
        if Hybrid32X
        cmpi.b #id_Level,(v_gamemode).w
        bne.s @cameraReady
        move.w (v_mars_seq).w,d4
        jsr (Mars_Publish).l ; final camera, before background scanline work
        cmp.w (v_mars_seq).w,d4
        beq.s @cameraReady
        move.w #1,(v_mars_earlypublished).w
@cameraReady:
        endc
        jsr (DynamicLevelEvents).l
		move.w	(v_screenposx).w,(v_scrposx_dup).w
		move.w	(v_screenposy).w,(v_scrposy_dup).w
		move.w	(v_bgscreenposx).w,(v_bgscreenposx_dup_unused).w
		move.w	(v_bgscreenposy).w,(v_bgscrposy_dup).w
		move.w	(v_bg3screenposx).w,(v_bg3screenposx_dup_unused).w
		move.w	(v_bg3screenposy).w,(v_bg3screenposy_dup_unused).w
        jmp (MM_Deform).l
