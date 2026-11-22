; Original opening native geometry; nearby core trampolines call these implementations.
World_VariantOffsetImpl:
 moveq #0,d0

 rts
 include "_inc/World Tables.asm"
World_GetHeaderImpl:
 bsr.w World_VariantOffsetImpl
 lsl.w #2,d0
 lea (World_Headers).l,a2
 adda.w d0,a2
 rts
World_LoadArtImpl:
 movem.l d0-d7/a0-a6,-(sp)
 ; Temporary FF0000..7FFF is overwritten by the real World chunks afterward.
 lea (World_RuntimeArt0).l,a0
 lea (v_128x128).l,a1
 jsr (KosDec).l
 lea (v_128x128).l,a0
 move.w #World_RuntimeArt0Bytes,d1
 moveq #0,d2
 bsr.w World_UploadArtPiece
 lea (World_RuntimeArt1).l,a0
 lea (v_128x128).l,a1
 jsr (KosDec).l
 lea (v_128x128).l,a0
 move.w #World_RuntimeArt1Bytes,d1
 move.w #$8000,d2
 bsr.w World_UploadArtPiece
 movem.l (sp)+,d0-d7/a0-a6
 rts
World_UploadArtPiece:
 stopZ80
 waitZ80
 move.w #$8F02,(vdp_control_port).l
 jsr (BBZ_UploadArt).l
 startZ80
 rts
World_GetObjectListImpl:
 moveq #0,d0

 move.w (v_world_time).w,d1
 andi.w #6,d1
 add.w d1,d1
 add.w d1,d0
 lea (World_ObjectLists).l,a0
 movea.l (a0,d0.w),a0
 rts
World_UnpackChunks:
 lea (v_128x128).l,a1
 jmp (KosDec).l
 include "_inc/World Scenery.asm"

 include "_inc/World Stream.asm"

 include "_inc/World Native Maps.asm"
