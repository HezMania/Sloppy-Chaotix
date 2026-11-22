from pathlib import Path
ct=Path('_inc/CTTZ Scenery.asm').read_text();aa=Path('_inc/AA Scenery.asm').read_text();fill=ct[ct.index('CTTZ_FillRaster:'):ct.index('CTTZ_PaletteCycle:')].replace('CTTZ','Island');apply=aa[aa.index('AA_ApplyPalette:'):aa.index('AA_FadePalette:')].replace('AA_ApplyPalette','Island_ApplyPalette')
s='''; Original opening background and water-color programs. Registry9FE0..FFFF is separate.
Island_StageFlagsD equ v_island_scrollstate+188
Island_GetScenery:
 moveq #0,d0
 move.b (v_act).w,d0
 lsl.w #5,d0
 lea (Island_SceneryRecords).l,a6
 adda.w d0,a6
 rts
Island_LoadAnimationAtlas:
 ; Original opening has no native animated-tile atlas. Initialize once after layout.
 movem.l d0/a0,-(sp)
 clr.b (v_island_atlas_ready).w
 bclr #0,(v_island_scenery+6).w
 lea ($FFFF9FE0).w,a0
 moveq #7,d0
@registry:
 clr.l (a0)+
 dbf d0,@registry
 move.b #1,(v_island_atlas_ready).w
 movem.l (sp)+,d0/a0
 rts
Island_AnimateEarly:
 rts
Island_Deform:
 bsr.w Island_GetScenery
 lea (v_island_scrollstate).w,a3
 btst #0,(v_island_scenery+6).w
 bne.s @initialized
 bset #0,(v_island_scenery+6).w
 movea.l a3,a0
 moveq #47,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 move.w (v_screenposx).w,88(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d0
@pal:
 clr.l (a0)+
 dbf d0,@pal
 tst.b (v_lastlamp).w
 bne.s @initialized
 move.w (a6),(v_bgscreenposx).w
 move.w 2(a6),(v_bgscreenposy).w
@initialized:
 moveq #0,d0
 move.w 88(a3),d0
 sub.w (v_screenposx).w,d0
 move.w (v_screenposx).w,88(a3)
 beq.s @vertical
 swap d0
 asr.l #5,d0
 move.l d0,d1
 movea.l a3,a0
 moveq #17,d7
@camera:
 add.l d0,(a0)+
 add.l d1,d0
 dbf d7,@camera
 sub.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d0,(a0)+
 add.l d1,d0
 add.l d1,d0
 add.l d0,(a0)+
@vertical:
 moveq #0,d0
 move.w (v_screenposy).w,d0
 divu.w 4(a6),d0
 move.w (v_bgscreenposy).w,d2
 sub.w d2,d0
 cmpi.w #16,d0
 ble.s @lower
 moveq #16,d0
@lower:
 cmpi.w #-16,d0
 bge.s @move
 moveq #-16,d0
@move:
 add.w d2,d0
 move.w d0,(v_bgscreenposy).w
 move.w d0,(v_bgscrposy_dup).w
 move.w d2,d1
 eor.w d0,d1
 btst #4,d1
 beq.s @raster
 sub.w d0,d2
 bset #1,(v_bg1_scroll_flags).w
 tst.w d2
 bmi.s @raster
 bclr #1,(v_bg1_scroll_flags).w
 bset #0,(v_bg1_scroll_flags).w
@raster:
 movea.l 8(a6),a0
 move.w (v_bgscreenposy).w,d3
 move.w d3,d2
 lsr.w #3,d2
 add.w d2,d2
 adda.w d2,a0
 andi.w #7,d3
 bra.w Island_FillRaster
'''
s+=fill+'''
Island_PaletteCycle:
 cmpi.b #4,(v_act).w
 blo.s @active
 btst #3,(Island_StageFlagsD).w
 bne.s @done
@active:
 bsr.w Island_GetScenery
 movea.l 12(a6),a0
 bra.w Island_ApplyPalette
@done:rts
'''+apply
Path('_inc/Island Scenery.asm').write_text(s)
p=Path('_inc/Island Config.asm');p.write_text(p.read_text().replace('bsr.s Island_VariantOffsetImpl','bsr.w Island_VariantOffsetImpl'))
