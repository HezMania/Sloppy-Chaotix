from pathlib import Path
p=Path('32x/aa-mesh-kernel.asm');s=p.read_text().replace('        add #64,r5\n        mov r5,r0\n        and #255,r0','        mov r5,r0\n        add #64,r0\n        and #255,r0').replace('cmp/le r4,r0','cmp/ge r0,r4').replace('cmp/le r0,r8','cmp/ge r8,r0').replace('cmp/le r1,r7','cmp/ge r7,r1').replace('cmp/le r0,r3','cmp/ge r3,r0');p.write_text(s)
p=Path('32x/boot.asm');s=p.read_text();a=s.index('Mars_SendStage:');b=s.index('        moveq #0,d2',a);s=s[:a]+s[a:b].replace('bne.s @unchanged','bne.w @unchanged')+s[b:];p.write_text(s)
