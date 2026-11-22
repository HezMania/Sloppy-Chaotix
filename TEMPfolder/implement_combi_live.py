from pathlib import Path
p=Path('_inc/Combi Catcher.asm');s=p.read_text();s=s.replace(' jsr (World_CameraBegin).l\n clr.w $2E(a0)', ' jsr (World_CameraBegin).l\n move.w (World_CameraTargetX).w,(World_CombiCameraX).w\n move.b (World_CameraTargetY).w,(World_CombiCameraY).w\n move.w #1552,(World_CameraTargetX).w\n clr.w $2E(a0)',1)
s=s.replace(' dc.l World_CombiEnterBay,World_CombiReturnBay',' dc.l World_CombiEnterBay,World_CombiReturnBay,World_CombiCancelPan',1)
s=s.replace('World_CombiEnterBay:\n move.b #144', 'World_CombiEnterBay:\n cmpi.w #1552,(v_screenposx).w\n bne.s @done\n move.b #144',1)
a=s.index(' clr.b (v_placeholdercharacter).w\n move.b #1,(v_combi_resume).w');b=s.index('World_CombiMoveX:',a)
s=s[:a]+''' clr.b (v_placeholdercharacter).w
 ; Bank-switch once at delivery; retain the displayed picture and hub state.
 movem.l d0-d7/a0-a6,-(sp)
 jsr (Knuckles_LoadBankLive).l
 jsr (Combi_InstallParty).l
 movem.l (sp)+,d0-d7/a0-a6
 bra.w World_CombiFinish
@done:rts
World_CombiCancel:
 move.w (World_CombiCameraX).w,(World_CameraTargetX).w
 move.b (World_CombiCameraY).w,(World_CameraTargetY).w
 move.w #11,$30(a0)
 rts
World_CombiCancelPan:
 cmpi.w #64,obY(a0)
 bls.s @camera
 subq.w #2,obY(a0)
@camera:
 move.w (World_CameraTargetX).w,d0
 cmp.w (v_screenposx).w,d0
 bne.s @done
 moveq #0,d0
 move.b (World_CameraTargetY).w,d0
 cmp.w (v_screenposy).w,d0
 bne.s @done
 cmpi.w #64,obY(a0)
 bhi.s @done
 bra.w World_CombiFinish
@done:rts
World_CombiFinish:
 jsr (World_CameraEnd).l
 bsr.w Combi_Release
 clr.w (World_CurrentMachine).w
 clr.w $30(a0)
 clr.w $2E(a0)
 clr.w (World_CombiStop).w
 jsr (World_GetMusic).l
 jsr (PlaySound).l
 move.w #1712,obX(a0)
 move.w #64,obY(a0)
 moveq #WORLD_Frame_Claw0,d0
 bra.w Combi_SetFrame
'''+s[b:]
s=s.replace('World_CombiFollowerX: equ', 'World_CombiCameraX: equ $FFFF9FC6\nWorld_CombiCameraY: equ $FFFF9FC8\nWorld_CombiFollowerX: equ',1)
s+='''
; Install only the new party records. Do not clear level objects, counters,
; scenery clocks, collectibles or the hub progression/roulette state.
Combi_InstallParty:
 lea (v_tails).w,a1
 moveq #0,d0
 moveq #object_size/2-1,d1
@clearFollower:move.w d0,(a1)+
 dbf d1,@clearFollower
 lea (v_tails_tail).w,a1
 moveq #object_size/2-1,d1
@clearTail:move.w d0,(a1)+
 dbf d1,@clearTail
 lea (v_tailscpu).w,a1
 moveq #15,d1
@clearAI:move.l d0,(a1)+
 dbf d1,@clearAI
 move.w #6,(v_tailscpu).w
 lea (v_player).w,a0
 bsr.w Combi_InitLeaderSpecies
 jsr (Player_RestoreMap).l
 lea (v_tails).w,a0
 move.l #TailsFollower,(a0)
 move.b #2,obRoutine(a0)
 move.b #9,obWidth(a0)
 move.b #$18,obActWid(a0)
 move.b #4,obRender(a0)
 move.w #2*$80,obPriority(a0)
 bsr.w Combi_InitFollowerSpecies
 jsr (Player_RestoreMap).l
 move.w (v_player+obX).w,d0
 addi.w #32,d0
 move.w d0,obX(a0)
 move.w #188,d0
 moveq #0,d1
 move.b obHeight(a0),d1
 sub.w d1,d0
 move.w d0,obY(a0)
 move.b (v_player+obStatus).w,d0
 andi.b #1,d0
 move.b d0,obStatus(a0)
 bsr.w Combi_GetLayout
 tst.b d0
 bne.s @dust
 move.l #TailsTail,(v_tails_tail).w
@dust:
 move.l #SpinDust,(v_objspace+19*object_size).w
 clr.b (v_objspace+19*object_size+obRoutine).w
 move.b #1,(v_objspace+19*object_size+obSubtype).w
 move.b #30,(v_wtr_routine).w
 clr.b (v_water_tick2).w
 clr.b (v_combi_resume).w
 move.b #$FF,(v_tailsframe).w
 move.b #$FF,(v_tailframe).w
 move.b #$FF,(v_dustframe).w
 lea (v_tracksonic).w,a1
 lea (v_playerhistory).w,a2
 move.w (v_player+obX).w,d0
 swap d0
 move.w (v_player+obY).w,d0
 moveq #63,d1
@history:
 move.l d0,(a1)+
 clr.l (a2)+
 dbf d1,@history
 clr.w (v_trackpos).w
 rts
'''
p.write_text(s)
p=Path('_incObj/Knuckles.asm');s=p.read_text().replace('        move.w sr,-(sp)\n        move.w #$2700,sr', '        moveq #-1,d0\n        bra.s Knuckles_BankBegin\nKnuckles_LoadBankLive:\n        movem.l d0-d3/a0,-(sp)\n        moveq #-2,d0\nKnuckles_BankBegin:\n        move.w sr,-(sp)\n        move.w #$2700,sr',1).replace('        move.w #$FFFF,($A15122).l\n        ; Pre-level', '        move.w d0,($A15122).l\n        ; Pre-level',1);p.write_text(s)
p=Path('32x/sh2.asm');s=p.read_text();s=s.replace('        cmp/eq #-1,r0\n        bf ReadCommand\n        mov.l #$20004100,r1', '''        cmp/eq #-1,r0
        bt BankParkBlank
        cmp/eq #-2,r0
        bf ReadCommand
        mov #2,r0
        bra BankParkReady
        nop
BankParkBlank:
        mov.l #$20004100,r1''',1).replace('        mov.w r0,@r1\n        mov.l #$20004028,r1\n        mov #1,r0', '        mov.w r0,@r1\nBankParkReady:\n        mov.l #$20000000+PlayerBankLive,r1\n        mov.l r0,@r1\n        mov.l #$20004028,r1\n        mov #1,r0',1)
s=s.replace('SwapBuffer:\n        mov.l #$2000410A,r1', '''SwapBuffer:
        sts.l pr,@-r15
        mov.l #PlayerBankCommitPalette,r0
        jsr @r0
        nop
        lds.l @r15+,pr
        mov.l #$2000410A,r1''',1)
s=s.replace('        include "32x/object-bank.asm"', '        include "32x/player-bank-live.asm"\n        include "32x/object-bank.asm"',1);p.write_text(s)
p=Path('32x/player-bank.asm');s=p.read_text().replace('        mov #1,r0\n        mov.l r0,@r4\n        mov.l #$FFFFFE92,r4', '''        mov.l #$20000000+PlayerBankLive,r0
        mov.l @r0,r0
        tst r0,r0
        bf PlayerBankDirtyReady
        mov #1,r0
PlayerBankDirtyReady:
        mov.l r0,@r4
        mov.l #$FFFFFE92,r4''',1)
s=s.replace('        mov #0,r0\n        mov.l r0,@r1\n        mov.l #$FFFFFE92,r1', '        mov r0,r3\n        mov #0,r0\n        mov.l r0,@r1\n        mov.l #$FFFFFE92,r1',1)
s=s.replace('        mov.l #ObjectArtBank,r1\n        mov #-1,r0\n        mov.l r0,@r1\n        mov.l #SonicCacheID,r1', '''        mov r3,r0
        cmp/eq #2,r0
        bf PlayerBankOrdinaryRefresh
        mov.l #PlayerPalettePending,r1
        mov #1,r0
        mov.l r0,@r1
        bra PlayerBankInvalidateActors
        nop
PlayerBankOrdinaryRefresh:
        mov.l #ObjectArtBank,r1
        mov #-1,r0
        mov.l r0,@r1
PlayerBankInvalidateActors:
        mov.l #SonicCacheID,r1''',1);p.write_text(s)
p=Path('tools/build_combi_banks.py');s=p.read_text().replace("lists['Knuckles'][0].extend(overflow)", "lists['Knuckles']=(lists['Knuckles'][0]+overflow,lists['Knuckles'][1])");p.write_text(s)
