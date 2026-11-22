from pathlib import Path
p=Path('_inc/Combi Catcher.asm');s=p.read_text()
s=s.replace(' tst.w (v_playermode).w ; first acquisition belongs to solo Sonic\n bne.w Combi_Display\n','')
s=s.replace(' lea (v_player).w,a1\n moveq #0,d0\n move.b obHeight(a1),d0', ' jsr (Combi_ResolveLeader).l\n move.b d0,(World_CombiLeader).w\n lea (v_player).w,a1\n moveq #0,d0\n move.b obHeight(a1),d0',1)
s=s.replace(' subi.w #19,obY(a1)\n move.b #19,obHeight(a1)', ' moveq #19,d1\n jsr (Combi_TestTails).l\n beq.s @radius\n moveq #15,d1\n@radius:sub.w d1,obY(a1)\n move.b d1,obHeight(a1)',1)
s=s.replace(' bsr.w Combi_Capture\n clr.w $2E(a0)', ' bsr.w Combi_Capture\n move.w (v_tails+obX).w,(World_CombiFollowerX).w\n move.w (v_tails+obY).w,(World_CombiFollowerY).w\n jsr (World_CameraBegin).l\n clr.w $2E(a0)',1)
s=s.replace(' move.w #1,$30(a0)\n bsr.w World_CombiShuffle',' move.w #9,$30(a0)\n bsr.w World_CombiShuffle',1)
s=s.replace(' cmpi.w #7,$2E(a0)',' jsr (Combi_HoldFollower).l\n cmpi.w #6,$2E(a0)',1)
s=s.replace(' dc.l World_CombiSetDown,World_CombiReleasePrize',' dc.l World_CombiSetDown,World_CombiReleasePrize\n dc.l World_CombiEnterBay,World_CombiReturnBay',1)
s=s.replace(' move.w #2,$30(a0)\n@done:rts',' move.w #2,$30(a0)\n ; Choice is committed: the old follower leaves before delivery.\n clr.l (v_tails).w\n clr.l (v_tails_tail).w\n@done:rts',1)
s=s.replace('cmpi.w #100,obY(a0)','cmpi.w #306,obY(a0)',1).replace('move.w #100,obY(a0)','move.w #306,obY(a0)',1)
a=s.index('World_CombiLift:');b=s.index('World_CombiDeliver:',a)
s=s[:a]+'''World_CombiLift:
 subq.w #2,obY(a0)
 cmpi.w #192,obY(a0)
 bhi.s @done
 move.w #192,obY(a0)
 move.w #10,$30(a0)
@done:rts
World_CombiEnterBay:
 move.b #144,(World_CameraTargetY).w
 cmpi.w #192,obY(a0)
 bhs.s @camera
 addq.w #2,obY(a0)
@camera:
 cmpi.w #144,(v_screenposy).w
 bne.s @done
 cmpi.w #192,obY(a0)
 bne.s @done
 move.w #1,$30(a0)
@done:rts
World_CombiReturnBay:
 clr.b (World_CameraTargetY).w
 cmpi.w #64,obY(a0)
 bls.s @camera
 subq.w #2,obY(a0)
@camera:
 tst.w (v_screenposy).w
 bne.s @done
 cmpi.w #64,obY(a0)
 bne.s @done
 move.w #6,$30(a0)
@done:rts
'''+s[b:]
a=s.index(' move.b d0,(v_combi_choice).w');b=s.index('@modeReady:',a)
s=s[:a]+''' move.b d0,(v_combi_choice).w
 move.b (World_CombiLeader).w,d1
 addq.b #1,d1
 move.b d1,(v_combi_leader).w
 move.w #1,(v_playermode).w
 cmpi.b #2,d1
 bne.s @knuckles
 move.w #3,(v_playermode).w
@knuckles:
 cmpi.b #3,d1
 beq.s @knucklesMode
 cmpi.b #2,d0
 bne.s @modeReady
@knucklesMode:move.w #5,(v_playermode).w
'''+s[b:]
s=s.replace(' clr.w (World_CurrentMachine).w\n clr.b (v_lastlamp)', ' clr.w (World_CurrentMachine).w\n jsr (World_CameraEnd).l\n clr.b (v_lastlamp)',1)
s=s.replace('World_CombiCancel:\n bsr.w Combi_Release','World_CombiCancel:\n jsr (World_CameraEnd).l\n bsr.w Combi_Release',1)
s=s.replace('move.w #135,obY(a0)','move.w #341,obY(a0)',1)
a=s.index('World_CombiLabel:');b=s.index('; Secondary renderer',a)
s=s[:a]+'World_CombiLabel:\n bra.w Combi_Delete ; original catcher has no character names\n'+s[b:]
a=s.index('Combi_TestTails:');b=s.index('Combi_LoadSecondaryBank:',a)
s=s[:a]+'''Combi_TestTails:
 move.l d0,-(sp)
 bsr.w Combi_GetLayout
 tst.b d0
 movem.l (sp)+,d0
 bne.s @sonic
 tst.b obSubtype(a0)
 rts
@sonic:ori #4,ccr
 rts
; 0=real Tails bank,1=two Sonic banks,2=Knuckles plus Sonic bank.
Combi_GetLayout:
 moveq #0,d0
 tst.b (v_combi_leader).w
 beq.s @legacy
 cmpi.b #2,(v_combi_leader).w
 beq.s @done
 cmpi.b #1,(v_combi_choice).w
 beq.s @done
 moveq #2,d0
 cmpi.b #3,(v_combi_leader).w
 beq.s @done
 cmpi.b #2,(v_combi_choice).w
 beq.s @done
 moveq #1,d0
@done:rts
@legacy:
 cmpi.b #2,(v_combi_choice).w
 blo.s @done
 moveq #2,d0
 beq.s @done
 moveq #1,d0
 rts
; D0=initial leader renderer channel. Callers preserve the physical role.
Combi_LeaderTag:
 bsr.w Combi_GetLayout
 tst.b (v_combi_leader).w
 beq.s @legacy
 cmpi.b #2,d0
 beq.s @knuckles
 tst.b d0
 bne.s @primary
 cmpi.b #2,(v_combi_leader).w
 beq.s @secondary
 bra.s @primary
@knuckles:
 cmpi.b #3,(v_combi_leader).w
 bne.s @secondary
 bra.s @primary
@legacy:
 cmpi.b #2,(v_combi_choice).w
 beq.s @secondary
 tst.b (v_combi_choice).w
 bne.s @primary
 btst #1,(v_playermode+1).w
 bne.s @secondary
@primary:moveq #0,d0
 rts
@secondary:moveq #1,d0
 rts
Combi_InitFollowerSpecies:
 bsr.w Combi_LeaderTag
 eori.b #1,d0
 move.b d0,obSubtype(a0)
 bra.s Combi_SetRadius
Combi_InitLeaderSpecies:
 bsr.w Combi_LeaderTag
 move.b d0,obSubtype(a0)
Combi_SetRadius:
 move.b #19,obHeight(a0)
 bsr.w Combi_TestTails
 beq.s @done
 move.b #15,obHeight(a0)
@done:rts
Combi_InitParty:
 movem.l d0/a0,-(sp)
 lea (v_player).w,a0
 bsr.w Combi_InitLeaderSpecies
 lea (v_tails).w,a0
 bsr.w Combi_InitFollowerSpecies
 bsr.w Combi_GetLayout
 tst.b d0
 beq.s @resume
 clr.l (v_tails_tail).w
@resume:
 cmpi.b #2,(v_combi_resume).w
 bne.s @done
 clr.b (v_combi_resume).w
 move.w (v_player+obX).w,d0
 addi.w #32,d0
 move.w d0,(v_tails+obX).w
 moveq #188,d0
 sub.b (v_tails+obHeight).w,d0
 move.w d0,(v_tails+obY).w
@done:movem.l (sp)+,d0/a0
 rts
'''+s[b:]
a=s.index(' lea CombiNormalBankList');b=s.index('@send:',a)
s=s[:a]+''' bsr.w Combi_GetLayout
 lea CombiNormalBankList(pc),a0
 tst.b d0
 beq.s @send
 lea CombiSonicBankList(pc),a0
 cmpi.b #2,d0
 bne.s @send
 lea CombiKnucklesBankList(pc),a0
'''+s[b:]
s=s.replace('World_CombiVelocity: equ', 'World_CombiFollowerX: equ $FFFF9FC0\nWorld_CombiFollowerY: equ $FFFF9FC2\nWorld_CombiLeader: equ $FFFF9FC4\nWorld_CombiVelocity: equ')
a=s.index(' moveq #0,d0\n@fill:',s.index('World_CombiShuffle:'));b=s.index(' moveq #5,d3',a)
s=s[:a]+''' moveq #0,d0
 moveq #1,d1
 moveq #0,d2
 move.b (World_CombiLeader).w,d2
 bne.s @fill
 moveq #7,d2
@fill:
 cmp.b d2,d1
 beq.s @skip
 move.b d1,(a1,d0.w)
 addq.w #1,d0
@skip:addq.w #1,d1
 cmpi.w #7,d1
 bls.s @fill
'''+s[b:]
s+='''
; Resolve the active physical leader, including manual swaps and death takeover.
Combi_ResolveLeader:
 bsr.w Combi_LeaderTag
 cmp.b (v_player+obSubtype).w,d0
 bne.s @follower
 moveq #0,d0
 move.b (v_combi_leader).w,d0
 bne.s @configured
 tst.b (v_combi_choice).w
 bne.s @done
 cmpi.w #4,(v_playermode).w
 bhs.s @knuckles
 tst.b (v_player+obSubtype).w
 bne.s @tails
 move.b (v_placeholdercharacter).w,d0
 beq.s @done
 subi.b #3,d0
 rts
@configured:subq.b #1,d0
@done:rts
@follower:
 moveq #0,d0
 move.b (v_combi_choice).w,d0
 beq.s @default
 cmpi.b #7,d0
 bne.s @done
 moveq #0,d0
 rts
@default:
 tst.b (v_player+obSubtype).w
 bne.s @tails
 cmpi.w #4,(v_playermode).w
 bhs.s @knuckles
 rts
@tails:moveq #1,d0
 rts
@knuckles:moveq #2,d0
 rts
Combi_HoldFollower:
 tst.l (v_tails).w
 beq.s @done
 lea (v_tails).w,a1
 move.w (World_CombiFollowerX).w,d0
 move.w (World_CombiFollowerY).w,d1
 jsr (CTTZ_SnapActor).l
@done:rts
'''
p.write_text(s)
p=Path('Variables.asm');s=p.read_text();s+='\nv_combi_leader: equ $FFFFFFE3 ; 0 legacy pair, otherwise leader species+1\n';p.write_text(s)
for f in ['sonic.asm','_inc/Crackers Frontend.asm']:
 p=Path(f);s=p.read_text().replace('clr.w (v_combi_choice).w','clr.b (v_combi_leader).w\n        clr.w (v_combi_choice).w');p.write_text(s)
p=Path('sonic.asm');s=p.read_text().replace('beq.s Sonic_Control\n        move.b #1,obSubtype(a0)','beq.s @combiInit\n        move.b #1,obSubtype(a0)',1).replace('\nSonic_Control:\t; Routine 2','\n@combiInit:jsr (Combi_InitLeaderSpecies).l\nSonic_Control:\t; Routine 2',1);p.write_text(s)
p=Path('_incObj/Tails.asm');s=p.read_text();a=s.index('        cmpi.b #2,(v_combi_choice).w');b=s.index('@speciesReady:',a);s=s[:a]+'        jsr (Combi_InitFollowerSpecies).l\n'+s[b:];a=s.index('        cmpi.b #2,(v_combi_choice).w');b=s.index('        subq.w #4,obY(a0)',a);s=s[:a]+'''        move.l a0,-(sp)
        movea.l a2,a0
        jsr (Combi_TestTails).l
        movea.l (sp)+,a0
        beq.s @frame
'''+s[b:];p.write_text(s)
p=Path('32x/boot.asm');s=p.read_text().replace('        cmpi.b #2,(v_combi_choice).w\n        blo.s @ordinary','        jsr (Combi_TestTails).l\n        bne.s @ordinary',1);p.write_text(s)
