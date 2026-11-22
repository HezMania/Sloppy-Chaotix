from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text()
for label in ('unk_89787C','off_897892','unk_897BD2','off_897BDA','unk_89D932','unk_89D9A6','off_89DAC8','unk_89E1F8','unk_8A0824','unk_9D98AE','unk_89D60C'):
 a=s.index('\n'+label+':');print(s[a:a+430])
