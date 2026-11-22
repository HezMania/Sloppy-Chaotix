from pathlib import Path
p=Path('_inc/Combi Catcher.asm');s=p.read_text().replace(' move.w (v_player+obX).w,$44(a0)\n move.w (v_player+obY).w,$36(a0)', ' move.w #$640,$44(a0) ; original left Combi capsule\n move.w #188,d0\n sub.w d1,d0\n move.w d0,$36(a0)',1)
s=s.replace(' move.w (v_tails+obX).w,(World_CombiFollowerX).w\n move.w (v_tails+obY).w,(World_CombiFollowerY).w', ''' move.w #$680,(World_CombiFollowerX).w
 move.w #188,d0
 moveq #0,d1
 move.b (v_tails+obHeight).w,d1
 sub.w d1,d0
 move.w d0,(World_CombiFollowerY).w''',1)
s=s.replace('World_CombiDeliver:\n move.w $44(a0),d0\n addi.w #32,d0', 'World_CombiDeliver:\n move.w $44(a0),d0\n addi.w #64,d0',1)
a=s.index('Combi_InstallParty:');s=s[:a]+s[a:].replace(' addi.w #32,d0',' addi.w #64,d0',1);p.write_text(s)
p=Path('tools/build_combi_banks.py');s=p.read_text().replace(" lists['NormalKnuckles']=(normal+overflow,[])\n",'');s=s.replace(" normal.append((ptr,0x20a0000+ptr-0x6000000,1))", " normal.append((ptr,0x20a0000+ptr-0x6000000,1))\n lists['NormalKnuckles']=(normal+overflow,[])");p.write_text(s)
