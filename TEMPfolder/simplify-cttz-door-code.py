from pathlib import Path
p=Path('32x/cttz-models68k.asm');s=p.read_text();s=s.replace('''        cmpi.w #3,d2
        blo.s @doorVariant
        subi.w #CTTZ_Frame_090_0-CTTZ_Frame_08C_0,d2
        addq.w #3,d2
@doorVariant:
''','');p.write_bytes(s.encode('ascii'))
