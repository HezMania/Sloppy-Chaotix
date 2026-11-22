; Original opening native geometry; nearby core trampolines call these implementations.
Island_VariantOffsetImpl:
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #3,d0
 rts
 include "_inc/Island Tables.asm"
Island_GetHeaderImpl:
 bsr.w Island_VariantOffsetImpl
 lsl.w #2,d0
 lea (Island_Headers).l,a2
 adda.w d0,a2
 rts
Island_LoadArtImpl:
 movem.l d0-d7/a0-a6,-(sp)
 lea (Island_SharedArt).l,a0
 locVRAM 0
 jsr (NemDec).l
 movem.l (sp)+,d0-d7/a0-a6
 rts
Island_GetObjectListImpl:
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #4,d0
 move.w (v_island_time).w,d1
 andi.w #6,d1
 add.w d1,d1
 add.w d1,d0
 lea (Island_ObjectLists).l,a0
 movea.l (a0,d0.w),a0
 rts
Island_UnpackChunks:
 lea (v_128x128).l,a1
 jmp (KosDec).l
 include "_inc/Island Scenery.asm"

 include "_inc/Island Stream.asm"
