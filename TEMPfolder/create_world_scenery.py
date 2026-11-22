from pathlib import Path
old=Path('_inc/Island Scenery.asm').read_text();fill=old[old.index('Island_FillRaster:'):old.index('Island_PaletteCycle:')].replace('Island','World');pal=old[old.index('Island_ApplyPalette:'):].replace('Island','World')
head='''; Original World Entrance native background. 9F20..9F9F belongs to scenery.
World_Weather equ v_world_scrollstate+56
World_StageFlagsD equ v_world_scrollstate+57
World_PaletteZone equ v_world_scrollstate+51
World_GetScenery:
 move.w (v_world_time).w,d0
 andi.w #6,d0
 add.w d0,d0
 lea (World_SceneryRecords).l,a6
 movea.l (a6,d0.w),a6
 rts
World_LoadAnimationAtlas:
 movem.l d0/a0,-(sp)
 bclr #0,(v_world_scenery+6).w
 lea ($FFFF9FA0).w,a0
 moveq #23,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 move.b #1,(v_world_atlas_ready).w
 movem.l (sp)+,d0/a0
 rts
World_AnimateEarly:
 rts
World_Deform:
 bsr.w World_GetScenery
 lea (v_world_scrollstate).w,a3
 btst #0,(v_world_scenery+6).w
 bne.s @initialized
 bset #0,(v_world_scenery+6).w
 movea.l a3,a0
 moveq #31,d0
@clear:
 clr.l (a0)+
 dbf d0,@clear
 lea (World_InitialAccumulators).l,a1
 movea.l a3,a0
 moveq #10,d0
@seed:
 move.l (a1)+,(a0)+
 dbf d0,@seed
 move.w (v_screenposx).w,48(a3)
 move.b #$FF,51(a3)
 move.b #$FF,56(a3)
 move.b #$FF,58(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d0
@palclear:
 clr.l (a0)+
 dbf d0,@palclear
@initialized:
 move.w #$8C81,d0
 cmpi.w #6,(v_world_time).w
 bhs.s @shadow
 cmpi.w #$130,(v_screenposx).w
 blo.s @mode
@shadow:
 move.w #$8C89,d0
@mode:
 move.w d0,(vdp_control_port).l
 moveq #0,d0
 move.w (v_screenposx).w,d0
 lea (@thresholds).l,a0
 moveq #0,d2
@segment:
 move.w (a0)+,d1
 bmi.s @selected
 cmp.w d1,d0
 bls.s @selected
 addq.w #1,d2
 bra.s @segment
@selected:
 move.b d2,50(a3)
 move.w d2,d1
 andi.w #1,d1
 bne.s @movingBG
 lsr.w #1,d2
 lsl.w #8,d2
 add.w d2,d2
 bra.s @BG
@movingBG:
 lsr.w #1,d2
 add.w d2,d2
 lea (@origins).l,a0
 sub.w (a0,d2.w),d0
 move.w d0,d2
@BG:
 move.w (v_bgscreenposx).w,d1
 move.w d2,(v_bgscreenposx).w
 move.w d2,(v_bgscreenposx_dup).w
 eor.w d2,d1
 btst #4,d1
 beq.s @parallax
 bset #3,(v_bg1_scroll_flags).w
 cmp.w 60(a3),d2
 bhi.s @parallax
 bclr #3,(v_bg1_scroll_flags).w
 bset #2,(v_bg1_scroll_flags).w
@parallax:
 move.w d2,60(a3)
 moveq #0,d0
 move.w 48(a3),d0
 sub.w (v_screenposx).w,d0
 move.w (v_screenposx).w,48(a3)
 tst.w d0
 beq.s @auto
 swap d0
 asr.l #4,d0
 move.l d0,d1
 add.l d1,d0
 move.l d0,d2
 add.l d0,(a3)
 add.l d1,d0
 move.l d0,d3
 add.l d0,4(a3)
 add.l d2,d0
 add.l d2,d0
 add.l d0,8(a3)
 add.l d1,d0
 add.l d0,12(a3)
 add.l d2,d0
 add.l d0,16(a3)
 add.l d1,d0
 add.l d0,20(a3)
 add.l d2,d0
 add.l d0,24(a3)
 add.l d3,d0
 add.l d0,28(a3)
 cmpi.w #$4C0,(v_screenposx).w
 blo.s @before
 add.l d0,32(a3)
 add.l d3,d0
 bra.s @last
@before:
 add.l d3,d0
 add.l d0,32(a3)
@last:
 add.l d3,d0
 add.l d0,36(a3)
@auto:
 subi.l #$4000,40(a3)
 moveq #0,d0
 move.b 50(a3),d0
 lsl.w #2,d0
 movea.l (a6,d0.w),a0
 moveq #0,d3
 bra.w World_FillRaster
@thresholds: dc.w $185,$385,$740,$940,$C50,$E50,$FFFF
@origins: dc.w $185,$540,$850
World_PaletteCycle:
 bsr.w World_GetScenery
 lea (v_world_scrollstate).w,a3
 btst #3,57(a3)
 bne.w @done
 move.w (v_screenposx).w,d0
 lea (@zones).l,a0
 moveq #0,d2
@zone:
 move.w (a0)+,d1
 bmi.s @haveZone
 cmp.w d1,d0
 blo.s @haveZone
 addq.w #1,d2
 bra.s @zone
@haveZone:
 cmp.b 51(a3),d2
 beq.s @lights
 move.b d2,51(a3)
 move.w d2,d1
 lsl.w #6,d1
 movea.l 28(a6),a0
 adda.w d1,a0
 lea (v_pal_dry).w,a1
 moveq #15,d7
@copy:
 move.l (a0)+,(a1)+
 dbf d7,@copy
@lights:
 move.w 54(a3),d2
 cmpi.w #$130,d0
 blo.s @fadeOut
 cmpi.w #$E00,d0
 bhs.s @fadeOut
 cmpi.w #64,d2
 bhs.s @program
 move.w d2,d1
 addq.w #2,54(a3)
 movea.l 32(a6),a2
 adda.w #64,a2
 bra.s @light
@fadeOut:
 tst.w d2
 beq.s @program
 subq.w #2,d2
 move.w d2,54(a3)
 move.w d2,d1
 movea.l 32(a6),a2
@light:
 lea (World_LightDestinations).l,a0
 move.w (a0,d1.w),d3
 move.w (a2,d1.w),d4
 lea (v_pal_dry).w,a0
 move.w d4,(a0,d3.w)
@program:
 moveq #0,d0
 cmpi.b #6,56(a3)
 bne.s @normal
 moveq #1,d0
 btst #7,57(a3)
 beq.s @kind
 moveq #2,d0
 bra.s @kind
@normal:
@kind:
 cmp.b 58(a3),d0
 beq.s @apply
 move.b d0,58(a3)
 lea (v_pal_buffer).w,a0
 moveq #11,d7
@reset:
 clr.l (a0)+
 dbf d7,@reset
@apply:
 lsl.w #2,d0
 movea.l 36(a6,d0.w),a0
 bra.w World_ApplyPalette
@done:
 rts
@zones: dc.w $180,$4C0,$900,$1010,$FFFF
'''
# Existing engine names, copied from other scenery helpers.
head=head.replace('v_bg1_scroll_flags','v_bg1_scroll_flags').replace('v_bgscreenposx_dup','v_bgscreenposx_dup')
Path('_inc/World Scenery.asm').write_text(head+fill+pal)
