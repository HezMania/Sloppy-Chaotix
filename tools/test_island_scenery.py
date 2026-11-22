"""Actual Island source parallax/palette clocks and physical224-line VDP output."""
import ctypes as C,functools,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as source_address
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(source_address)
def scenario(region):
 path=Path(os.environ['ISLAND_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);source=json.loads((ROOT/'artunc/Island Scenery/source.json').read_text())
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def s16(v):return v-65536 if v&32768 else v
 def step():
  old=c.word(0xfe04);c.buttons.add(8);c.run(1);c.buttons.clear();c.run(4);assert(c.word(0xfe04)-old)&65535==1
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 def video(kind):
  assert c.dll.retro_serialize(buffer,size);at=12
  while at+5<size:
   k,n=struct.unpack_from('<BI',buffer.raw,at);at+=5
   if k==kind:raw=buffer.raw[at:at+n];out=bytearray(n);out[::2]=raw[1::2];out[1::2]=raw[::2];return out
   at+=n
  raise AssertionError(kind)
 c.run(720);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);checks=0
 for phase,record in enumerate(source['records']):
  c.word(0xfe30,0);c.word(0xff84,0);c.word(0xfe10,0x700+phase);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Island entry',phase,c.byte(0xf600),c.byte(0xd005))
  assert c.word(0xffde)==max(0,phase-1)*2
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xffe1,1);c.word(0xf63a,1);c.run(3);c.byte(0xf744,0);c.byte(0xffa6,1)
  # Preserve the independent registry, which no scenery update may touch.
  registry=bytes((i*7+3)&255 for i in range(32))
  for i,v in enumerate(registry):c.byte(0x9fe0+i,v)
  for i in range(22):long(0x9f20+i*4,0)
  c.word(0x9f78,c.word(0xf700));coeff=list(range(1,19))+[18,19,20,22];acc=[0]*22;oldx=c.word(0xf700);bgy=c.word(0xf70c)
  colors=struct.unpack('>64H',(ROOT/'palette'/f'Isolated Island {phase+1} {("Morning","Day","Evening","Night")[max(0,phase-1)]}.bin').read_bytes());colors=list(colors)
  for i,v in enumerate(colors):c.word(0xfb00+i*2,v)
  for i in range(48):c.byte(0xf650+i,0)
  programs=source['programs'][record['palette_program']];clocks=[[0,0,0]for _ in programs]
  for tick in range(128):
   flag=8 if 15<=tick<24 else 0;c.byte(0x9fdc,flag);step();x=c.word(0xf700);y=c.word(0xf704);delta=s16((oldx-x)&65535);oldx=x;acc=[(a+delta*k*2048)&0xffffffff for a,k in zip(acc,coeff)]
   assert[c.word(0x9f20+i*4)<<16|c.word(0x9f22+i*4)for i in range(22)]==acc,('Source parallax',phase,tick)
   bgy=(bgy+max(-16,min(16,s16((y//record['divisor']-bgy)&65535))))&65535;assert c.word(0xf70c)==bgy,('Vertical BG',phase,tick)
   expected=[0 if i==255 else acc[i]>>16 for i in record['raster'][bgy:bgy+224]];assert len(expected)==224
   assert[c.word(0xcc02+i*4)for i in range(224)]==expected and all(c.word(0xcc00+i*4)==(-x)&65535 for i in range(224)),('Source raster',phase,tick)
   if not(phase==4 and flag):
    for i,g in enumerate(programs):
     pos,hold,d=clocks[i];hold=(hold-1)&255
     if hold>=128:pos=0;d=4;hold=g['values'][0][1]
     elif hold==0:
      pos+=d//4
      if pos<0:d=4;pos+=2
      if pos==len(g['values']):
       if g['ending']==65535:pos=0
       else:d=-4;pos-=2
      hold=g['values'][pos][1]
     clocks[i]=[pos,hold,d];colors[g['destination']//2]=g['values'][pos][0]
   assert[c.word(0xfb00+i*2)for i in range(64)]==colors,('Palette',phase,tick)
   assert[c.byte(0xf650+i)for i in range(len(clocks)*3)]==[v&255 for row in clocks for v in row],('Palette clocks',phase,tick)
   assert bytes(c.byte(0x9fe0+i)for i in range(32))==registry,'Scenery clobbered object registry';checks+=1
  assert video(3)[0xfc00:0xff80]==bytes(c.byte(0xcc00+i)for i in range(896))
  assert video(5)[:128]==struct.pack('>64H',*colors)
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
 result=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),sections=5,source_updates_checked=checks,raster_words=checks*224,palette_words=checks*64,registry_preserved=True,native_tile_animation='Original has none');(ROOT/f'32x/generated/test-island-scenery-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)
