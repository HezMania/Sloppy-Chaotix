"""Read-only live custom-arena chunk-RAM audit; no workspace ownership adoption."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
def ids(layout):
 fw,bw,fh,bh=struct.unpack_from('>4H',layout)
 result=[]
 for side,w,h in((0,fw,fh),(1,bw,bh)):
  for y in range(h):
   p=struct.unpack_from('>H',layout,8+y*4+side*2)[0]-0x8000
   assert 0<=p<=4096-w
   result.extend(layout[p:p+w])
 return result

def main():
 path=Path(os.environ['ENGINE_TEST_ROM']);rom=path.read_bytes();em.test_rom=lambda:rom
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff84,1);c.byte(0xff97,0);c.byte(0xffe3,0);c.word(0xfff6,0)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 rows=[]
 for enc,stage,tag in((3,0x304,'SSZ'),(5,0x604,'CTTZ'),(7,0x800,'Kai')):
  request_stage(c,stage,encounter=enc);settled=0
  for _ in range(1800):
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   settled=settled+1 if c.byte(0xf600)==12 and c.byte(0xff8d)==enc and c.byte(0xd005)==2 else 0
   if settled==120:break
  assert settled==120,tag
  layout=bytes(c.byte(0x8000+i)for i in range(4096));source=(R/f'artunc/Chaotix Boss Arenas/{tag} Layout.bin').read_bytes()
  assert layout[:0xf00]==source[:0xf00],tag
  chunk=(R/f'artunc/Chaotix Boss Arenas/{tag} Chunks.bin').read_bytes();n=len(chunk)//128;assert max(ids(layout))<n
  assert bytes(c.byte(i)for i in range(len(chunk)))==chunk,(tag,'Installed native chunks differ')
  remap=[]
  if tag=='Kai':remap=[v for v, in struct.iter_unpack('>H',(R/'artunc/Chaotix Boss Arenas/Kai ChunkRemap.bin').read_bytes())if v!=65535];assert max(remap)<n
  observations=[]
  for frames in(0,120,600):
   for _ in range(frames):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   gap=bytes(c.byte(0x2000+i)for i in range(0x1c00));assert gap==bytes(len(gap)),(tag,frames,'Proposed RAM was written')
   observations.append(dict(frames=frames,all_zero=True))
  rows.append(dict(encounter=enc,tag=tag,live_layout_max_chunk=max(ids(layout)),native_chunk_count=n,native_chunk_end=hex(0xff0000+len(chunk)),Kai_dynamic_remap_max=max(remap)if remap else None,unused_2000_3bff=observations))
 report=dict(rom_sha256=hashlib.sha256(rom).hexdigest(),cases=rows,read_only=True,proposed_workspace=[0xff2000,0xff3c00],workspace_bytes=0x1c00,ownership_adopted=False,scope='Only live installed custom3/5/7 arenas; transition loaders clear full chunk RAM, source-query mirror remains6000+, other bosses excluded')
 (R/'32x/generated/audit-boss-custom-chunk-ram.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
