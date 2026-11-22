; World Entrance: original program subtypes, full native S3K object records.
; 9FA0..9FFF is stage-local machine state; persistent progress belongs to core.
; Object scratch20/26 origins,2E timer,30 state,32 counter,34 velocity,
; 38/3A animation/phase,3C/3E inverse scale,40 owner,42 child,44 MD origin bias.
; Source subtype remains2C and respawn47/48 retain their shared meanings.
 include "32x/generated/world-object-ids.asm"
 include "_inc/World Object Pointers.asm"
 include "_inc/World S1 Native Maps.asm"
 include "_inc/World Object Data.asm"
World_CurrentMachine: equ $FFFF9FA0
; World_StageFlagsD/C at9FA2/3 are defined with the shared scenery flags.
World_RouletteIndex: equ $FFFF9FA4
World_RouletteInterval: equ $FFFF9FA6
World_RouletteCounter: equ $FFFF9FA7
World_RouletteStop: equ $FFFF9FA8
World_CabinetPhaseA: equ $FFFF9FAA
World_CabinetPhaseB: equ $FFFF9FAB
World_CabinetPaletteActive: equ $FFFF9FAC
World_CabinetPaletteOwner: equ $FFFF9FAE
World_RoulettePaletteMask: equ $FFFF9FAD
World_RouletteObject: equ $FFFF9FB0
World_ClawObject: equ $FFFF9FB2
World_InitObjects:
 lea (World_CurrentMachine).w,a1
 moveq #0,d0
 moveq #23,d1
@clear:move.l d0,(a1)+
 dbf d1,@clear
 btst #0,(v_playermode+1).w
 beq.w @done
 bset #5,(World_StageFlagsD).w
@done:bsr.w World_ResetPaletteMask
 rts

World_Init:
 jsr (CTTZ_Init).l
 move.l #Map_WorldObjects,obMap(a0)
 move.w #7*$80,obPriority(a0)
 jsr (AA_StandingSlot).l
 rts
World_SetFrame:
 move.b d0,obFrame(a0)
 move.l #Map_WorldObjects,obMap(a0)
 bset #6,obRender(a0)
 rts
; D0 MD-map index, D1 original palette/priority bits. Patterns are already
; packed absolute indices; adding the original dynamic PLC base is incorrect.
World_SetMD:
 ; S1 mapping DY is signed8bit. The two original224px curtains require
 ; a persistent render-origin shift: DisplaySprite queues this object pointer,
 ; so a temporary Y adjustment would be lost before BuildSprites reads it.
 move.w $44(a0),d2
 sub.w d2,obY(a0)
 add.w d0,d0
 lea (World_MD_YBias).l,a1
 move.w (a1,d0.w),d2
 btst #1,obRender(a0)
 beq.w @biasReady
 neg.w d2
@biasReady:
 move.w d2,$44(a0)
 add.w d2,obY(a0)
 add.w d0,d0
 lea (World_MD_Mappings).l,a1
 move.l (a1,d0.w),obMap(a0)
 move.w d1,obGfx(a0)
 move.b #0,obFrame(a0)
 bclr #6,obRender(a0)
 rts

World_Draw:
 btst #6,obRender(a0)
 beq.w World_DrawMD
 if Hybrid32X
 jmp (Mars_QueueWorldObject).l
 else
 jmp (DisplaySprite).l
 endc
World_DrawMD:
 jmp (DisplaySprite).l

World_Display:
 bsr.w World_Draw
 bra.w World_Unload
; World reuses the native128px-frontier placement loader. Keep the union of
; every possible loader window in the current cell, so unloading cannot leave
; its remember bit set after a short turn within the same scan cell. Source
; static UI is unaffected while visible; no other zone's loader is changed.
World_Unload:
 move.w (v_screenposx).w,d1
 andi.w #$FF80,d1
 subi.w #128,d1
 move.w (v_screenposy).w,d3
 andi.w #$FF80,d3
 subi.w #128,d3
 move.w $20(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.w @current
 move.w $26(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 blo.w @keep
@current:
 move.w obX(a0),d0
 sub.w d1,d0
 cmpi.w #896,d0
 bhs.w World_Delete
 move.w obY(a0),d0
 sub.w d3,d0
 cmpi.w #608,d0
 bhs.w World_Delete
@keep:rts
World_Delete:
 jmp (SSZ_Delete).l
World_SpawnProgram:
 ; D0 original program byte. Caller initializes source coordinates/owner.
 move.w d0,-(sp)
 jsr (FindFreeObj).l
 beq.w @allocated
 addq.l #2,sp
 andi #$FB,ccr
 rts
@allocated:
 move.w (sp)+,d0
 move.b d0,obSubtype(a1)
 ; Auto children use native S3K callback pointers directly. Placed parents
 ; keep World_Obj274, so parent-identity checks and source subtypes survive.
 move.l a2,-(sp)
 lea (World_Programs).l,a2
 move.l (a2,d0.w),(a1)
 movea.l (sp)+,a2
 ori #4,ccr
 rts

World_Obj274:
 moveq #0,d0
 move.b obSubtype(a0),d0
 cmpi.w #$B0,d0
 bhi.w World_Delete
 andi.w #$FC,d0
 lea (World_Programs).l,a1
 movea.l (a1,d0.w),a1
 jmp (a1)
World_Programs:
 dc.l World_Sun,World_WeatherFactory,World_Star,World_Cloud
 dc.l World_Curtain,World_Roulette,World_Arch,World_AccessGate
 dc.l World_TitleGate,World_ProgressDigit,World_Attraction0,World_Attraction1
 dc.l World_Attraction2,World_Attraction3,World_Attraction4,World_ClawPanel
 dc.l World_ClawTop,World_ClawCord,World_Claw,World_Hidden
 dc.l World_ExitBanner,World_Blank,World_Hidden,World_ClawFollower
 dc.l World_Hidden,World_Hidden,World_Hidden,World_Hidden
 dc.l World_ClawArrow,World_Hidden,World_NightStar,World_NightCloud
 dc.l World_Announcement,World_CombiPrize,World_CombiLabel,World_Hidden
 dc.l World_Hidden,World_Hidden,World_Hidden,World_Hidden
 dc.l World_Hidden,World_Hidden,World_Hidden,World_Hidden
 dc.l World_ReplaySign
World_Hidden:rts

; Original procedural aperture panels are224px tall and camera-relative inY.
World_Obj270:
 tst.b obRoutine(a0)
 bne.w @update
 bsr.w World_Init
 moveq #WORLD_Frame_Panel32,d0
 cmpi.b #$30,obSubtype(a0)
 bne.w @frame
 moveq #WORLD_Frame_Panel48,d0
@frame:bsr.w World_SetFrame
 move.b #112,obActWid(a0)
 move.w #6*$80,obPriority(a0)
@update:
 move.w (v_screenposy).w,obY(a0)
 addi.w #112,obY(a0)
 ; Source visibility depends on the interactive Combi-Catcher controller,
 ; which is deliberately absent in this decorative-only adaptation.
 bra.w World_Display

World_Sun:
 tst.b obRoutine(a0)
 bne.w World_Display
 bsr.w World_Init
 moveq #World_MD_9BEA68,d0
 moveq #0,d1
 move.w (v_world_time).w,d2
 andi.w #3,d2
 add.w d2,d2
 lea (World_SunPalettes).l,a1
 move.w (a1,d2.w),d1
 bsr.w World_SetMD
 bra.w World_Display
World_SunPalettes:dc.w $5000,$5800,$4800,$4000
World_NightStar:
 moveq #World_MD_9BEA74,d5
 bra.w World_NightDecoration
World_NightCloud:
 moveq #World_MD_9BEA6E,d5
World_NightDecoration:
 move.w (v_world_time).w,d0
 andi.w #6,d0
 cmpi.w #6,d0
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w World_Display
 move.w d5,-(sp)
 bsr.w World_Init
 move.w (sp)+,d0
 move.w #$6000,d1
 bsr.w World_SetMD
 bra.w World_Display

World_WeatherFactory:
 btst #4,(World_StageFlagsD).w
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @retry
 bsr.w World_Init
@retry:
 cmpi.w #20,$30(a0)
 bhs.w @done
 moveq #$0C,d0
 cmpi.w #14,$30(a0)
 blo.w @allocate
 moveq #$08,d0
@allocate:bsr.w World_SpawnProgram
 bne.w @done
 move.w $30(a0),d0
 cmpi.w #14,d0
 bhs.w @star
 mulu.w #6,d0
 lea (World_SourceClouds).l,a2
 adda.w d0,a2
 move.w (v_screenposx).w,d0
 add.w (a2)+,d0
 move.w d0,obX(a1)
 move.w (a2)+,obY(a1)
 move.w (a2)+,$18(a1)
 bra.w @next
@star:
 subi.w #14,d0
 lsl.w #3,d0
 lea (World_SourceStars).l,a2
 adda.w d0,a2
 move.w (a2)+,$38(a1)
 move.w (a2)+,$3A(a1)
 move.w (a2)+,$18(a1)
 move.w (a2)+,$34(a1)
 move.w (v_screenposx).w,obX(a1)
@next:addq.w #1,$30(a0)
 bra.w @retry
@done:rts
World_Cloud:
 btst #4,(World_StageFlagsD).w
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @move
 bsr.w World_Init
 moveq #World_MD_9BEA74,d0
 move.w #$6000,d1
 bsr.w World_SetMD
 move.w obY(a0),$32(a0)
@move:
 move.w $18(a0),d0
 sub.w d0,obX(a0)
 move.w (v_screenposx).w,d0
 subi.w #16,d0
 cmp.w obX(a0),d0
 blt.w @draw
 addi.w #352,d0
 move.w d0,obX(a0)
 move.w $32(a0),obY(a0)
@draw:
 bsr.w World_ShadowActive
 bcc.w @hidden
 move.w obX(a0),d0
 cmpi.w #$4F0,d0
 blo.w @hidden
 cmpi.w #$5F8,d0
 blo.w World_Draw
 cmpi.w #$618,d0
 blo.w @hidden
 cmpi.w #$738,d0
 blo.w World_Draw
@hidden:bclr #7,obRender(a0)
 rts
World_Star:
 btst #4,(World_StageFlagsD).w
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @move
 bsr.w World_Init
 moveq #World_MD_9BEA6E,d0
 move.w #$6000,d1
 bsr.w World_SetMD
 jsr (RandomNumber).l
 andi.w #31,d0
 move.w d0,$2E(a0)
@move:
 bsr.w World_ShadowActive
 bcc.w @hidden
 tst.w $30(a0)
 bne.w @step
 subq.w #1,$2E(a0)
 bpl.w @hidden
 move.w #1,$30(a0)
 bra.w @hidden
@step:
 move.w $18(a0),d0
 add.w d0,$38(a0)
 move.w (v_screenposx).w,d0
 add.w $38(a0),d0
 move.w d0,obX(a0)
 move.w $34(a0),d0
 add.w d0,$3A(a0)
 move.w (v_screenposy).w,d0
 add.w $3A(a0),d0
 move.w d0,obY(a0)
 cmpi.w #208,$3A(a0)
 blo.w @visible
 jsr (RandomNumber).l
 move.w d0,d1
 andi.w #31,d1
 move.w d1,$2E(a0)
 andi.w #$38,d0
 lea (World_SourceStars).l,a1
 adda.w d0,a1
 move.w (a1)+,$38(a0)
 move.w (a1)+,$3A(a0)
 move.w (a1)+,$18(a0)
 move.w (a1)+,$34(a0)
 clr.w $30(a0)
@visible:
 cmpi.w #480,obX(a0)
 bhs.w World_Draw
@hidden:bclr #7,obRender(a0)
 rts
World_ShadowActive:
 ; The camera-region test is sufficient for every cabinet weather child.
 ; Nighttime is needed only in the initial left region. D0 is scratch.
 cmpi.w #304,(v_screenposx).w
 bhs.w @yes
 move.w (v_world_time).w,d0
 andi.w #6,d0
 cmpi.w #6,d0
 beq.w @yes
 andi #$FE,ccr
 rts
@yes:ori #1,ccr
 rts

World_Arch:
 tst.b obRoutine(a0)
 bne.w World_Display
 bsr.w World_Init
 moveq #World_MD_9BE95A,d0
 moveq #0,d1
 bsr.w World_SetMD
 bra.w World_Display
World_AccessGate:
 tst.b obRoutine(a0)
 bne.w World_Display
 bsr.w World_Init
 moveq #WORLD_Frame_Gate1C,d0
 bsr.w World_SetFrame
 bra.w World_Display
World_TitleGate:
 tst.b obRoutine(a0)
 bne.w @touch
 bsr.w World_Init
 moveq #WORLD_Frame_Gate20,d0
 bsr.w World_SetFrame
@touch:
 cmpi.w #64,(v_player+obX).w
 bhs.w World_Display
 tst.w (World_CurrentMachine).w
 bne.w World_Display
 move.w #0,(f_restart).w
 move.b #4,(v_gamemode).w
 rts

World_Attraction0:moveq #0,d5
 bra.w World_Attraction
World_Attraction1:moveq #1,d5
 bra.w World_Attraction
World_Attraction2:moveq #2,d5
 bra.w World_Attraction
World_Attraction3:moveq #3,d5
 bra.w World_Attraction
World_Attraction4:moveq #4,d5
World_Attraction:
 tst.b obRoutine(a0)
 bne.w @update
 move.w d5,-(sp)
 bsr.w World_Init
 move.w (sp)+,d5
 move.w d5,$38(a0)
 move.w d5,d0
 lea (World_AttractionFrames).l,a1
 move.b (a1,d0.w),d0
 bsr.w World_SetFrame
@update:
 cmpi.w #2816,obX(a0)
 bhs.w World_RouletteThumbnail
 tst.w $42(a0)
 bne.w @draw
 moveq #$24,d0
 bsr.w World_SpawnProgram
 bne.w @draw
 move.w a0,$40(a1)
 move.w a1,$42(a0)
 move.w $38(a0),$38(a1)
@draw:bra.w World_Display
World_RouletteThumbnail:
 jmp (World_HighlightThumbnail).l
World_CompletedMaps:
 dc.w World_MD_9BE984,World_MD_9BE9AE,World_MD_9BE9D8
 dc.w World_MD_9BEA02,World_MD_9BEA2C
World_AttractionFrames:
 dc.b WORLD_Frame_Attraction0,WORLD_Frame_Attraction1,WORLD_Frame_Attraction2,WORLD_Frame_Attraction3,WORLD_Frame_Attraction4
 even
World_ProgressDigit:
 movea.w $40(a0),a2
 cmpi.l #World_Obj274,(a2)
 bne.w World_Delete
 moveq #0,d0
 move.b obSubtype(a2),d0
 cmpi.w #$28,d0
 blo.w World_Delete
 cmpi.w #$38,d0
 bhi.w World_Delete
 cmpa.w $42(a2),a0
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @follow
 bsr.w World_Init
@follow:
 move.w obX(a2),obX(a0)
 addi.w #20,obX(a0)
 move.w obY(a2),obY(a0)
 addi.w #26,obY(a0)
 move.w $38(a0),d0
 lea (v_world_progress).w,a1
 moveq #0,d1
 move.b (a1,d0.w),d1
 cmpi.w #1,d1
 bhs.w @limit
 moveq #1,d1
@limit:cmpi.w #6,d1
 bls.w @frame
 moveq #6,d1
@frame:
 addi.w #WORLD_Frame_Digit1-1,d1
 move.w d1,d0
 bsr.w World_SetFrame
 bra.w World_Draw
World_Blank:
 tst.b obRoutine(a0)
 bne.w World_Display
 bsr.w World_Init
 moveq #WORLD_Frame_94_0,d0
 bsr.w World_SetFrame
 bra.w World_Display

; Cabinet children are owned by their original source program, never by a
; character-selection adaptation. The inactive machine does not capture actors.
World_ClawPanel:
 tst.b obRoutine(a0)
 bne.w @clock
 bsr.w World_Init
 moveq #WORLD_Frame_88_0,d0
 bsr.w World_SetFrame
@clock:
 ; Three original Down-panel palette groups share16 phases, independent
 ; from the four topmount groups. The resident model carries this phase.
 btst #3,(World_StageFlagsD).w
 bne.w World_Display
 tst.w $32(a0)
 beq.w @phase
 subq.w #1,$32(a0)
 bne.w World_Display
 addq.w #1,$38(a0)
 andi.w #15,$38(a0)
@phase:
 move.w #2,$32(a0)
 btst #0,$39(a0)
 beq.w World_Display
 move.w #5,$32(a0)
 bra.w World_Display
World_Claw:
 tst.b obRoutine(a0)
 bne.w @children
 bsr.w World_Init
 moveq #WORLD_Frame_Claw0,d0
 bsr.w World_SetFrame
 move.w #4*$80,obPriority(a0)
 move.w a0,(World_ClawObject).w
@children:
 cmpi.w #4,$38(a0)
 blo.s @spawnChild
 jmp (World_CombiUpdate).l
@spawnChild:
 move.w $38(a0),d0
 add.w d0,d0
 lea (World_ClawChildTypes).l,a2
 move.w (a2,d0.w),d0
 bsr.w World_SpawnProgram
 bne.w World_Display
 move.w a0,$40(a1)
 move.w obX(a0),obX(a1)
 move.w #16,obY(a1)
 tst.w $38(a0)
 beq.w @next
 move.w #24,obY(a1)
 cmpi.w #1,$38(a0)
 beq.w @next
 move.w obY(a0),obY(a1)
 cmpi.w #2,$38(a0)
 beq.w @next
 move.w #1600,obX(a1)
 move.w #156,obY(a1)
@next:addq.w #1,$38(a0)
 bra.w @children
World_ClawChildTypes:dc.w $40,$44,$5C,$70
World_ChildParent:
 move.w $40(a0),d0
 beq.w @bad
 movea.w d0,a2
 cmpi.l #World_Obj274,(a2)
 bne.w @bad
 cmpi.b #$48,obSubtype(a2)
 bne.w @bad
 ori #4,ccr
 rts
@bad:andi #$FB,ccr
 rts
World_ClawTop:
 bsr.w World_ChildParent
 beq.w @valid
 cmpa.w (World_CabinetPaletteOwner).w,a0
 bne.w World_Delete
 clr.b (World_CabinetPaletteActive).w
 clr.w (World_CabinetPaletteOwner).w
 bra.w World_Delete
@valid:
 move.w a0,(World_CabinetPaletteOwner).w
 move.b #1,(World_CabinetPaletteActive).w
 tst.b obRoutine(a0)
 bne.w @palette
 bsr.w World_Init
 moveq #World_MD_9BE8CA,d0
 move.w #$2000,d1
 bsr.w World_SetMD
@palette:
 btst #3,(World_StageFlagsD).w
 bne.w World_Draw
 tst.w $30(a0)
 beq.w @phaseA
 subq.w #1,$30(a0)
 bne.w @clockB
 addq.b #1,$38(a0)
 andi.b #7,$38(a0)
@phaseA:
 moveq #0,d0
 move.b $38(a0),d0
 lea (World_CabinetDelays).l,a1
 moveq #0,d1
 move.b (a1,d0.w),d1
 move.w d1,$30(a0)
 move.b d0,(World_CabinetPhaseA).w
@clockB:
 tst.w $32(a0)
 beq.w @phaseB
 subq.w #1,$32(a0)
 bne.w World_Draw
 addq.b #1,$3A(a0)
 cmpi.b #10,$3A(a0)
 bcs.w @phaseB
 clr.b $3A(a0)
@phaseB:
 move.w #4,$32(a0)
 move.b $3A(a0),(World_CabinetPhaseB).w
 bra.w World_Draw
World_CabinetDelays:dc.b 2,5,2,5,2,5,2,5
 even
World_ClawCord:
 bsr.w World_ChildParent
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @draw
 bsr.w World_Init
 moveq #WORLD_Frame_Cord0,d0
 bsr.w World_SetFrame
 move.w #5*$80,obPriority(a0)
@draw:jmp (World_CombiCord).l
World_ClawFollower:
 bsr.w World_ChildParent
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @follow
 bsr.w World_Init
 moveq #WORLD_Frame_91_2,d0
 bsr.w World_SetFrame
 move.w #5*$80,obPriority(a0)
@follow:
 ; The original second jaw uses bank91 frames2..5, matching the root's
 ; compound animation. Keeping frame2 fixed leaves half of the claw open.
 moveq #0,d0
 move.b obFrame(a2),d0
 subi.w #WORLD_Frame_Claw0,d0
 addi.w #WORLD_Frame_91_2,d0
 bsr.w World_SetFrame
 move.w obX(a2),obX(a0)
 move.w obY(a2),obY(a0)
 bra.w World_Draw
World_ClawArrow:
 bsr.w World_ChildParent
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @blink
 bsr.w World_Init
 moveq #WORLD_Frame_88_1,d0
 bsr.w World_SetFrame
 move.w #6*$80,obPriority(a0)
 move.w #5,$2E(a0)
@blink:
 ; Original idle arrow is suppressed once a partner has been acquired.
 btst #5,(World_StageFlagsD).w
 bne.w @hide
 subq.w #1,$2E(a0)
 bne.w @phase
 move.w #5,$2E(a0)
 eori.b #1,$30(a0)
@phase:tst.b $30(a0)
 bne.w @hide
 bra.w World_Draw
@hide:bclr #7,obRender(a0)
 rts
World_Announcement:
 ; Original mode3/lowbank5 procedural flash: native source probes show a
 ; full source-index5 fill, not the style2/3 checker suggested by its fields.
 tst.b obRoutine(a0)
 bne.w @tick
 bsr.w World_Init
 moveq #WORLD_Frame_Flash,d0
 bsr.w World_SetFrame
 move.b #160,obActWid(a0)
 clr.w obPriority(a0)
 move.w #4,$2E(a0)
 move.w #1,$30(a0)
@tick:
 bclr #7,obRender(a0)
 subq.w #1,$2E(a0)
 bne.w @done
 move.w #4,$2E(a0)
 subq.w #1,$30(a0)
 bcs.w World_Delete
 move.w (v_screenposx).w,obX(a0)
 move.w (v_screenposy).w,obY(a0)
 addi.w #112,obY(a0)
 bra.w World_Draw
@done:rts
World_ReplaySign:
 tst.b obRoutine(a0)
 bne.w @check
 bsr.w World_Init
 moveq #World_MD_9BE966,d0
 move.w #$C000,d1
 bsr.w World_SetMD
@check:
 bsr.w World_AllFinished
 bne.w @hide
 bra.w World_Display
@hide:bclr #7,obRender(a0)
 bra.w World_Unload
World_AllFinished:
 lea (v_world_progress).w,a1
 moveq #4,d0
@each:cmpi.b #6,(a1)+
 bne.w @not
 dbf d0,@each
 moveq #0,d0
 rts
@not:moveq #1,d0
 rts

World_ResetPaletteMask:
 clr.b (World_RoulettePaletteMask).w
 lea (v_world_progress).w,a1
 moveq #0,d0
@each:cmpi.b #6,(a1)+
 bne.w @next
 bset d0,(World_RoulettePaletteMask).w
@next:addq.w #1,d0
 cmpi.w #5,d0
 bcs.w @each
 rts

World_CameraSavedLeft: equ $FFFF9FD4
World_CameraSavedRight: equ $FFFF9FD6
World_CameraSavedTop: equ $FFFF9FD8
World_CameraSavedBottom: equ $FFFF9FDA
World_CameraActive: equ $FFFF9FDC
World_CameraTargetY: equ $FFFF9FDD
World_CameraTargetX: equ $FFFF9FDE
; Source controls both players while walking them to the machine. Each lock
; belongs to this object; release never clears another object's ownership.
World_Capture:
 jsr (CTTZ_CapturePair).l
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 move.b #1,$33(a1)
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 move.b #1,$33(a1)
@done:rts
World_Release:
 lea (v_player).w,a1
 cmpa.w (v_bbz_effects+8).w,a0
 bne.w @partner
 clr.b $33(a1)
 bset #1,obStatus(a1)
@partner:
 lea (v_tails).w,a1
 cmpa.w (v_bbz_effects+10).w,a0
 bne.w @done
 clr.b $33(a1)
 bset #1,obStatus(a1)
@done:
 jsr (MM_ReleaseTripStanding).l
 jmp (SSZ_Release).l
World_HoldPair:
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w World_HoldActor
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w World_HoldActor
@done:rts
World_HoldActor:
 move.w #2872,d0
 ; Original sub8B4B5E interprets BC as the FOOT coordinate and subtracts
 ; each actor's radius before snapping. Passing BC as its center embeds it
 ; in the hub floor and makes the released player fall through the room.
 move.w #188,d1
 moveq #0,d2
 move.b obHeight(a1),d2
 sub.w d2,d1
 jmp (CTTZ_SnapActor).l
World_WalkPair:
 lea (v_player).w,a1
 btst #0,$3F(a0)
 beq.w @partner
 bsr.w World_WalkActor
@partner:
 lea (v_tails).w,a1
 btst #1,$3F(a0)
 beq.w @done
 bsr.w World_WalkActor
@done:rts
World_WalkActor:
 move.w #2872,d0
 move.w obX(a1),d1
 sub.w d0,d1
 beq.w World_HoldActor
 bmi.w @right
 subq.w #2,obX(a1)
 cmp.w obX(a1),d0
 bhs.w World_HoldActor
 bra.w @motion
@right:addq.w #2,obX(a1)
 cmp.w obX(a1),d0
 bls.w World_HoldActor
@motion:clr.l obVelX(a1)
 clr.w obInertia(a1)
 move.b #id_Walk,obAnim(a1)
 rts
World_CameraBegin:
 move.w (v_limitleft2).w,(World_CameraSavedLeft).w
 move.w (v_limitright2).w,(World_CameraSavedRight).w
 move.w (v_limittop2).w,(World_CameraSavedTop).w
 move.w (v_limitbtm2).w,(World_CameraSavedBottom).w
 move.w (v_screenposx).w,(World_CameraTargetX).w
 move.b (v_screenposy+1).w,(World_CameraTargetY).w
 move.b #1,(World_CameraActive).w
 move.b #2,(f_nobgscroll).w
 rts
World_CameraEnd:
 clr.b (World_CameraActive).w
 clr.b (f_nobgscroll).w
 move.w (World_CameraSavedLeft).w,(v_limitleft2).w
 move.w (World_CameraSavedRight).w,(v_limitright2).w
 move.w (World_CameraSavedTop).w,(v_limittop2).w
 move.w (World_CameraSavedBottom).w,(v_limitbtm1).w
 move.w (World_CameraSavedBottom).w,(v_limitbtm2).w
 rts
World_Roulette:
 tst.b obRoutine(a0)
 bne.w @dispatch
 bsr.w World_Init
 moveq #World_MD_9BE8E8,d0
 moveq #0,d1
 bsr.w World_SetMD
 move.b #24,obWidth(a0)
 move.b #40,obHeight(a0)
 move.w a0,(World_RouletteObject).w
@dispatch:
 move.w $30(a0),d0
 cmpi.w #15,d0
 bhi.w World_Display
 add.w d0,d0
 add.w d0,d0
 lea (World_RouletteStates).l,a1
 movea.l (a1,d0.w),a1
 jsr (a1)
 bra.w World_Draw
World_RouletteStates:
 dc.l World_RWait,World_RWalk,World_RCurtains,World_RBGReady
 dc.l World_RPan,World_ROpenA,World_ROpenB,World_RSpin
 dc.l World_RCloseA,World_RCloseB,World_RSlow,World_RPause
 dc.l World_RPanBack,World_RBanner,World_RDepart,World_RDone
World_RWait:
 cmpi.w #2496,(v_screenposx).w
 bcs.w @done
 tst.w (World_CurrentMachine).w
 bne.w @done
 move.w a0,(World_CurrentMachine).w
 bsr.w World_ResetPaletteMask
 bsr.w World_CameraBegin
 clr.b $3F(a0) ; roulette never owns either actor
 addq.w #1,$30(a0)
@done:rts
World_RWalk:
 addq.w #4,(World_CameraTargetX).w
 cmpi.w #2816,(World_CameraTargetX).w
 bcs.w @done
 move.w #2816,(World_CameraTargetX).w
@curtains:
 ; Prepare the native background while the curtains animate, preserving
 ; the retail roulette clock instead of adding a separate loading pause.
 move.w #16,(World_BGRestoreRows).w
 move.w #2816,(v_limitleft2).w
 move.w #2816,(v_limitright2).w
 bset #4,(World_StageFlagsD).w
 ori.w #$8000,obGfx(a0)
 clr.w $38(a0)
 clr.w $3A(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCurtains:
 bsr.w World_HoldPair
 cmpi.w #2,$38(a0)
 bhs.w @wait
 moveq #$10,d0
 bsr.w World_SpawnProgram
 bne.w @done
 move.w a0,$40(a1)
 move.w #2976,obX(a1)
 move.w #-224,obY(a1)
 move.w $38(a0),$38(a1)
 addq.w #1,$38(a0)
@wait:cmpi.w #2,$3A(a0)
 bne.w @done
 st (World_BGNoShadow).w ; Retail's sub_88912C runs behind closed curtains.
 addq.w #1,$30(a0)
@done:rts
World_RBGReady:
 tst.w (World_BGRestoreRows).w
 bne.s @wait
 move.w #112,(v_limitbtm1).w
 move.w #112,(v_limitbtm2).w
 addq.w #1,$30(a0)
@wait:rts
World_RPan:
 bsr.w World_HoldPair
 addq.b #2,(World_CameraTargetY).w
 cmpi.b #112,(World_CameraTargetY).w
 bls.w @done
 move.b #112,(World_CameraTargetY).w
 move.w #112,(v_limittop2).w
 bsr.w World_AllFinished
 bne.w @open
 ; The original proceeds to an unported final stage. Replay the five
 ; attractions instead, preserving the playable hub without a dead end.
 lea (v_world_progress).w,a1
 moveq #4,d0
@reset:move.b #1,(a1)+
 dbf d0,@reset
 bsr.w World_ResetPaletteMask
@open:subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 move.w #3,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_ROpenA:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:moveq #World_MD_9BE918,d0
 move.w #$8000,d1
 bsr.w World_SetMD
 subi.w #12,obY(a0)
 move.w #5,$2E(a0)
 move.w #2,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_ROpenB:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @spin
 subq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@spin:
 clr.w (World_RouletteIndex).w
 clr.b (v_world_selected).w
 moveq #6,d0
 and.w (v_world_time).w,d0
 lea (World_InitialIntervals).l,a1
 move.w (a1,d0.w),d0
 move.b d0,(World_RouletteInterval).w
 move.b #1,(World_RouletteCounter).w
 move.w #180,(World_RouletteStop).w
 ; Region3 begins with all attractions dark. AdvanceIndex performs the
 ; original clear-old/light-new writes, independently of scenery palettes.
 move.b #$1F,(World_RoulettePaletteMask).w
 bset #6,(World_StageFlagsD).w
 move.w #$98,d0 ; Original MUSIC_1B, Chaotic World.
 jsr (PlaySound).l
 bsr.w World_Release
 addq.w #1,$30(a0)
@done:rts
World_InitialIntervals:dc.w 20,8,16,4
World_RSpin:
 bsr.w World_AdvanceClock
 jsr (CTTZ_AnyTouch).l
 bcc.w @done
 jsr (World_RouletteBump).l
 sfx sfx_Bumper,0,0,0
 move.w #$80,d0
 bsr.w World_SpawnProgram
 move.w #10,$2E(a0)
 move.w #4,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCloseA:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 addq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:moveq #World_MD_9BE8E8,d0
 move.w #$8000,d1
 bsr.w World_SetMD
 addi.w #12,obY(a0)
 move.w #5,$2E(a0)
 move.w #2,$32(a0)
 addq.w #1,$30(a0)
@done:rts
World_RCloseB:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 subq.w #1,$2E(a0)
 bne.w @done
 subq.w #1,$32(a0)
 beq.w @next
 addq.w #4,obY(a0)
 move.w #5,$2E(a0)
 rts
@next:clr.w (v_limittop2).w
 move.w #$99,d0 ; Original MUSIC_29, Decision 2nd.
 jsr (PlaySound).l
 addq.w #1,$30(a0)
@done:rts
World_RSlow:
 bsr.w World_WalkPair
 bsr.w World_SlowClock
 tst.w (World_RouletteStop).w
 bne.w @done
 move.w #96,$2E(a0)
 addq.w #1,$30(a0)
@done:rts
World_RPause:
 bsr.w World_HoldPair
 subq.w #1,$2E(a0)
 bne.w @done
 jsr (World_GetMusic).l
 jsr (PlaySound).l
 addq.w #1,$30(a0)
@done:rts
World_RPanBack:
 bsr.w World_HoldPair
 tst.b (World_CameraTargetY).w
 beq.w @next
 subq.b #2,(World_CameraTargetY).w
 rts
@next:clr.w (v_limitbtm2).w
 addq.w #1,$30(a0)
World_RBanner:
 bsr.w World_HoldPair
 moveq #$50,d0
 bsr.w World_SpawnProgram
 bne.w @done
 move.w a0,$40(a1)
 move.w #3200,obX(a1)
 move.w #184,obY(a1)
 move.w #24,$34(a1)
 move.w a1,$3A(a0) ; launch-pad child
 clr.w $32(a0)
 addq.w #1,$30(a0)
@done:rts
World_RDepart:
 jmp (World_LaunchWait).l
World_RDone:
 jmp (World_LaunchTravel).l
World_AdvanceClock:
 subq.b #1,(World_RouletteCounter).w
 bne.w @done
 move.b (World_RouletteInterval).w,(World_RouletteCounter).w
 bsr.w World_AdvanceIndex
@done:rts
World_AdvanceIndex:
 bsr.w World_AllFinished
 beq.w @done
 move.w (World_RouletteIndex).w,d0
 bset d0,(World_RoulettePaletteMask).w
@try:
 moveq #1,d2
 moveq #6,d0
 and.w (v_world_time).w,d0
 bne.w @evening
 moveq #-1,d2
 bra.w @step
@evening:cmpi.w #4,d0
 bne.w @step
 jsr (RandomNumber).l
 lsr.w #4,d0
 andi.w #3,d0
 move.w d0,d2
 addq.w #1,d2
@step:add.w d2,(World_RouletteIndex).w
 move.w (World_RouletteIndex).w,d0
 bpl.w @upper
 moveq #4,d0
@upper:cmpi.w #5,d0
 bcs.w @check
 moveq #0,d0
@check:move.w d0,(World_RouletteIndex).w
 move.b d0,(v_world_selected).w
 lea (v_world_progress).w,a1
 cmpi.b #6,(a1,d0.w)
 bne.w @selected
 bra.w @try
@selected:bclr d0,(World_RoulettePaletteMask).w
@done:rts
World_SlowClock:
 tst.w (World_RouletteStop).w
 beq.w @done
 subq.w #1,(World_RouletteStop).w
 beq.w @done
 subq.b #1,(World_RouletteCounter).w
 bne.w @done
 move.b (World_RouletteInterval).w,(World_RouletteCounter).w
 addq.b #5,(World_RouletteInterval).w
 bsr.w World_AdvanceIndex
@done:rts
World_Curtain:
 tst.b obRoutine(a0)
 bne.w @move
 bsr.w World_Init
 moveq #World_MD_9BEA7A,d0
 tst.w $38(a0)
 beq.w @map
 moveq #World_MD_9BEACE,d0
@map:move.w #$6000,d1
 bsr.w World_SetMD
 bset #4,obRender(a0)
 move.b #128,obHeight(a0)
@move:
 tst.w $30(a0)
 bne.w @slide
 addq.w #4,obY(a0)
 move.w obY(a0),d0
 cmp.w $44(a0),d0
 blt.w World_Draw
 move.w #1,$30(a0)
@slide:
 addq.w #4,$32(a0)
 tst.w $38(a0)
 beq.w @right
 subq.w #4,obX(a0)
 bra.w @distance
@right:addq.w #4,obX(a0)
@distance:cmpi.w #152,$32(a0)
 bcs.w World_Draw
 move.w $40(a0),d0
 beq.w World_Delete
 movea.w d0,a2
 cmpi.l #World_Obj274,(a2)
 bne.w World_Delete
 addq.w #1,$3A(a2)
 bra.w World_Delete
World_ExitBanner:
 tst.b obRoutine(a0)
 bne.w @dispatch
 bsr.w World_Init
 moveq #World_MD_9BE972,d0
 move.w #$C000,d1
 bsr.w World_SetMD
@dispatch:
 move.w $40(a0),d0
 beq.w World_Delete
 movea.w d0,a2
 cmpi.l #World_Obj274,(a2)
 bne.w World_Delete
 tst.w $30(a0)
 bne.w @hold
 subq.w #1,$34(a0)
 bgt.w @left
 move.w #1,$34(a0)
@left:move.w $34(a0),d0
 sub.w d0,obX(a0)
 cmpi.w #2976,obX(a0)
 bhi.w World_Draw
 move.w #2976,obX(a0)
 move.w #1,$30(a0)
@hold:
 bra.w World_Draw

Map_WorldObjects:
 rept WORLD_Frame_Count
 dc.w @empty-Map_WorldObjects
 endr
@empty:dc.b 0
 even
