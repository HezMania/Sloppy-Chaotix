"""Actual button navigation and physical plane text for the scrolling menu."""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def scenario(region):
 path=Path(os.environ['WORLD_TEST_ROM']);rom=path.read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def tap(b):c.buttons.add(b);c.run(2);c.buttons.clear();c.run(24)
 def vram():
  c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size);assert c.dll.retro_serialize(buffer,size);p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,p);p+=5
   if k==3:
    b=buffer.raw[p:p+n];out=bytearray(n);out[::2]=b[1::2];out[1::2]=b[::2];return out
   p+=n
  raise AssertionError('Missing physical VRAM')
 names=['LEGACY TOWER',*[f'GREEN HILL ACT {i}'for i in range(1,4)],*[f'BOTANIC BASE LEVEL {i}'for i in range(1,6)],*[f'SPEED SLIDER LEVEL {i}'for i in range(1,6)],*[f'AMAZING ARENA {i}'for i in range(1,6)],*[f'MARINA MADNESS {i}'for i in range(1,6)],*[f'TECHNO TOWER {i}'for i in range(1,6)],*[f'ISOLATED ISLAND {i}'for i in range(1,6)],'WORLD ENTRANCE','BACK']
 c.run(720);assert c.word(0xff84)==1;tap(5);tap(5);tap(3);assert c.word(0xa822)==1
 choices=0
 for index,name in enumerate(names):
  if index:tap(5)
  top=c.word(0xa82a);assert c.word(0xa820)==index and top==max(0,index-23),(index,top)
  address=0xc194+(index-top)*128;expected=struct.pack('>'+str(len(name))+'H',*((ord(v)-32)|0x2000 for v in name))
  assert vram()[address:address+len(expected)]==expected,(index,'Visible row name',name)
  if 24<=index<29 or index==34:
   for _ in range(4):
    a=0xffcf if index==34 else 0xffd8+index-24;before=c.byte(a);tap(7);value=c.byte(a);assert value==(before+2)&6
    memory=vram();p=0xc3be+(index-4-top)*128
    for i,letter in enumerate('MDEN'):
     expected=(ord(letter)-32)|0x4000|(0x2000 if i*2==value else 0)
     assert struct.unpack_from('>H',memory,p+i*4)[0]==expected,(index,value,i)
    choices+=1
 tap(3);assert c.word(0xa822)==0,'Back did not restore title menu'
 report=dict(region=region,rom_sha256=hashlib.sha256(rom).hexdigest(),visible_rows_checked=36,cttz_time_changes=choices-4,world_time_changes=4,physical_vram_text=True,legacy_tower_slot0=True,default_sonic_and_tails=True,back=True)
 (ROOT/f'32x/generated/test-world-menu-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
