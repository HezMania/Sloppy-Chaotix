import sys,os,re,json
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
rom=bytearray(Path('TEMPfolder/egg-barrier.32x').read_bytes());ls=Path('TEMPfolder/egg-barrier.lst').read_text();a=int(re.search(r'^([0-9A-F]{8})[^\n]*\bEB_QueuePolygon:',ls,re.M)[1],16);rom[a:a+2]=b'\x4e\x75';rom[0x18e:0x190]=(sum(int.from_bytes(rom[i:i+2],'big') for i in range(0x200,len(rom),2))&65535).to_bytes(2,'big');em.test_rom=lambda:bytes(rom)
c=em.Core(Path('tools/32x/picodrive_libretro.dll'));c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
c.byte(0xffec,1);c.word(0xfe30,0);c.byte(0xffcd,0);c.byte(0xf76c,0);c.word(0xff00,0x504);c.word(0xfe02,1)
for tick in range(8):
 c.run(120);root=c.word(0x9e80)
 print(tick,'zone',hex(c.word(0xfe10)),'flag',c.byte(0xffec),'pending',hex(c.word(0xff00)),'mode',c.byte(0xf600),'root',hex(root),'hp',c.word(0x9eee),'P',hex(c.word(0xd010)),hex(c.word(0xd014)),'camera',hex(c.word(0xf700)),hex(c.word(0xf704)),'phase',hex(c.byte(root+0x25))if root else None,flush=True)
 c.save_frame(str(Path('TEMPfolder/egg-nopoly-%02d.png'%tick).resolve()))
import ctypes as C
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);c.dll.retro_serialize(b,n);Path('TEMPfolder/egg-inspect.state').write_bytes(b.raw)
print('poses',[[hex(c.word(0xc800+i*6+j))for j in(0,2,4)]for i in range(c.word(0xf590))],flush=True)
sys.stdout.flush();os._exit(0)

