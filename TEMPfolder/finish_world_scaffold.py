from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index(' lea (World_DefaultPrizes).l');b=s.index(' btst #0,(v_playermode+1).w',a);s=s[:a]+s[b:];a=s.index('World_DefaultPrizes:');b=s.index('\nWorld_Init:',a);s=s[:a]+s[b:];s=s.replace(' dc.l World_PrizeActor,World_PrizeActor,World_NightStar,World_NightCloud',' dc.l World_ClawArrow,World_Hidden,World_NightStar,World_NightCloud');s=s.replace(' dc.l World_Prize,World_ClawControl,World_ClawFX6C,World_ClawFX6C',' dc.l World_Hidden,World_Hidden,World_Hidden,World_Hidden');s=s.replace(' dc.l World_ExitBanner,World_Blank,World_ClawFX68,World_ClawFollower',' dc.l World_ExitBanner,World_Blank,World_Hidden,World_ClawFollower');s=s.replace('Map_WorldObjects:\n','''; Cabinet children are owned by their original source program, never by a
; character-selection adaptation. The inactive machine does not capture actors.
World_ClawPanel:
 tst.b obRoutine(a0)
 bne.w World_Display
 bsr.w World_Init
 moveq #WORLD_Frame_88_0,d0
 bsr.w World_SetFrame
 bra.w World_Display
World_Claw:
 tst.b obRoutine(a0)
 bne.w @children
 bsr.w World_Init
 moveq #WORLD_Frame_Claw0,d0
 bsr.w World_SetFrame
 move.w a0,(World_ClawObject).w
@children:
 cmpi.w #4,$38(a0)
 bhs.w World_Display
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
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w World_Draw
 bsr.w World_Init
 moveq #World_MD_9BE8CA,d0
 move.w #$2000,d1
 bsr.w World_SetMD
 bra.w World_Draw
World_ClawCord:
 bsr.w World_ChildParent
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @draw
 bsr.w World_Init
 moveq #WORLD_Frame_Cord0,d0
 bsr.w World_SetFrame
@draw:move.w obX(a2),obX(a0)
 bra.w World_Draw
World_ClawFollower:
 bsr.w World_ChildParent
 bne.w World_Delete
 tst.b obRoutine(a0)
 bne.w @follow
 bsr.w World_Init
 moveq #WORLD_Frame_91_2,d0
 bsr.w World_SetFrame
@follow:move.w obX(a2),obX(a0)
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
 ; Program80 is the original four-pulse roulette impact flash.
 tst.b obRoutine(a0)
 bne.w @tick
 bsr.w World_Init
 move.w #16,$2E(a0)
@tick:subq.w #1,$2E(a0)
 bmi.w World_Delete
 rts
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
 jmp (CTTZ_Unload).l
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

Map_WorldObjects:
''');p.write_text(s)
