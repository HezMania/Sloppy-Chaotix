from pathlib import Path
p=Path('32x/wall-masks.asm');s=p.read_text().replace('        mov.w @(2,r3),r7\n','        mov.w @(2,r3),r0\n        mov r0,r7\n');p.write_bytes(s.encode('ascii'))
