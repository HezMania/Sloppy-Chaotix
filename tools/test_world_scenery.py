"""Actual World Entrance source parallax/palette clocks and physical VDP output."""
import ctypes as C,functools,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as source_address
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(source_address)

def scenario(region):
 path=Path(os.environ['WORLD_TEST_ROM']);image=path.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);source=json.loads((ROOT/'artunc/World Scenery/source.json').read_text())
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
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
 for time,record in enumerate(source['records']):
  c.word(0xfe30,0);c.word(0xff84,0);c.word(0xffe8,time*2);c.byte(0xffcf,time*2);c.word(0xfe10,0x800);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('World entry',time,c.byte(0xf600),c.byte(0xd005))
  for slot in range(128):long(0xd000+slot*74,address('TTZ_Return')if slot<32 else 0)
  c.byte(0xffe1,1);c.word(0xf63a,1);c.run(3);c.byte(0xf744,0);c.byte(0xffa6,1)
  for i in range(128):c.byte(0x9f20+i,0)
  c.byte(0x9f53,255);c.byte(0x9f58,255);c.byte(0x9f5a,255)
  acc=source['initial_accumulators']+[0];oldx=c.word(0xf700);c.word(0x9f50,oldx)
  for i,v in enumerate(acc):long(0x9f20+i*4,v)
  colors=list(struct.unpack('>64H',(ROOT/f'palette/World Entrance {("Morning","Day","Evening","Night")[time]}.bin').read_bytes()));clocks=[];oldkind=None;oldzone=None;lightphase=0;previous_raster=None
  for i,v in enumerate(colors):c.word(0xfb00+i*2,v)
  for i in range(48):c.byte(0xf650+i,0)
  positions=[0,303,304,383,384,389,390,901,902,1215,1216,1856,1857,2303,2304,2368,2369,3152,3153,3583,3584,3664,3665,4111,4112,7600]
  for tick in range(192):
   target=positions[tick%len(positions)];c.word(0xf700,target);c.word(0xd010,target+160);c.word(0xf70a,0);c.word(0xd014,112)
   flag=8 if 15<=tick<24 else 16 if 32<=tick<40 else 48 if 40<=tick<48 else 0;weather=6 if tick>=96 else 255;complete=128 if tick>=144 else 0;c.byte(0x9fa2,flag|complete);c.byte(0x9f58,weather);step();x=c.word(0xf700);delta=((oldx-x+32768)&65535)-32768;oldx=x;v=delta*4096;factors=[2,3,7,8,10,11,13,16,19 if x<1216 else 16,22]
   frozen=bool(flag&16 and not(flag&32 or complete))
   if not frozen:acc=[(a+v*k)&0xffffffff for a,k in zip(acc[:10],factors)]+[(acc[10]-0x4000)&0xffffffff,0]
   assert[c.word(0x9f20+i*4)<<16|c.word(0x9f22+i*4)for i in range(12)]==acc,('Source parallax',time,tick,x)
   section=sum(x>b for b in(389,901,1856,2368,3152,3664));bgx=section//2*512 if not(section&1)else x-(389,1344,2128)[section//2];expected=[0 if i==255 else(-bgx)&65535 if i==254 else acc[i]>>16 for i in record['raster'][section][:224]]
   expected_raster=previous_raster if frozen else [v for bg in expected for v in ((-x)&65535,bg)]
   assert[c.word(0xcc00+i*2)for i in range(448)]==expected_raster,('Source raster',time,tick)
   previous_raster=expected_raster
   if not(flag&8):
    zone=sum(x>=b for b in(384,1216,2304,4112))
    if oldzone!=zone:colors[:32]=record['regional_palettes'][zone];oldzone=zone
    if 304<=x<3584:
     if lightphase<64:colors[source['light_destinations'][lightphase//2]//2]=record['light_colors'][1][lightphase//2];lightphase+=2
    elif lightphase:
     lightphase-=2;colors[source['light_destinations'][lightphase//2]//2]=record['light_colors'][0][lightphase//2]
    kind=0 if weather!=6 else 2 if complete else 1
    if kind!=oldkind:oldkind=kind;lightphase=0;clocks=[[0,0,0]for _ in source['programs'][record['programs'][kind]]]
    for i,g in enumerate(source['programs'][record['programs'][kind]]):
     pos,hold,d=clocks[i];oldhold=hold;hold=(hold-1)&255
     if oldhold==0 or oldhold>=128:pos=0;d=4;hold=g['values'][0][1]
     elif hold==0:
      pos+=d//4
      if pos<0:d=4;pos+=2
      if pos==len(g['values']):
       if g['ending']==65535:pos=0
       else:d=-4;pos-=2
      hold=g['values'][pos][1]
     clocks[i]=[pos,hold,d];colors[g['destination']//2]=g['values'][pos][0]
   assert[c.word(0xfb00+i*2)for i in range(64)]==colors,('Palette',time,tick)
   assert[c.byte(0xf650+i)for i in range(len(clocks)*3)]==[v&255 for row in clocks for v in row],('Palette clocks',time,tick);checks+=1
  assert video(3)[0xfc00:0xff80]==bytes(c.byte(0xcc00+i)for i in range(896))
  # The source lighting ramps retain unused CRAM bits (for example0221).
  # RAM remains source-exact above; the VDP physically stores only0EEE.
  physical=[v&0xeee for v in colors];cram=list(struct.unpack('>64H',video(5)[:128]));assert cram==physical,('physical CRAM',time,[(i,a,e)for i,(a,e)in enumerate(zip(cram,physical))if a!=e])
  c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2)
 result=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),times=4,source_updates_checked=checks,raster_words=checks*224,palette_words=checks*64,native_tile_animation='Original has none');(ROOT/f'32x/generated/test-world-scenery-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print(result)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
 except Exception:traceback.print_exc();sys.exit(1)
