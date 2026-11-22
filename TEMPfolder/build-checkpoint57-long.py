from pathlib import Path
import re,subprocess,struct,hashlib
r=Path.cwd();o=r/'TEMPfolder/checkpoint57-long';o.mkdir(exist_ok=True)
s=(r/'32x/sh2.asm').read_text()
for path in re.findall(r'include "(32x/[^"\n]+\.asm)"',s):
 if '/generated/' in path:continue
 target=o/Path(path).name;target.write_bytes((r/path).read_bytes());s=s.replace(path,str(target.relative_to(r)).replace('\\','/'))
(o/'control.asm').write_text(s)
for n in('control','long'):
 z=s
 if n=='long':
  for f in('object-unmasked.asm',):
   src='mm-long-unmasked.asm'if f=='object-unmasked.asm'else'mm-long-clipped.asm'
   target=o/('long-'+f);target.write_bytes((r/'TEMPfolder'/src).read_bytes());z=z.replace('TEMPfolder/checkpoint57-long/'+f,'TEMPfolder/checkpoint57-long/long-'+f)
 (o/(n+'.asm')).write_text(z)
 p=subprocess.run([str(r/'tools/32x/asmsh.exe'),'/p','/o','psh2,#+,l.,m+',f'TEMPfolder/checkpoint57-long/{n}.asm,TEMPfolder/checkpoint57-long/{n}.bin,,TEMPfolder/checkpoint57-long/{n}.lst'],capture_output=True)
 assert p.returncode==0,p.stdout
 sh=(o/(n+'.bin')).read_bytes();assert len(sh)<=258048,len(sh)
 rom=bytearray((r/'TEMPfolder/mm-release57.32x').read_bytes());oldlen=struct.unpack_from('>I',rom,0x3dc)[0]
 print(n,len(sh),'same57',rom[0xa0000:0xa0000+oldlen]==sh)
 rom[0xa0000:0xa0000+len(sh)]=sh;struct.pack_into('>I',rom,0x3dc,len(sh));struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535);(o/(n+'.32x')).write_bytes(rom)

