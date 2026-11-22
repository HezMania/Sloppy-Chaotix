from pathlib import Path
p=Path('_inc/World Objects.asm');s=p.read_text();a=s.index('World_Curtain:\n');b=s.index('World_ExitBanner:',a);part=s[a:b].replace(' bsr.w World_SetMD\n@move:', ' bsr.w World_SetMD\n bset #4,obRender(a0)\n move.b #128,obHeight(a0)\n@move:',1);s=s[:a]+part+s[b:];p.write_text(s)
