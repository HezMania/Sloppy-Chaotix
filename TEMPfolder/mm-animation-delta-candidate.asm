 org $7F000
MM_DrawPendingRow equ $2913A
f_pause equ $FFFFF63A
id_Level equ $C
v_act equ $FFFFFE11
v_framecount equ $FFFFFE04
v_gamemode equ $FFFFF600
v_lani0_frame equ $FFFFF7B0
v_mm_atlas_ready equ $FFFFFF9F
v_mm_motion equ $FFFF9F20
v_mm_scenery equ $FFFFFFA0
v_vdp_buffer2 equ $FFFFF640
MM_FastAnimate:
        tst.b (v_mm_atlas_ready).w
        beq.w @done
        move.b (v_gamemode).w,d0
        andi.b #$7F,d0
        cmpi.b #id_Level,d0
        bne.w @done
        tst.w (v_mm_motion+$1E).w
        beq.s @noPendingRow
        jsr (MM_DrawPendingRow).l
        ; Row streaming owns/releases its own bus window. Restore the caller's
        ; VBlank ownership before animated-art and following palette DMA.
        move.w #$100,($A11100).l
@wait:
        btst #0,($A11100).l
        bne.s @wait
@noPendingRow:
        tst.w (f_pause).w
        bne.w @done
        btst #0,(v_mm_scenery+6).w
        beq.w @done
        move.w (v_framecount).w,d0
        cmp.w (v_mm_scenery+$1A).w,d0
        beq.w @done
        move.w d0,(v_mm_scenery+$1A).w
        ; Source animation lists depend only on act1 versus acts2..5;
        ; every time-of-day record uses the same respective list.
        lea (MM_FastSet0).l,a6
        tst.b (v_act).w
        beq.s @setReady
        lea (MM_FastSet1).l,a6
@setReady:
        move.w (a6)+,d7
        subq.w #1,d7
        lea (v_lani0_frame).w,a5
        lea ($C00004).l,a3
        lea ($C00004).l,a3
@group:
        movea.l (a6)+,a4
        moveq #0,d0
        move.b (a5),d0
        beq.s @initial
        subq.b #1,1(a5)
        bne.s @next
        cmp.w (a4),d0
        blo.s @pose
@initial:
        moveq #0,d0
@pose:
        move.w d0,d1
        addq.w #1,d0
        move.b d0,(a5)
        lsl.w #2,d1
        movea.l 2(a4,d1.w),a4
        move.w (a4)+,d0
        move.b d0,1(a5)
        move.w (a4)+,d6
        subq.w #1,d6
        bmi.s @next
@upload:
        ; Build-time commands describe the same resident RAM DMA as
        ; BBZ_UploadArt. Keep its final control word buffered in RAM.
        move.l (a4)+,(a3)
        move.l (a4)+,(a3)
        move.l (a4)+,(a3)
        move.w (a4)+,(v_vdp_buffer2).w
        move.w (v_vdp_buffer2).w,(a3)
        dbf d6,@upload
@next:
        addq.w #2,a5
        dbf d7,@group
@done:
        rts
MM_FastPose0_0: dc.w 6,3
 dc.w $9370,$9400,$9500,$96C8,$977F,$4020,$0080
 dc.w $9310,$9400,$9580,$96C8,$977F,$4120,$0080
 dc.w $9310,$9400,$95A0,$96C8,$977F,$4160,$0080
MM_FastPose0_1: dc.w 6,4
 dc.w $9350,$9400,$9520,$96C8,$977F,$4020,$0080
 dc.w $9310,$9400,$9580,$96C8,$977F,$40E0,$0080
 dc.w $9310,$9400,$95A0,$96C8,$977F,$4120,$0080
 dc.w $9320,$9400,$95C0,$96C8,$977F,$4160,$0080
MM_FastPose0_2: dc.w 6,4
 dc.w $9330,$9400,$9540,$96C8,$977F,$4020,$0080
 dc.w $9310,$9400,$9580,$96C8,$977F,$40A0,$0080
 dc.w $9310,$9400,$95A0,$96C8,$977F,$40E0,$0080
 dc.w $9340,$9400,$95C0,$96C8,$977F,$4120,$0080
MM_FastPose0_3: dc.w 6,4
 dc.w $9310,$9400,$9560,$96C8,$977F,$4020,$0080
 dc.w $9310,$9400,$9580,$96C8,$977F,$4060,$0080
 dc.w $9310,$9400,$95A0,$96C8,$977F,$40A0,$0080
 dc.w $9360,$9400,$95C0,$96C8,$977F,$40E0,$0080
MM_FastPose0_4: dc.w 6,3
 dc.w $9310,$9400,$9580,$96C8,$977F,$4020,$0080
 dc.w $9310,$9400,$95A0,$96C8,$977F,$4060,$0080
 dc.w $9370,$9400,$95C0,$96C8,$977F,$40A0,$0080
MM_FastPose0_5: dc.w 6,3
 dc.w $9310,$9400,$95A0,$96C8,$977F,$4020,$0080
 dc.w $9370,$9400,$95C0,$96C8,$977F,$4060,$0080
 dc.w $9310,$9400,$9540,$96C9,$977F,$4160,$0080
MM_FastGroup0: dc.w 6
 dc.l MM_FastPose0_0,MM_FastPose0_1,MM_FastPose0_2,MM_FastPose0_3,MM_FastPose0_4,MM_FastPose0_5
MM_FastPose1_0: dc.w 2,1
 dc.w $9380,$9400,$9560,$96C9,$977F,$41A0,$0080
MM_FastPose1_1: dc.w 2,1
 dc.w $9380,$9400,$95E0,$96C9,$977F,$41A0,$0080
MM_FastPose1_2: dc.w 2,1
 dc.w $9380,$9400,$9560,$96CA,$977F,$41A0,$0080
MM_FastGroup1: dc.w 3
 dc.l MM_FastPose1_0,MM_FastPose1_1,MM_FastPose1_2
MM_FastPose2_0: dc.w 5,1
 dc.w $9310,$9400,$95E0,$96CA,$977F,$4460,$0080
MM_FastPose2_1: dc.w 5,1
 dc.w $9310,$9400,$95F0,$96CA,$977F,$4460,$0080
MM_FastPose2_2: dc.w 5,1
 dc.w $9310,$9400,$9500,$96CB,$977F,$4460,$0080
MM_FastGroup2: dc.w 3
 dc.l MM_FastPose2_0,MM_FastPose2_1,MM_FastPose2_2
MM_FastPose3_0: dc.w 5,1
 dc.w $9320,$9400,$9510,$96CB,$977F,$4480,$0080
MM_FastPose3_1: dc.w 5,1
 dc.w $9320,$9400,$9530,$96CB,$977F,$4480,$0080
MM_FastPose3_2: dc.w 5,1
 dc.w $9320,$9400,$9550,$96CB,$977F,$4480,$0080
MM_FastGroup3: dc.w 3
 dc.l MM_FastPose3_0,MM_FastPose3_1,MM_FastPose3_2
MM_FastPose4_0: dc.w 2,5
 dc.w $9310,$9400,$9590,$96DB,$977F,$44C0,$0080
 dc.w $9310,$9400,$95B0,$96DB,$977F,$4500,$0080
 dc.w $9310,$9400,$95D0,$96DB,$977F,$4540,$0080
 dc.w $9330,$9400,$95F0,$96DB,$977F,$4580,$0080
 dc.w $9310,$9400,$9530,$96DC,$977F,$4600,$0080
MM_FastPose4_1: dc.w 2,4
 dc.w $9310,$9400,$9540,$96DC,$977F,$44C0,$0080
 dc.w $9310,$9400,$9560,$96DC,$977F,$4500,$0080
 dc.w $9310,$9400,$9580,$96DC,$977F,$4540,$0080
 dc.w $9330,$9400,$95A0,$96DC,$977F,$4580,$0080
MM_FastPose4_2: dc.w 2,5
 dc.w $9310,$9400,$9510,$96DD,$977F,$4500,$0080
 dc.w $9310,$9400,$9530,$96DD,$977F,$4540,$0080
 dc.w $9310,$9400,$9550,$96DD,$977F,$4580,$0080
 dc.w $9310,$9400,$9570,$96DD,$977F,$45C0,$0080
 dc.w $9310,$9400,$9590,$96DD,$977F,$4600,$0080
MM_FastGroup4: dc.w 3
 dc.l MM_FastPose4_0,MM_FastPose4_1,MM_FastPose4_2
MM_FastPose5_0: dc.w 2,3
 dc.w $9310,$9400,$95A0,$96CB,$977F,$4300,$0080
 dc.w $9320,$9400,$95C0,$96CB,$977F,$4340,$0080
 dc.w $9330,$9400,$95F0,$96CB,$977F,$43A0,$0080
MM_FastPose5_1: dc.w 2,3
 dc.w $9310,$9400,$9580,$96CC,$977F,$4300,$0080
 dc.w $9320,$9400,$95A0,$96CC,$977F,$4340,$0080
 dc.w $9330,$9400,$95D0,$96CC,$977F,$43A0,$0080
MM_FastPose5_2: dc.w 2,3
 dc.w $9330,$9400,$9540,$96CD,$977F,$42C0,$0080
 dc.w $9320,$9400,$9580,$96CD,$977F,$4340,$0080
 dc.w $9340,$9400,$95C0,$96CD,$977F,$43C0,$0080
MM_FastPose5_3: dc.w 2,3
 dc.w $9340,$9400,$9510,$96D8,$977F,$42A0,$0080
 dc.w $9320,$9400,$9560,$96D8,$977F,$4340,$0080
 dc.w $9350,$9400,$95A0,$96D8,$977F,$43C0,$0080
MM_FastPose5_4: dc.w 2,3
 dc.w $9340,$9400,$95F0,$96D8,$977F,$42A0,$0080
 dc.w $9310,$9400,$9540,$96D9,$977F,$4340,$0080
 dc.w $9360,$9400,$9570,$96D9,$977F,$43A0,$0080
MM_FastPose5_5: dc.w 2,3
 dc.w $9340,$9400,$95D0,$96D9,$977F,$42A0,$0080
 dc.w $9310,$9400,$9520,$96DA,$977F,$4340,$0080
 dc.w $9360,$9400,$9550,$96DA,$977F,$43A0,$0080
MM_FastPose5_6: dc.w 2,3
 dc.w $9330,$9400,$95C0,$96DA,$977F,$42C0,$0080
 dc.w $9310,$9400,$9500,$96DB,$977F,$4340,$0080
 dc.w $9350,$9400,$9530,$96DB,$977F,$43A0,$0080
MM_FastGroup5: dc.w 7
 dc.l MM_FastPose5_0,MM_FastPose5_1,MM_FastPose5_2,MM_FastPose5_3,MM_FastPose5_4,MM_FastPose5_5,MM_FastPose5_6
MM_FastSet0: dc.w 5
 dc.l MM_FastGroup0,MM_FastGroup1,MM_FastGroup2,MM_FastGroup3,MM_FastGroup4
MM_FastSet1: dc.w 6
 dc.l MM_FastGroup0,MM_FastGroup1,MM_FastGroup2,MM_FastGroup3,MM_FastGroup5,MM_FastGroup4
