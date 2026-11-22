"""Original CTTZ raster equations, palette programs, resident atlas and physical VDP pixels."""
import ctypes as C,functools,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from import_cttz_scenery import palettes,raster
ROOT=Path(__file__).resolve().parents[1]
address=functools.lru_cache(None)(address)
def scenario(region):
 path=Path(os.environ.get('CTTZ_TEST_ROM',ROOT/'sonic-engine.32x'));rom=path.read_bytes();em.test_rom=lambda:rom;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 source=json.loads((ROOT/'artunc/CTTZ Scenery/source.json').read_text());maps=json.loads((ROOT/'levels/cttz-runtime-tile-remaps.json').read_text())['variants'];atlas=(ROOT/'artunc/CTTZ Scenery/Animation Pixels.bin').read_bytes()
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def readlong(a):return c.word(a)<<16|c.word(a+2)
 def signed(v):return v-65536 if v&32768 else v
 def step():
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert(c.word(0xfe04)-old)&65535==1,'Single step'
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def video(kind):
  assert c.dll.retro_serialize(buffer,size);p=12
  while p+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,p);p+=5
   if k==kind:
    raw=buffer.raw[p:p+n];out=bytearray(n);out[::2]=raw[1::2];out[1::2]=raw[::2];return out
   p+=n
  raise AssertionError(kind)
 def advance(group,clock):
  pos,hold,d=clock;hold=(hold-1)&255
  if hold>=128:pos=0;d=4;hold=group['values'][0][1]
  elif hold==0:
   pos+=d//4
   if pos<0:d=4;pos+=2
   if pos==len(group['values']):
    if group['ending']==65535:pos=0
    else:d=-4;pos-=2
   hold=group['values'][pos][1]
  return[pos,hold,d]
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);motion_checks=raster_checks=color_checks=tile_checks=0
 for stage in source['stages']:
  level,time=stage['level'],stage['time'];c.word(0xfe30,0);c.word(0xff84,0);c.word(0xffd6,time*2);c.word(0xfe10,0x600+level-1);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Entry',level,time,c.byte(0xf600),c.byte(0xd005))
  assert not any(c.byte(0x9ff2+i)for i in range(14)),('Foreign MM candidate cache corrupted CTTZ workspace',level,time,[c.byte(0x9ff2+i)for i in range(14)])
  assert c.byte(0xff9f)==1 and bytes(c.byte(0x9000+i)for i in range(2048))==atlas,('Resident atlas',level,time)
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xffe1,1);c.word(0xf63a,1);c.run(3);c.byte(0xf744,0)
  acc=[0]*49
  for i in range(49):long(0x9f20+i*4,0)
  c.word(0x9fe4,c.word(0xf700));c.word(0x9fe6,c.word(0xfe04));c.byte(0xffa6,1)
  for i in range(48):c.byte(0xf650+i,0)
  for i,v in enumerate(stage['palette']):c.word(0xfb00+i*2,v)
  palette=stage['palette'].copy();clocks=[[0,0,0]for _ in range(5)];oldx=c.word(0xf700);bgy=c.word(0xf70c)
  programs=[palettes(table,level,time)for table in('off_9B9C14','off_9B9B94','off_9B9BD4')];rows=raster(level,time,stage['background'][6])
  assert programs==[source['programs'][key]for key in stage['programs']]
  for tick in range(160):
   direction=1 if tick<24 else -1 if tick<48 else 0 if tick<64 else 1;pause=8 if 12<=tick<20 or 70<=tick<76 else 0;freeze=8 if 32<=tick<40 else 0
   c.byte(0x9fea,direction&255);c.byte(0x9fec,pause);c.byte(0x9feb,freeze);step();x=c.word(0xf700);y=c.word(0xf704);delta=signed((oldx-x)&65535);oldx=x
   for i in range(1,33):acc[i]=(acc[i]+delta*(4096+(i-1)*64))&0xffffffff
   acc[0]=(acc[0]+delta*6144)&0xffffffff;acc[48]=(acc[48]+delta*14336)&0xffffffff
   for i in range(33,43):acc[i]=(acc[i]+delta*(22528+(i-33)*8192))&0xffffffff
   rates={43:0x4000,44:0xc000,45:0x14000}if time!=3 else{43:0x2000,44:0x6000,45:0xc000,46:0x4000,47:0x8000}
   for i,rate in rates.items():acc[i]=(acc[i]+delta*4096-rate)&0xffffffff
   actual=[readlong(0x9f20+i*4)for i in range(49)];assert actual==acc,('Source accumulator',level,time,tick,[(i,a,b)for i,(a,b)in enumerate(zip(actual,acc))if a!=b]);motion_checks+=49
   if not freeze:bgy=(bgy+max(-16,min(16,signed((y//5-bgy)&65535))))&65535
   assert c.word(0xf70c)==bgy,('Vertical camera',level,time,tick,c.word(0xf70c),bgy)
   expected=[0 if index==255 else acc[index]>>16 for index in rows[bgy:bgy+224]];assert len(expected)==224
   assert [c.word(0xcc02+i*4)for i in range(224)]==expected,('Source raster',level,time,tick);assert all(c.word(0xcc00+i*4)==(-x)&65535 for i in range(224));raster_checks+=224
   if not pause:
    selected=[(i,g)for i,g in enumerate(programs[0])]
    if direction:selected +=[(i+2,g)for i,g in enumerate(programs[1 if direction>0 else 2])]
    for i,g in selected:clocks[i]=advance(g,clocks[i]);palette[g['destination']//2]=g['values'][clocks[i][0]][0]
   assert[c.byte(0xf650+i)for i in range(15)]==[v&255 for row in clocks for v in row],('Source palette clocks',level,time,tick)
   assert[c.word(0xfb00+i*2)for i in range(64)]==palette,('Source palette colors',level,time,tick);color_checks+=64
  hardware=video(3);assert hardware[0xfc00:0xff80]==bytes(c.byte(0xcc00+i)for i in range(896)),('Physical224line Hscroll',level,time)
  assert video(5)[:128]==struct.pack('>64H',*palette),('Physical CRAM',level,time)
  c.byte(0x9feb,0);c.byte(0x9fec,0);c.byte(0xf744,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2);mapping=maps[f'CTTZ{level}-'+('MD'if time!=3 else'SN')];seen=set()
  # The flag above deliberately deletes the source animator. Reload to prove
  # fresh-stage re-creation, rather than reviving a deleted object artificially.
  deleted_pose=c.byte(0xf7b0);c.run(8);assert c.byte(0xf7b0)==deleted_pose,'Deleted source animator revived'
  c.word(0xfe30,0);c.word(0xfe02,1);c.run(480)
  for tick in range(40):
   c.run(1);vram=video(3);pose=c.byte(0xf7b0)-1;assert 0<=pose<4;seen.add(pose)
   for i in range(16):
    dest=mapping[str(759+i)]*32;at=pose*512+i*32;assert vram[dest:dest+32]==atlas[at:at+32],('Physical animated tile',level,time,pose,i);tile_checks+=1
  assert seen==set(range(4)),('All four source poses',level,time,seen)
 report=dict(region=region,rom=str(path),sha256=hashlib.sha256(rom).hexdigest(),variants=20,motion_values=motion_checks,raster_pixels=raster_checks,palette_colors=color_checks,animated_tiles=tile_checks,status='PASS')
 (ROOT/f'32x/generated/test-cttz-scenery-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(report,flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)

