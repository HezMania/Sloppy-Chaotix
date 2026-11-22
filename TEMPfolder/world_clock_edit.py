from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text().replace('World_RouletteStop: equ $FFFF9FA8','World_RouletteStop: equ $FFFF9FA8\nWorld_CabinetPhaseA: equ $FFFF9FAA\nWorld_CabinetPhaseB: equ $FFFF9FAB');s=s.replace(' bne.w World_Draw\n bsr.w World_Init\n moveq #World_MD_9BE8CA',' bne.w @palette\n bsr.w World_Init\n moveq #World_MD_9BE8CA',1).replace(' bsr.w World_SetMD\n bra.w World_Draw\nWorld_ClawCord:',r''' bsr.w World_SetMD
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
World_ClawCord:''',1);p.write_text(s)
