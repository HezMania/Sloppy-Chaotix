"""Physical hub route: complete background pages and real Z80 music cues."""
import os,sys,struct,json,hashlib,re,ctypes as C,traceback
from pathlib import Path
from collections import Counter
import test_world_objects as route
from convert_ghz_chunks import kos_decode
ROOT=Path(__file__).resolve().parents[1]

def scenario(region,mode,time):
 image=Path(os.environ['WORLD_TEST_ROM']).read_bytes();layout=kos_decode((ROOT/'artunc/World1-MD Packed Layout.kos').read_bytes())
 blocks=list(struct.iter_unpack('>4H',(ROOT/'map16/World Shared Full.bin').read_bytes()));chunks=struct.unpack('>16384H',(ROOT/'map128/World Shared Full.bin').read_bytes());tilemap=json.loads((ROOT/'levels/world-runtime.json').read_text())['source_tile_remap']
 symbols={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/driver.h').read_text())}
 rs={k:int(v,16)for k,v in re.findall(r'#define (\w+) 0x([0-9A-Fa-f]+)',(ROOT/'sound/s3k/rom.h').read_text())};counts=Counter();checked={};songs={}
 def expected(x,y):
  row=struct.unpack_from('>H',layout,8+(y//128)*4+2)[0]&4095;chunk=layout[row+x//128]
  word=chunks[chunk*64+(y%128)//16*8+(x%128)//16];bx=x%16//8;by=y%16//8
  value=blocks[word&1023][(1-by if word&0x800 else by)*2+(1-bx if word&0x400 else bx)]^((word&0xc00)<<1)
  return(value&0xf800)|tilemap[str(value&2047)]
 def observe(c,event,phase):
  counts[phase]+=1;bg=event=='cabinet' or phase==7 and counts[7]==4
  song=0x94+time//2 if event=='cabinet' else 0x98 if phase==7 and counts[7]==4 else 0x99 if phase==10 and counts[10]==4 else 0x94+time//2 if phase==12 and counts[12]==4 else None
  if not bg and song is None:return
  c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();buffer=C.create_string_buffer(n);assert c.dll.retro_serialize(buffer,n);raw=buffer.raw;p=12;data={}
  while p+5<n:
   k,l=struct.unpack_from('<BI',raw,p);p+=5
   if not l:break
   data[k]=raw[p:p+l];p+=l
  if bg:
   start=c.word(0xf708);assert start==(512 if event=='cabinet'else 1024),(event,start)
   vram=bytearray(data[3]);vram[::2]=data[3][1::2];vram[1::2]=data[3][::2];pixels=0
   for y in range(0,256,8):
    for x in range(0,512,8):
     want=expected(start+x,y);actual=struct.unpack_from('>H',vram,0xe000+y//8*128+x//8*2)[0]
     assert want==actual,('Hub background source page',region,mode,time,event,x,y,hex(want),hex(actual));pixels+=1
   checked[event]=pixels
   if event=='roulette':assert data[8][12]==0x81,('Retail roulette shadow/highlight mode',hex(data[8][12]))
  if song is not None:
   zram=data[4];first=symbols['zTracksStart'];pc=struct.unpack_from('<H',zram,first+symbols['TrackSize']+3)[0]
   lo=0x8000|rs[f'Music{song:02X}']&0x7fff;end=0x8000|rs[f'MusicWorld{song:02X}End']&0x7fff
   assert lo<=pc<end,('Actual music cue',region,mode,time,event,phase,hex(song),hex(pc),hex(lo),hex(end))
   songs['cabinet'if event=='cabinet'else str(phase)]=hex(song)
 route.scenario(region,mode,time,observe)
 assert set(checked)=={'cabinet','roulette'}and set(songs)=={'cabinet','7','10','12'},(checked,songs)
 return dict(region=region,mode=mode,time=time,rom_sha256=hashlib.sha256(image).hexdigest(),complete_source_plane_words=checked,actual_z80_music=songs,physical_original_route=True,retail_roulette_shadow_highlight_disabled=True)
if __name__=='__main__':
 try:
  result=scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]));(ROOT/('32x/generated/test-world-background-route-'+'-'.join(sys.argv[1:])+'.json')).write_text(json.dumps(result,indent=2));print('BACKGROUND_REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)

