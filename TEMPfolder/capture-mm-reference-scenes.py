import sys,os,ctypes as C,struct,re,json
from pathlib import Path
sys.path.insert(0,'tools');import test_sound as em
ROOT=Path.cwd();ref=ROOT.parent/'chaotix-master';rom=(ref/'out/chaotix.32x').read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(1000)
for a,v in((0xdff2,4),(0xdff4,1),(0xdff6,2),(0xe038,8),(0xe03a,0x1c),(0xdfde,0x18)):c.word(a,v)
c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n);raw=bytearray(b.raw);listing=(ref/'out/chaotix.lst').read_text(errors='replace');loop=int(re.search(r'^([0-9A-F]{8})[^\n]*\bGameLoop:',listing,re.M)[1],16);struct.pack_into('<II',raw,81,loop,0x2300);assert c.dll.retro_unserialize(C.create_string_buffer(bytes(raw)),n);c.run(960);out=ROOT/'exports/Marina Madness/graphics41-scenes';out.mkdir(exist_ok=True);rows=[]
for case,(cx,cy)in enumerate(((345,1724),(740,1636))):
 for tick in range(240):
  for ptr in(0xe034,0xe036):
   a=c.word(ptr)
   for off,val in((8,cx+160),(10,0),(12,cy+115),(14,0),(24,0),(26,0),(28,0),(30,0)):c.word(a+off,val)
  c.word(0xc1de,cx);c.word(0xc1ee,cy);c.run(1)
 p=out/f'original-day-scene{case+1}.png';c.save_frame(str(p));assert c.dll.retro_serialize(b,n);p.with_suffix('.state').write_bytes(b.raw);p.with_suffix('.rgb565').write_bytes(c.frame[0]);row=dict(requested_camera=[cx,cy],actual_camera=[c.word(0xc1de),c.word(0xc1ee)],players=[[c.word(c.word(a)+8),c.word(c.word(a)+12)]for a in(0xe034,0xe036)],capture=str(p));rows.append(row);print(row,flush=True)
(out/'original-scenes.json').write_text(json.dumps(rows,indent=2)+'\n');sys.stdout.flush();os._exit(0)
