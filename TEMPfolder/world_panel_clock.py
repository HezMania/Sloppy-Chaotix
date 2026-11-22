from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index('World_ClawPanel:\n');b=s.index('World_Claw:\n',a);s=s[:a]+r'''World_ClawPanel:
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
'''+s[b:];p.write_text(s)
