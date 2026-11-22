from pathlib import Path
s=Path('../chaotix-master/src/main.asm').read_text()
for lab in ('off_9D987A','off_8B5E88','unk_9D3224'):
 a=s.index('\n'+lab+':');print(s[a:a+780])
