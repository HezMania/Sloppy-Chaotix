from pathlib import Path
import subprocess,struct
r=Path.cwd();o=r/'TEMPfolder/checkpoint-fullblue'
s=(o/'sh2.asm').read_text().replace('TEMPfolder/checkpoint-fullblue/object-frames.asm','32x/generated/object-frames.asm').replace('TEMPfolder/checkpoint-fullblue/object-pixels.bin','32x/generated/object-pixels.bin')
(o/'control.asm').write_text(s)
p=subprocess.run([str(r/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+','TEMPfolder/checkpoint-fullblue/control.asm,TEMPfolder/checkpoint-fullblue/control.bin,,TEMPfolder/checkpoint-fullblue/control.lst'],capture_output=True);assert p.returncode==0
shader=(o/'control.bin').read_bytes();rom=bytearray((r/'TEMPfolder/mm-release48.32x').read_bytes());rom[0xa0000:0xa0000+len(shader)]=shader;struct.pack_into('>I',rom,0x3dc,len(shader));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(o/'control.32x').write_bytes(rom)
