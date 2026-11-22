; World Entrance visit state survives level RAM clearing. Direct selection is
; independent. Destinations are committed only at the GM_Level boundary.
World_InitProgress:
 clr.b (v_egg_encounter).w
 move.l #$01010101,(v_world_progress).w
 move.b #1,(v_world_progress+4).w
 clr.b (v_world_active).w
 move.b #$FF,(v_world_selected).w
 move.b #2,(v_world_menu_time).w
 move.w #2,(v_world_time).w
 clr.w (v_world_return_x).w
 clr.w (v_world_pending).w
 rts
World_AttractionZones:
 dc.b id_BBZ,id_SSZ,id_AA,id_CTZ,id_MM
 even
World_AttractionTimes:
 dc.w v_bbz_time,v_ssz_time,v_aa_time,v_cttz_time,v_mm_time
World_RequestAttraction:
 jsr (Combi_CommitPartyRoles).l
 movem.l d0-d3/a1,-(sp)
 andi.w #$FF,d0
 cmpi.w #4,d0
 bhi.s @done
 lea (v_world_progress).w,a1
 moveq #0,d1
 move.b (a1,d0.w),d1
 subq.w #1,d1
 cmpi.w #4,d1
 bhi.s @done
 move.b d0,(v_world_selected).w
 lea (World_AttractionZones).l,a1
 moveq #0,d2
 move.b (a1,d0.w),d2
 lsl.w #8,d2
 or.w d1,d2
 move.w d2,(v_world_pending).w
 lea (World_AttractionTimes).l,a1
 add.w d0,d0
 movea.w (a1,d0.w),a1
 move.w (v_world_time).w,(a1)
 move.b #1,(v_world_active).w
 move.w obX(a0),d3
 subi.w #104,d3
 move.w d3,(v_world_return_x).w
 clr.b (v_lastlamp).w
 clr.w (f_demo).w
 move.w #1,(f_restart).w
@done:
 movem.l (sp)+,d0-d3/a1
 rts
World_ApplyPending:
 tst.w (v_world_pending).w
 beq.s @done
 movem.l d0/a0,-(sp)
 moveq #0,d0
 move.b (v_egg_encounter).w,d0
 subq.w #1,d0
 cmpi.w #6,d0
 bhi.s @ordinary
 add.w d0,d0
 lea (Crackers_BossStages).l,a0
 move.w (a0,d0.w),d0
 cmp.w (v_world_pending).w,d0
 beq.s @encounterReady
@ordinary:
 clr.b (v_egg_encounter).w
@encounterReady:
 movem.l (sp)+,d0/a0
 move.w (v_world_pending).w,(v_zone).w
 clr.w (v_world_pending).w
@done:rts
World_OnLevelClear:
 moveq #0,d0
 btst #0,(v_world_active).w
 beq.w @done
 moveq #0,d1
 move.b (v_world_selected).w,d1
 cmpi.w #4,d1
 bhi.w @done
 lea (World_AttractionZones).l,a1
 move.b (v_zone).w,d2
 cmp.b (a1,d1.w),d2
 bne.w @done
 lea (v_world_progress).w,a1
 move.b (v_act).w,d2
 addq.b #1,d2
 cmp.b (a1,d1.w),d2
 bne.w @done
 addq.b #1,(a1,d1.w)
 ; The original final stage is outside this port. A completed set reopens
 ; the five attractions for replay rather than selecting an absent stage.
 moveq #4,d2
@check:
 cmpi.b #6,(a1)+
 bne.s @return
 dbf d2,@check
 move.l #$01010101,(v_world_progress).w
 move.b #1,(v_world_progress+4).w
@return:
 addq.w #2,(v_world_time).w
 andi.w #6,(v_world_time).w
 move.b #2,(v_world_active).w
 move.w #id_WORLD*$100,(v_world_pending).w
 clr.b (v_lastlamp).w
 clr.w (f_demo).w
 move.w #1,(f_restart).w
 moveq #1,d0
@done:rts
World_ApplyReturnSpawn:
 cmpi.b #id_WORLD,(v_zone).w
 bne.s @done
 tst.b (v_combi_resume).w
 beq.s @ordinaryReturn
 move.b #2,(v_combi_resume).w
 moveq #0,d1
 move.w (v_world_return_x).w,d1
 moveq #0,d0
 move.w #169,d0
 move.w d1,(v_player+obX).w
 move.w d0,(v_player+obY).w
@ordinaryReturn:
 btst #1,(v_world_active).w
 beq.s @done
 ; Chaotix returns through a fresh hub start. Retain the selected start
 ; coordinates rather than teleporting back into the automatic roulette.
 clr.b (v_world_active).w
@done:rts

; Ordinary scripted pans use four pixels; the retail launch ride can use
; the normal sixteen-pixel horizontal scroll limit (one tile column per frame).
World_ApplyScriptCamera:
 lea (v_screenposx).w,a1
 move.w ($FFFF9FDE).w,d0
 moveq #0,d1
 move.b ($FFFF9FDD).w,d1
 jsr (World_LaunchCameraStep).l
 bsr.s World_CameraAxis
 move.w d2,(v_scrshiftx).w
 move.w (v_screenposx).w,d3
 andi.w #$10,d3
 move.b (v_fg_xblock).w,d4
 eor.b d4,d3
 bne.s @vertical
 eori.b #$10,(v_fg_xblock).w
 moveq #3,d3
 tst.w d2
 bpl.s @xflag
 moveq #2,d3
@xflag:bset d3,(v_fg_scroll_flags).w
@vertical:
 lea (v_screenposy).w,a1
 move.w d1,d0
 moveq #4,d3
 bsr.s World_CameraAxis
 move.w d2,(v_scrshifty).w
 move.w (v_screenposy).w,d3
 andi.w #$10,d3
 move.b (v_fg_yblock).w,d4
 eor.b d4,d3
 bne.s @done
 eori.b #$10,(v_fg_yblock).w
 moveq #1,d3
 tst.w d2
 bpl.s @yflag
 moveq #0,d3
@yflag:bset d3,(v_fg_scroll_flags).w
@done:
 jsr (World_RoulettePushEdge).l
 rts
World_CameraAxis:
 sub.w (a1),d0
 cmp.w d3,d0
 ble.s @negative
 move.w d3,d0
@negative:
 neg.w d3
 cmp.w d3,d0
 bge.s @move
 move.w d3,d0
@move:
 add.w d0,(a1)
 clr.w 2(a1)
 move.w d0,d2
 asl.w #8,d2
 rts
