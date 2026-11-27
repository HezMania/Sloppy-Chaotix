; Crackers front end adapted to the engine's interrupts and S3K sound driver.
; Animation/decompression routines are kept separately with their source labels.
; Enable only after all six additional encounters have linked controllers and banks.
CB_MenuEnabled: equ 1
CB_MenuLast: equ 36+6*CB_MenuEnabled

cs_state: equ $FFFFA800
cs_animstep: equ $FFFFA802
cs_timer: equ $FFFFA804
cs_animation: equ $FFFFA806
cs_plane_a: equ $FFFFA808
cs_plane_b: equ $FFFFA80A
cs_rowstride: equ $FFFFA80C
cs_vdp90: equ $FFFFA80E
cs_hscroll: equ $FFFFA810
cs_vscroll: equ $FFFFA814
cs_selection: equ $FFFFA820
cs_screen: equ $FFFFA822
cs_cursor: equ $FFFFA824
cs_sound: equ $FFFFA826
cs_frame: equ $FFFFA828
cs_leveltop: equ $FFFFA82A
cs_playerchoice: equ $FFFFA82C ; menu identity; placeholder gameplay uses Sonic mode 0

GM_Sega:
        sfx bgm_Stop,0,1,1
        bsr.w ClearPLC
        bsr.w Crackers_ClearVideo
        lea (cs_state).w,a0
        moveq #0,d0
        moveq #15,d1
@clear:
        move.l d0,(a0)+
        dbf d1,@clear
        move.w #$C000,(cs_plane_a).w
        move.w #$E000,(cs_plane_b).w
        move.w #$80,(cs_rowstride).w
        move.w #$9011,(vdp_control_port).l
        move.w #$855C,(vdp_control_port).l
        move.w #$8D2F,(vdp_control_port).l
        lea (Crackers_SegaPalette).l,a0
        lea (v_pal_dry).w,a1
        moveq #15,d0
@palette:
        move.l (a0)+,(a1)+
        dbf d0,@palette
        bsr.w CS_Sega_MapTiles
        move.l #$F01,d0
        moveq #1,d1
        lea (v_spritetablebuffer).w,a0
        moveq #6,d7
@sprites:
        move.l d0,(a0)+
        move.l d1,(a0)+
        addq.w #1,d0
        dbf d7,@sprites
        move.l #$F00,(a0)+
        move.l d1,(a0)
        move.w #1,(cs_timer).w
        move.w (v_vbla_count+2).w,d0
        andi.w #4,d0
        move.w d0,(cs_animation).w
        move.w #4,(cs_state).w
        move.w #$8174,(v_vdp_buffer1).w
        move.w #$8174,(vdp_control_port).l
@loop:
        bsr.w Crackers_SegaFrame
        tst.b (v_jpadhold1).w
        bpl.s @dispatch
        bsr.w CS_Sega_GotoTitle
        rts
@dispatch:
        move.w (cs_state).w,d0
        lsr.w #1,d0
        move.w @states(pc,d0.w),d0
        jsr @states(pc,d0.w)
        cmpi.b #id_Sega,(v_gamemode).w
        beq.s @loop
        rts
@states:
        dc.w Crackers_Return-@states,CS_Sega_InitializeAnimation-@states
        dc.w CS_SegaPaletteStart-@states,CS_SegaPaletteCycle-@states
        dc.w CS_Sega_Shine-@states,CS_Sega_GotoTitle-@states

Crackers_Return:
        rts

Crackers_SegaFrame:
        move.b #$1A,(v_vbla_routine).w
        bra.w WaitForVBla

; VBlank mode $1A: original splash sprite/scroll addresses, host pad/audio.
Crackers_SegaVBlank:
        stopZ80
        waitZ80
        bsr.w ReadJoypads
        writeCRAM v_pal_dry,$80,0
        writeVRAM v_spritetablebuffer,$280,$B800
        writeVRAM cs_hscroll,4,$BC00
        startZ80
        move.l #$40000010,(vdp_control_port).l
        move.l (cs_vscroll).w,(vdp_data_port).l
        rts

Crackers_FadeOut:
        move.w #$003F,(v_pfade_start).w
        moveq #21,d4
@fade:
        bsr.w Crackers_SegaFrame
        bsr.w FadeOut_ToBlack
        dbf d4,@fade
        rts

; The source clears both planes with this helper (d0/d1 dimensions, d3 VRAM).
Crackers_ClearPlane:
        lea (vdp_data_port).l,a1
        moveq #0,d6
        move.w (cs_rowstride).w,d6
        swap d6
        subq.w #1,d0
        subq.w #1,d1
        lsl.l #2,d3
        lsr.w #2,d3
        ori.w #$4000,d3
        swap d3
        andi.w #3,d3
@row:
        move.l d3,4(a1)
        move.w d0,d5
@cell:
        move.w d2,(a1)
        dbf d5,@cell
        add.l d6,d3
        dbf d1,@row
        rts

Crackers_ClearVideo:
        disable_ints
        move.w #$8104,(vdp_control_port).l
        move.w #$8004,(vdp_control_port).l
        move.w #$8230,(vdp_control_port).l
        move.w #$8407,(vdp_control_port).l
        move.w #$8B00,(vdp_control_port).l
        move.w #$8C81,(vdp_control_port).l
        move.w #$8F02,(vdp_control_port).l
        move.w #$8700,(vdp_control_port).l
        move.w #$9100,(vdp_control_port).l
        move.w #$9200,(vdp_control_port).l
        clr.b (f_wtr_state).w
        clr.l (v_scrposy_dup).w
        clr.l (v_scrposx_dup).w
        clr.b (v_vbla_routine).w
        locVRAM 0
        moveq #0,d0
        move.w #$3FFF,d1
@vram:
        move.l d0,(vdp_data_port).l
        dbf d1,@vram
        lea (v_pal_dry).w,a0
        moveq #31,d1
@pal:
        move.l d0,(a0)+
        dbf d1,@pal
        lea (v_spritetablebuffer).w,a0
        move.w #($280/4)-1,d1
@sprite:
        move.l d0,(a0)+
        dbf d1,@sprite
        lea (v_hscrolltablebuffer).w,a0
        move.w #($400/4)-1,d1
@scroll:
        move.l d0,(a0)+
        dbf d1,@scroll
        rts

GM_Title:
        sfx bgm_Stop,0,1,1
        bsr.w ClearPLC
        bsr.w Crackers_MenuVideo
        clr.w (cs_screen).w
        clr.w (cs_selection).w
        clr.w (cs_cursor).w
        clr.w (cs_frame).w
        locVRAM $1000
        lea (Crackers_TitleTiles).l,a0
        move.w #(Crackers_TitleTiles_End-Crackers_TitleTiles)/4-1,d0
@tiles:
        move.l (a0)+,(vdp_data_port).l
        dbf d0,@tiles
        lea (Crackers_TitleMap).l,a1
        move.w #$C000,d0
        moveq #39,d1
        moveq #27,d2
        bsr.w Crackers_Map
        bsr.w Crackers_EnableMenu
@loop:
        bsr.w Crackers_MenuFrame
        bsr.w Crackers_Navigate
        bsr.w Crackers_Cursor
        move.b (v_jpadpress1).w,d0
        andi.b #btnStart+btnA+btnC,d0
        beq.s @loop
        move.w (cs_selection).w,d0
        beq.w Crackers_StartGame
        cmpi.w #2,d0
        beq.s @option
        cmpi.w #3,d0
        beq.s @select
        bra.s @loop
@option:
        bsr.w Crackers_Options
        bra.w GM_Title
@select:
        bsr.w Crackers_LevelSelect
        cmpi.b #id_Level,(v_gamemode).w
        bne.w GM_Title
        rts

Crackers_MenuVideo:
        bsr.w Crackers_ClearVideo
        move.w #$9001,(vdp_control_port).l
        move.w #$857C,(vdp_control_port).l
        move.w #$8D3F,(vdp_control_port).l
        locVRAM 0
        lea (Crackers_MenuFont).l,a0
        bsr.w NemDec
        lea (Crackers_TitlePalette).l,a0
        lea (v_pal_dry).w,a1
        moveq #7,d0
@pal:
        move.l (a0)+,(a1)+
        dbf d0,@pal
        move.w #$EEE,(v_pal_dry+$28).w
        move.w #$666,(v_pal_dry+$48).w ; unselected time letters
        move.w #$0EE,(v_pal_dry+$68).w ; selected time letter (yellow)
        rts

Crackers_EnableMenu:
        move.w #$8174,(v_vdp_buffer1).w
        move.w #$8174,(vdp_control_port).l
        rts

Crackers_MenuFrame:
        move.b #6,(v_vbla_routine).w
        bsr.w WaitForVBla
        addq.w #1,(cs_frame).w
        rts

; Crackers' four-item clamped menu; the unimplemented 2P item is skipped.
Crackers_Navigate:
        move.b (v_jpadpress1).w,d0
        andi.b #btnUp+btnDn,d0
        beq.s @done
        move.w #1,(cs_cursor).w
        move.w (cs_selection).w,d1
        btst #bitUp,d0
        beq.s @down
        subq.w #1,d1
        bpl.s @skip
        moveq #0,d1
        bra.s @store
@down:
        addq.w #1,d1
        moveq #3,d2
        cmpi.w #1,(cs_screen).w
        bne.s @maximum
        moveq #CB_MenuLast,d2
@maximum:
        cmp.w d2,d1
        bls.s @skip
        move.w d2,d1
@skip:
        tst.w (cs_screen).w
        bne.s @store
        cmpi.w #1,d1
        bne.s @store
        btst #bitUp,d0
        beq.s @skipdown
        moveq #0,d1
        bra.s @store
@skipdown:
        moveq #2,d1
@store:
        move.w d1,(cs_selection).w
        cmpi.w #1,(cs_screen).w
        bne.s @done
        bsr.w Crackers_ScrollSelect
@done:
        rts

Crackers_Cursor:
        lea (v_spritetablebuffer).w,a0
        clr.l (a0)
        tst.w (cs_cursor).w
        beq.s @done
        move.w (cs_selection).w,d0
        lsl.w #4,d0
        tst.w (cs_screen).w
        bne.s @select
        addi.w #$120,d0
        move.w #$D0,6(a0)
        bra.s @draw
@select:
        lsr.w #1,d0
        move.w (cs_leveltop).w,d1
        lsl.w #3,d1
        sub.w d1,d0
        addi.w #$98,d0
        move.w #$C0,6(a0)
@draw:
        move.w d0,(a0)
        move.w #('>'-$20)+$2000,4(a0)
@done:
        rts

Crackers_LevelSelect:
        bsr.w Crackers_MenuVideo
        move.w #1,(cs_screen).w
        move.w #1,(cs_cursor).w
        clr.w (cs_selection).w
        lea (Crackers_SelectHeading).l,a1
        move.w #$C00E,d0
        bsr.w Crackers_Text
        clr.w (cs_leveltop).w
        bsr.w Crackers_DrawLevelPage
        bsr.w Crackers_EnableMenu
@loop:
        bsr.w Crackers_MenuFrame
        bsr.w Crackers_Navigate
        bsr.w Crackers_ChooseTime
        bsr.w Crackers_Cursor
        btst #bitB,(v_jpadpress1).w
        bne.w @back
        move.b (v_jpadpress1).w,d0
        andi.b #btnStart+btnA+btnC,d0
        beq.s @loop
        move.w (cs_selection).w,d0
        cmpi.w #CB_MenuLast,d0
        beq.w @back
        clr.b (v_world_active).w
        clr.w (v_world_pending).w
        clr.b (v_egg_encounter).w
        if CB_MenuEnabled
        cmpi.w #35,d0
        blo.s @notBoss
        subi.w #34,d0
        move.b d0,(v_egg_encounter).w
        add.w d0,d0
        lea Crackers_BossStages(pc),a0
        move.w -2(a0,d0.w),d0
        move.w #2,(v_bbz_time).w
        move.w #2,(v_ssz_time).w
        move.w #2,(v_aa_time).w
        move.w #2,(v_cttz_time).w
        move.w #2,(v_mm_time).w
        move.w #2,(v_world_time).w
        bra.w @zone
        else
        cmpi.w #35,d0
        bne.s @notBoss
        move.b #1,(v_egg_encounter).w
        move.w #2,(v_mm_time).w
        move.w #$0504,d0
        bra.w @zone
        endc
@notBoss:
        cmpi.w #34,d0
        bne.s @ordinaryChoice
        moveq #0,d1
        move.b (v_world_menu_time).w,d1
        move.w d1,(v_world_time).w
        move.w #id_WORLD<<8,d0
        bra.w @zone
@ordinaryChoice:
        cmpi.w #4,d0
        blo.w @existing
        subq.w #4,d0
        lea (v_bbz_menu_times).w,a0
        cmpi.w #5,d0
        blo.s @bbzChoice
        subq.w #5,d0
        lea (v_ssz_menu_times).w,a0
        cmpi.w #5,d0
        blo.s @sszChoice
        subq.w #5,d0
        lea (v_aa_menu_times).w,a0
        cmpi.w #5,d0
        blo.s @aaChoice
        subq.w #5,d0
        lea (v_mm_menu_times).w,a0
        cmpi.w #5,d0
        blo.s @mmChoice
        subq.w #5,d0
        cmpi.w #5,d0
        bhs.s @islandChoice
        lea (v_cttz_menu_times).w,a0
        moveq #0,d1
        move.b (a0,d0.w),d1
        move.w d1,(v_cttz_time).w
        ori.w #id_CTZ<<8,d0
        bra.w @zone
@islandChoice:
        subq.w #5,d0
        ori.w #id_ISL<<8,d0
        bra.w @zone
@mmChoice:
        moveq #0,d1
        move.b (a0,d0.w),d1
        move.w d1,(v_mm_time).w
        ori.w #id_MM<<8,d0
        bra.s @zone
@aaChoice:
        moveq #0,d1
        move.b (a0,d0.w),d1
        move.w d1,(v_aa_time).w
        ori.w #id_AA<<8,d0
        bra.s @zone
@sszChoice:
        moveq #0,d1
        move.b (a0,d0.w),d1
        move.w d1,(v_ssz_time).w
        ori.w #id_SSZ<<8,d0
        bra.s @zone
@bbzChoice:
        moveq #0,d1
        move.b (a0,d0.w),d1
        move.w d1,(v_bbz_time).w
        ori.w #id_BBZ<<8,d0
        bra.s @zone
@existing:
        tst.w d0
        beq.s @zone
        subq.w #1,d0
        ori.w #id_GHZ<<8,d0
@zone:
        jsr (Players_LatchDebugLaunch).l
        move.w d0,(v_zone).w
        clr.w (f_demo).w
        clr.b (v_lastlamp).w
        bra.w PlayLevel
@back:
        rts

; Only the five BBZ rows own time choices. Left/right wrap M/D/E/N.
Crackers_ChooseTime:
        move.w (cs_selection).w,d6
        subq.w #4,d6
        cmpi.w #30,d6
        beq.s @timeInput
        cmpi.w #24,d6
        bhi.w @done
@timeInput:
        move.b (v_jpadpress1).w,d0
        andi.b #btnL+btnR,d0
        beq.s @done
        lea (v_world_menu_time).w,a0
        moveq #0,d2
        cmpi.w #30,d6
        beq.w @timeArray
        lea (v_bbz_menu_times).w,a0
        move.w d6,d2
        cmpi.w #5,d2
        blo.s @timeArray
        subq.w #5,d2
        lea (v_ssz_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timeArray
        subq.w #5,d2
        lea (v_aa_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timeArray
        subq.w #5,d2
        lea (v_mm_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timeArray
        subq.w #5,d2
        lea (v_cttz_menu_times).w,a0
@timeArray:
        move.b (a0,d2.w),d1
        btst #bitL,d0
        beq.s @right
        subq.b #2,d1
        bra.s @store
@right:
        addq.b #2,d1
@store:
        andi.b #6,d1
        move.b d1,(a0,d2.w)
        bra.s Crackers_DrawTime
@done:
        rts

; d6 = BBZ row 0..4. The existing white text palette remains available.
Crackers_DrawTime:
        move.w d6,d0
        sub.w (cs_leveltop).w,d0
        cmpi.w #-4,d0
        blt.w @timeDone
        cmpi.w #19,d0
        bgt.w @timeDone
        lsl.w #7,d0
        addi.w #$C3BE,d0
        movea.w d0,a6
        bsr.w CS_sub_6F26
        move.l d0,(vdp_control_port).l
        lea (v_world_menu_time).w,a0
        moveq #0,d2
        cmpi.w #30,d6
        beq.w @timePaletteArray
        lea (v_bbz_menu_times).w,a0
        move.w d6,d2
        cmpi.w #5,d2
        blo.s @timePaletteArray
        subq.w #5,d2
        lea (v_ssz_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timePaletteArray
        subq.w #5,d2
        lea (v_aa_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timePaletteArray
        subq.w #5,d2
        lea (v_mm_menu_times).w,a0
        cmpi.w #5,d2
        blo.s @timePaletteArray
        subq.w #5,d2
        lea (v_cttz_menu_times).w,a0
@timePaletteArray:
        move.b (a0,d2.w),d2
        andi.w #6,d2
        lea Crackers_TimeLetters(pc),a1
        moveq #0,d1
@letter:
        moveq #0,d0
        move.b (a1)+,d0
        subi.w #$20,d0
        ori.w #$4000,d0
        cmp.w d1,d2
        bne.s @write
        ori.w #$2000,d0
@write:
        move.w d0,(vdp_data_port).l
        move.w #0,(vdp_data_port).l
        addq.w #2,d1
        cmpi.w #8,d1
        blo.s @letter
        rts
@timeDone:
        rts
Crackers_TimeLetters: dc.b 'MDEN'
        even

Crackers_StartGame:
        jsr (Players_LatchDebugLaunch).l
        clr.b (v_egg_encounter).w
        clr.b (v_world_active).w
        clr.w (v_world_pending).w
        move.w #id_WORLD*$100,(v_zone).w ; 1P starts in the attraction hub
        clr.w (f_demo).w
        clr.b (v_lastlamp).w
        bra.w PlayLevel

Crackers_Options:
        move.w (v_playermode).w,(cs_playerchoice).w
        tst.b (v_placeholdercharacter).w
        beq.s @choiceReady
        moveq #0,d0
        move.b (v_placeholdercharacter).w,d0
        move.w d0,(cs_playerchoice).w
@choiceReady:
        bsr.w Crackers_MenuVideo
        move.w #2,(cs_screen).w
        clr.w (cs_selection).w
        move.w #$81,(cs_sound).w
        lea (Crackers_OptionHeading).l,a1
        move.w #$C414,d0
        bsr.w Crackers_Text
        lea (Crackers_OptionHelp).l,a1
        move.w #$CA0E,d0
        bsr.w Crackers_Text
        lea (Crackers_BackHelp).l,a1
        move.w #$CC1A,d0
        bsr.w Crackers_Text
        bsr.w Crackers_EnableMenu
@loop:
        bsr.w Crackers_MenuFrame
        btst #bitB,(v_jpadpress1).w
        bne.w @back
        move.b (v_jpadpress1).w,d0
        andi.b #btnUp+btnDn,d0
        beq.s @focus
        eori.w #1,(cs_selection).w
@focus:
        tst.w (cs_selection).w
        beq.s @sound
        btst #bitL,(v_jpadpress1).w
        beq.s @playerRight
        subq.w #1,(cs_playerchoice).w
        bpl.s @playerRight
        move.w #3+6*Hybrid32X,(cs_playerchoice).w
@playerRight:
        btst #bitR,(v_jpadpress1).w
        beq.s @applyPlayer
        addq.w #1,(cs_playerchoice).w
        cmpi.w #3+6*Hybrid32X,(cs_playerchoice).w
        bls.s @applyPlayer
        clr.w (cs_playerchoice).w
@applyPlayer:
        clr.b (v_combi_leader).w
        clr.w (v_combi_choice).w ; an explicit options choice replaces a caught pair
        move.w (cs_playerchoice).w,d0
        clr.b (v_placeholdercharacter).w
        cmpi.w #6,d0
        blo.s @existingPlayer
        ; Keep each placeholder's identity while reusing unmodified solo Sonic
        ; gameplay, sprites, HUD and resident art. No new render bank is needed.
        move.b d0,(v_placeholdercharacter).w
        moveq #0,d0
@existingPlayer:
        move.w d0,(v_playermode).w
        bra.w @draw
@sound:
        btst #bitL,(v_jpadpress1).w
        beq.s @right
        subq.w #1,(cs_sound).w
        cmpi.w #$80,(cs_sound).w
        bhs.s @right
        move.w #$E4,(cs_sound).w
@right:
        btst #bitR,(v_jpadpress1).w
        beq.s @draw
        addq.w #1,(cs_sound).w
        cmpi.w #$E4,(cs_sound).w
        bls.s @draw
        move.w #$80,(cs_sound).w
@draw:
        disable_ints
        lea (Crackers_PlayerLabel).l,a1
        move.w #$C50E,d0
        bsr.w Crackers_Text
        move.w (cs_playerchoice).w,d0
        lsl.w #2,d0
        lea (Crackers_PlayerChoices).l,a1
        movea.l (a1,d0.w),a1
@playerText:
        move.w #$C51E,d0
        bsr.w Crackers_Text
        lea (Crackers_BlankCursor).l,a1
        move.w #$C508,d0
        bsr.w Crackers_Text
        lea (Crackers_BlankCursor).l,a1
        move.w #$C708,d0
        bsr.w Crackers_Text
        move.w #$C708,d0
        tst.w (cs_selection).w
        beq.s @focusText
        move.w #$C508,d0
@focusText:
        lea (Crackers_FocusCursor).l,a1
        bsr.w Crackers_Text
        lea (Crackers_SoundLabel).l,a1
        move.w #$C71A,d0
        bsr.w Crackers_Text
        locVRAM $C728
        move.w (cs_sound).w,d0
        lsr.w #4,d0
        bsr.s @hex
        move.w (cs_sound).w,d0
        bsr.s @hex
        enable_ints
        move.b (v_jpadpress1).w,d0
        tst.w (cs_selection).w
        bne.w @loop
        andi.b #btnStart+btnA+btnC,d0
        beq.w @loop
        move.w (cs_sound).w,d0
        bsr.w PlaySound
        bra.w @loop
@back:
        rts
@hex:
        andi.w #$F,d0
        addi.w #'0'-$20,d0
        cmpi.w #'9'-$20,d0
        bls.s @digit
        addq.w #7,d0
@digit:
        ori.w #$2000,d0
        move.w d0,(vdp_data_port).l
        rts

; a1=ASCII string; d0=VRAM address. Font tile zero is ASCII space.
Crackers_Text:
        movea.w d0,a6
        bsr.w CS_sub_6F26
        move.l d0,(vdp_control_port).l
@character:
        moveq #0,d0
        move.b (a1)+,d0
        beq.s @done
        subi.w #$20,d0
        ori.w #$2000,d0
        move.w d0,(vdp_data_port).l
        bra.s @character
@done:
        rts

; a1=map; d0=VRAM address; d1/d2=width/height minus one.
Crackers_Map:
        movea.w d0,a6
        bsr.w CS_sub_6F26
@row:
        move.l d0,(vdp_control_port).l
        move.w d1,d3
@cell:
        move.w (a1)+,(vdp_data_port).l
        dbf d3,@cell
        addi.l #$800000,d0
        dbf d2,@row
        rts

Crackers_SelectHeading: dc.b 'LEVEL SELECT',0
Crackers_TTZ: dc.b 'LEGACY TOWER',0
Crackers_Act1: dc.b 'GREEN HILL ACT 1',0
Crackers_Act2: dc.b 'GREEN HILL ACT 2',0
Crackers_Act3: dc.b 'GREEN HILL ACT 3',0
Crackers_BBZ: dc.b 'BOTANIC BASE LEVEL 1',0
Crackers_BBZ2: dc.b 'BOTANIC BASE LEVEL 2',0
Crackers_BBZ3: dc.b 'BOTANIC BASE LEVEL 3',0
Crackers_BBZ4: dc.b 'BOTANIC BASE LEVEL 4',0
Crackers_BBZ5: dc.b 'BOTANIC BASE LEVEL 5',0
Crackers_SSZ1: dc.b 'SPEED SLIDER LEVEL 1',0
Crackers_SSZ2: dc.b 'SPEED SLIDER LEVEL 2',0
Crackers_SSZ3: dc.b 'SPEED SLIDER LEVEL 3',0
Crackers_SSZ4: dc.b 'SPEED SLIDER LEVEL 4',0
Crackers_SSZ5: dc.b 'SPEED SLIDER LEVEL 5',0
Crackers_Back: dc.b 'BACK',0
Crackers_OptionHeading: dc.b 'OPTIONS',0
Crackers_OptionHelp: dc.b 'UP/DOWN CHOOSE  LEFT/RIGHT SET',0
Crackers_BackHelp: dc.b 'B BACK',0
Crackers_PlayerLabel: dc.b 'PLAYER',0
Crackers_PlayerSonic: dc.b 'SONIC           ',0
Crackers_PlayerBoth: dc.b 'SONIC & TAILS   ',0
Crackers_PlayerTails: dc.b 'TAILS           ',0
Crackers_PlayerTailsSonic: dc.b 'TAILS & SONIC   ',0
Crackers_BlankCursor: dc.b ' ',0
Crackers_FocusCursor: dc.b '>',0
Crackers_SoundLabel: dc.b 'SOUND $',0
        even

        include "_inc/Crackers Sega Animation.asm"

Crackers_SegaPalette: incbin "artunc/Crackers/Sega Palette.bin"
        even
Crackers_SegaArt: incbin "artunc/Crackers/Sega Logo.cra"
        even
Crackers_MenuFont: incbin "artunc/Crackers/Menu Font.nem"
        even
Crackers_TitleTiles: incbin "artunc/Crackers/Title Tiles.bin"
Crackers_TitleTiles_End:
Crackers_TitleMap: incbin "artunc/Crackers/Title Map.bin"
Crackers_TitlePalette: incbin "artunc/Crackers/Title Palette.bin"
        even

Crackers_AA1: dc.b 'AMAZING ARENA 1',0
Crackers_AA2: dc.b 'AMAZING ARENA 2',0
Crackers_AA3: dc.b 'AMAZING ARENA 3',0
Crackers_AA4: dc.b 'AMAZING ARENA 4',0
Crackers_AA5: dc.b 'AMAZING ARENA 5',0
        even

Crackers_LevelNames:
        dc.l Crackers_TTZ,Crackers_Act1,Crackers_Act2,Crackers_Act3
        dc.l Crackers_BBZ,Crackers_BBZ2,Crackers_BBZ3,Crackers_BBZ4
        dc.l Crackers_BBZ5,Crackers_SSZ1,Crackers_SSZ2,Crackers_SSZ3
        dc.l Crackers_SSZ4,Crackers_SSZ5,Crackers_AA1,Crackers_AA2
        dc.l Crackers_AA3,Crackers_AA4,Crackers_AA5,Crackers_MM1
        dc.l Crackers_MM2,Crackers_MM3,Crackers_MM4,Crackers_MM5
        dc.l Crackers_CTTZ1,Crackers_CTTZ2,Crackers_CTTZ3,Crackers_CTTZ4
        dc.l Crackers_CTTZ5,Crackers_Island1,Crackers_Island2,Crackers_Island3
        dc.l Crackers_Island4,Crackers_Island5,Crackers_World,Crackers_EggBarrier
        if CB_MenuEnabled
        dc.l Crackers_BossBBZ,Crackers_BossSSZ,Crackers_BossAA,Crackers_BossCTTZ,Crackers_BossSelector,Crackers_BossKai
        endc
        dc.l Crackers_Back
Crackers_BossStages:
        dc.w $0504,$0204,$0304,$0404,$0604,$0800,$0800
Crackers_BossBBZ: dc.b 'BOTANIC BASE BOSS',0
Crackers_BossSSZ: dc.b 'SPEED SLIDER BOSS',0
Crackers_BossAA: dc.b 'AMAZING ARENA BOSS',0
Crackers_BossCTTZ: dc.b 'TECHNO TOWER BOSS',0
Crackers_BossSelector: dc.b 'METAL SONIC SELECTOR',0
Crackers_BossKai: dc.b 'METAL SONIC KAI',0
Crackers_EggBarrier: dc.b 'EGG BARRIER',0
        even
Crackers_MM1: dc.b 'MARINA MADNESS 1',0
Crackers_MM2: dc.b 'MARINA MADNESS 2',0
Crackers_MM3: dc.b 'MARINA MADNESS 3',0
Crackers_MM4: dc.b 'MARINA MADNESS 4',0
Crackers_MM5: dc.b 'MARINA MADNESS 5',0
        even

Crackers_CTTZ1: dc.b 'TECHNO TOWER 1',0
Crackers_CTTZ2: dc.b 'TECHNO TOWER 2',0
Crackers_CTTZ3: dc.b 'TECHNO TOWER 3',0
Crackers_CTTZ4: dc.b 'TECHNO TOWER 4',0
Crackers_CTTZ5: dc.b 'TECHNO TOWER 5',0
Crackers_World: dc.b 'WORLD ENTRANCE',0
Crackers_Island1: dc.b 'ISOLATED ISLAND 1',0
Crackers_Island2: dc.b 'ISOLATED ISLAND 2',0
Crackers_Island3: dc.b 'ISOLATED ISLAND 3',0
Crackers_Island4: dc.b 'ISOLATED ISLAND 4',0
Crackers_Island5: dc.b 'ISOLATED ISLAND 5',0
Crackers_ClearLevelRow: dc.b '                                ',0
        even
; Keep twenty-four rows visible, scrolling as the selection reaches an edge.
Crackers_ScrollSelect:
        move.w (cs_leveltop).w,d0
        cmp.w d0,d1
        blo.s @up
        move.w d1,d2
        sub.w d0,d2
        cmpi.w #24,d2
        blo.s @done
        move.w d1,d0
        subi.w #23,d0
        bra.s @store
@up:
        move.w d1,d0
@store:
        move.w d0,(cs_leveltop).w
        bra.s Crackers_DrawLevelPage
@done:
        rts
Crackers_DrawLevelPage:
        movem.l d0-d7/a0-a6,-(sp)
        moveq #0,d7
@row:
        move.w d7,d0
        lsl.w #7,d0
        addi.w #$C194,d0
        move.w d0,-(sp)
        lea (Crackers_ClearLevelRow).l,a1
        bsr.w Crackers_Text
        move.w d7,d6
        add.w (cs_leveltop).w,d6
        move.w d6,d0
        lsl.w #2,d0
        lea (Crackers_LevelNames).l,a0
        movea.l (a0,d0.w),a1
        move.w (sp)+,d0
        bsr.w Crackers_Text
        subq.w #4,d6
        cmpi.w #30,d6
        beq.s @drawTime
        cmpi.w #24,d6
        bhi.s @next
@drawTime:
        bsr.w Crackers_DrawTime
@next:
        addq.w #1,d7
        cmpi.w #24,d7
        blo.s @row
        movem.l (sp)+,d0-d7/a0-a6
        rts

Crackers_PlayerKnuckles: dc.b 'KNUCKLES        ',0
        even

Crackers_PlayerKnucklesTails: dc.b 'KNUCKLES & TAILS',0
        even

; Stable menu slots 0..9. Slots 6..9 are solo Sonic placeholders.
Crackers_PlayerChoices:
        dc.l Crackers_PlayerSonic,Crackers_PlayerBoth,Crackers_PlayerTails,Crackers_PlayerTailsSonic
        dc.l Crackers_PlayerKnuckles,Crackers_PlayerKnucklesTails
        dc.l Crackers_PlayerMighty,Crackers_PlayerVector,Crackers_PlayerCharmy,Crackers_PlayerEspio
Crackers_PlayerMighty: dc.b 'MIGHTY          ',0
        even
Crackers_PlayerVector: dc.b 'VECTOR          ',0
        even
Crackers_PlayerCharmy: dc.b 'CHARMY          ',0
        even
Crackers_PlayerEspio: dc.b 'ESPIO           ',0
        even
