from pathlib import Path
root=Path('.');text=Path('sound/s3k/rom.asm').read_text().split('\t!org $80000')[0];text+='\n !org $A0000\n'
for i in range(0x94,0x98):text+=f'WorldSize{i:X}:\n include "sound/s3k/music/Mus{i:X} - World.asm"\n shared WorldSize{i:X}\n'
text+='WorldSizeEnd:\n shared WorldSizeEnd\n';Path('TEMPfolder/world-music-size.asm').write_text(text)
