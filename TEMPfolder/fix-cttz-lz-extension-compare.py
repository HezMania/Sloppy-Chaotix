from pathlib import Path
p=Path('32x/cttz-kernel.asm');s=p.read_text();s=s.replace('''        bf CTTZLZLiteralReady
CTTZLZLiteralExtend:''','''        bf CTTZLZLiteralReady
        mov.w #255,r5
CTTZLZLiteralExtend:''').replace('''        bf CTTZLZMatchReady
CTTZLZMatchExtend:''','''        bf CTTZLZMatchReady
        mov.w #255,r5
CTTZLZMatchExtend:''').replace('        cmp/eq #255,r0','        cmp/eq r5,r0');p.write_bytes(s.encode('ascii'))
