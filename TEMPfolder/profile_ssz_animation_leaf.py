import sys,json,struct,subprocess,re
from pathlib import Path
sys.path.insert(0,'tools')
import test_ssz_32x as t
from test_32x_sonic import address
root=Path.cwd();base=(root/'sonic-engine.32x').read_bytes()
p=root/'TEMPfolder/ssz-animation-leaf';p.mkdir(exist_ok=True)
source=''' org $7FF00
 move.l a5,-(sp)
 lea ($FFFFC700).w,a1
 move.w #128,d0
 sub.w d1,d0
 lsr.w #1,d0
 jmp copy(pc,d0.w)
copy:
'''+(' move.l (a0)+,(a1)+\n'*32)+''' lea ($FFFFC700).w,a0
 jsr ($%X).l
 movea.l (sp)+,a5
 rts
'''%address('BBZ_UploadArt')
(p/'leaf.asm').write_text(source)
r=subprocess.run([str(root/'asm68k.exe'),'/p','/o','ae-','TEMPfolder/ssz-animation-leaf/leaf.asm,TEMPfolder/ssz-animation-leaf/leaf.bin'],capture_output=True);assert not r.returncode,r.stdout
rom=bytearray(base);code=(p/'leaf.bin').read_bytes();rom[0x7ff00:0x7ff00+len(code)]=code
start=address('SSZ_AnimateEarly');end=address('SSZ_UploadTerrainRow');matches=list(re.finditer(bytes.fromhex('2f0d6100')+b'..'+bytes.fromhex('2a5f'),bytes(rom[start:end]),re.S));assert len(matches)==1
at=start+matches[0].start();rom[at:at+8]=struct.pack('>HIH',0x4eb9,0x7ff00,0x4e71)
struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-512)//2)+'H',rom[512:]))&65535)
def core(region):
 t.em.test_rom=lambda:bytes(rom)
 c=t.em.Core(root/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 return c
t.core=core;t.OUT=p;results={}
for mode in (1,3):
 for act in range(5):
  try:r=t.placed_performance('auto',act,mode,True)
  except AssertionError as e:r=e.args[0]
  results[f'{act+1}-{mode}']=r
  print(mode,act+1,r['gameplay_updates'],r['presented_frames'],r['longest_renderer_hold'],flush=True)
(p/'report.json').write_text(json.dumps(results,indent=2)+'\n')
