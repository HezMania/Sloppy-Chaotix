; Source upper/lower passage controls, including their three-row exchanges.
; Effects +13 is the active state; +14/+15 record each passage's patch state.
BBZZ_StageControl:
        tst.b obRoutine(a0)
        bne.s @update
        bsr.w BBZZ_Init
        move.w #96,$36(a0)
@update:
        tst.b $34(a0)
        bne.w @operating
        move.b #BBZZ_Control0,obFrame(a0)
        tst.w (v_bbz_effects+8).w
        bne.s @reset
        move.w (v_player+obX).w,d0
        sub.w obX(a0),d0
        addi.w #33,d0
        cmpi.w #66,d0
        bhs.s @reset
        move.w (v_player+obY).w,d0
        sub.w obY(a0),d0
        addi.w #51,d0
        cmpi.w #102,d0
        bhs.s @reset
        subq.w #1,$36(a0)
        bne.s @idleDraw
        move.b #1,$34(a0)
        move.w #58,$36(a0)
        move.w a0,(v_bbz_effects+8).w
        btst #0,(v_playermode+1).w
        beq.s @idleDraw
        move.w a0,(v_bbz_effects+10).w
        bra.s @idleDraw
@reset:
        move.w #96,$36(a0)
@idleDraw:
        bra.w BBZZ_Display
@operating:
        lea (v_player).w,a1
        bsr.w @carry
        btst #0,(v_playermode+1).w
        beq.s @animation
        lea (v_tails).w,a1
        bsr.w @carry
@animation:
        cmpi.b #2,$34(a0)
        beq.s @redrawing
        move.w #58,d0
        sub.w $36(a0),d0
        cmpi.w #29,d0
        bhs.s @closing
        lsr.w #1,d0
        cmpi.w #11,d0
        bls.s @frame
        moveq #11,d0
        bra.s @frame
@closing:
        subi.w #29,d0
        lsr.w #1,d0
        moveq #11,d1
        sub.w d0,d1
        bpl.s @closingFrame
        moveq #0,d1
@closingFrame:
        move.w d1,d0
@frame:
        addi.w #BBZZ_Control0,d0
        move.b d0,obFrame(a0)
        subq.w #1,$36(a0)
        bne.s @draw
        bsr.w BBZZ_ApplyCaps
        move.b #2,$34(a0)
        bra.s @draw
@redrawing:
        tst.w (v_bbz_redraw).w
        bne.s @draw
        clr.b $34(a0)
        move.w #96,$36(a0)
        clr.w (v_bbz_effects+8).w
        clr.w (v_bbz_effects+10).w
@draw:
        bra.w BBZZ_Display
@carry:
        move.w obX(a0),obX(a1)
        move.w obY(a0),d0
        addi.w #38,d0
        moveq #0,d1
        move.b obHeight(a1),d1
        sub.w d1,d0
        move.w d0,obY(a1)
        clr.w obVelX(a1)
        clr.w obVelY(a1)
        clr.w obInertia(a1)
        clr.b obSpinDash(a1)
        clr.b obAnim(a1)
        rts

BBZZ_ApplyCaps:
        moveq #0,d0
        move.b (v_act).w,d0
        subq.w #2,d0
        lsl.w #2,d0
        lea (BBZ_CapPatches).l,a1
        movea.l (a1,d0.w),a2
        moveq #0,d3
        move.b (v_bbz_effects+13).w,d3
        andi.w #1,d3
        move.w d3,d4
        mulu.w #192,d3
        adda.w d3,a2
        lea (v_lvllayout+12).w,a3 ; first upper row pointer
        lea (v_bbz_effects+14).w,a4
        cmpi.b #8,obSubtype(a0)
        bne.s @patch
        adda.w #384,a2
        adda.w #23*4,a3 ; lower row 24
        addq.w #1,a4
@patch:
        addq.b #1,d4
        move.b d4,(a4)
        moveq #2,d5
@row:
        movea.w (a3),a1
        moveq #15,d6
@copy:
        move.l (a2)+,(a1)+
        dbf d6,@copy
        addq.w #4,a3
        dbf d5,@row
        bchg #0,(v_bbz_effects+13).w
        bne.s @normalBounds
        move.w #$80,d0
        move.w #$120,d1
        cmpi.b #8,obSubtype(a0)
        bne.s @bounds
        addi.w #$B80,d0
        addi.w #$B60,d1
@bounds:
        move.w d0,(v_limittop2).w
        move.w d1,(v_limitbtm2).w
        lea BBZZ_CapClosedColors(pc),a1
        bra.s @color
@normalBounds:
        clr.w (v_limittop2).w
        move.w #$C80,(v_limitbtm2).w
        lea BBZZ_CapOpenColors(pc),a1
@color:
        move.w (v_bbz_time).w,d0
        move.w (a1,d0.w),d0
        move.w d0,(v_pal_dry+$72).w
        move.w d0,(v_pal_dry_dup+$72).w
@redraw:
        move.w #352,(v_bbz_redraw).w
        move.l (v_screenposx).w,(v_bbz_redraw_camera).w
        move.l (v_screenposy).w,(v_bbz_redraw_camera+4).w
        sfx sfx_Switch,0,0,0
        rts

; Original sub_8A538E / loc_8A531A, indexed by 0/2/4/6 time.
BBZZ_CapClosedColors: dc.w $CE8,$EAA,$288,$2A2
BBZZ_CapOpenColors: dc.w $E0E,$00E,$808,$208

; Eight blocks per blank keep the exchange inside the existing upload window.
BBZZ_Redraw:
        tst.w (v_bbz_redraw).w
        beq.w @done
        lea (vdp_control_port).l,a5
        lea (vdp_data_port).l,a6
        lea (v_bbz_redraw_camera).w,a3
        lea (v_lvllayout+8).w,a4
        moveq #7,d6
@block:
        move.l #352,d0
        sub.w (v_bbz_redraw).w,d0
        divu.w #22,d0
        move.w d0,d4
        swap d0
        move.w d0,d5
        lsl.w #4,d4
        lsl.w #4,d5
        subi.w #16,d4
        subi.w #16,d5
        movem.l d4-d5,-(sp)
        jsr (Calc_VRAM_Pos).l
        move.l d0,d1
        movem.l (sp)+,d4-d5
        move.l d1,-(sp)
        jsr (GetBlockData).l
        move.l (sp)+,d0
        move.w #$4000,d2
        move.l #$800000,d7
        jsr (CBMD_BBZDrawBlock).l
        subq.w #1,(v_bbz_redraw).w
        dbf d6,@block
@done:
        rts
