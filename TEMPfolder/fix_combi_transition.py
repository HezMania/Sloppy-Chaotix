from pathlib import Path
p=Path('32x/player-bank.asm');s=p.read_text();s=s.replace('        mov.l #SonicCacheID,r1\n', '''        ; A same-level character replacement also changes CLUT ownership.
        ; Reinitialize the resident level bank once at this transition so its
        ; palette program and hardware palette cannot retain the old actor.
        mov.l #ObjectArtBank,r1
        mov #-1,r0
        mov.l r0,@r1
        mov.l #SonicCacheID,r1
''',1);p.write_text(s)
p=Path('tools/build_combi_banks.py');s=p.read_text();s=s.replace("knuxpal=None;knuxpairs=None;knuxhud=b'';knuxname=b''", "knuxpal=None;knuxpairs=None;knuxhud=b'';knuxname=b'';overflow=[]")
s=s.replace("b=image[src-0x20a0000:src-0x20a0000+count*4]", "b=image[src-0x20a0000:src-0x20a0000+count*4]\n  if lab('SonicCache')<=dest<lab('SonicCache')+11260:overflow.append((dest,src,count))")
s=s.replace("# A second Sonic portrait", "lists['NormalKnuckles']=(normal+overflow,[])\n lists['Knuckles'][0].extend(overflow)\n # A second Sonic portrait")
p.write_text(s)
p=Path('_inc/Combi Catcher.asm');s=p.read_text().replace(' tst.b d0\n beq.s @send\n lea CombiSonicBankList(pc),a0', ' tst.b d0\n bne.s @clone\n cmpi.w #4,(v_playermode).w\n blo.s @send\n lea CombiNormalKnucklesBankList(pc),a0\n bra.s @send\n@clone:lea CombiSonicBankList(pc),a0',1);p.write_text(s)
