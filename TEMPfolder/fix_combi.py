from pathlib import Path
p=Path('_inc/Combi Catcher.asm');s=p.read_text().replace(' moveq #2,d0\n beq.s @done\n moveq #1,d0',' beq.s @legacyKnuckles\n moveq #1,d0\n rts\n@legacyKnuckles:moveq #2,d0',1)
s=s.replace(' jsr (Combi_TestTails).l\n beq.s @radius',' move.l a0,-(sp)\n movea.l a1,a0\n jsr (Combi_TestTails).l\n movea.l (sp)+,a0\n beq.s @radius',1)
# Resume actor foot coordinate is fixed even for Tails leaders.
s=s.replace(' bsr.w Combi_InitLeaderSpecies\n lea (v_tails).w,a0',' bsr.w Combi_InitLeaderSpecies\n cmpi.b #2,(v_combi_resume).w\n bne.s @follower\n moveq #188,d0\n sub.b obHeight(a0),d0\n move.w d0,obY(a0)\n@follower:lea (v_tails).w,a0',1)
p.write_text(s)
# Reserve six stable Sonic preview colors, separate from Knuckles actor palette.
p=Path('tools/build_32x_world.py');s=p.read_text();s=s.replace("source['banks']['1003']=combi_frames()", "source['banks']['1003']=combi_frames()\n preview=source['banks']['1003'][0]\n preview['pixels']=bytes(dict(zip((162,163,164,165,170,171),SLOTS[-6:])).get(v,v)for v in bytes.fromhex(preview['pixels'])).hex()")
s=s.replace("animation_program=len(bank);animation=", "assert not set(hardware)&set(SLOTS[-6:])\n preview_palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes())\n for source,slot in zip((162,163,164,165,170,171),SLOTS[-6:]):\n  color=preview_palette[source];bank.extend(struct.pack('>5H',slot,color,color,color,0))\n animation_program=len(bank);animation=")
s=s.replace("bank,24,len(hardware))","bank,24,len(hardware)+6)")
s=s.replace('palette_records=len(hardware),','palette_records=len(hardware)+6,preview_static_palette_slots=SLOTS[-6:],')
p.write_text(s)
