from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text();a=s.index('\nloc_89D2C0:');print(s[a:a+2000])
