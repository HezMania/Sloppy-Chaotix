"""Verify transition art commands and actual native VRAM, not only imported files."""
import ctypes as C,hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_mm_32x as t
from build_32x_sonic import nemesis
ROOT=t.ROOT

def vram(c):
 c.dll.retro_serialize_size.restype=C.c_size_t
 n=c.dll.retro_serialize_size();buffer=C.create_string_buffer(n)
 assert c.dll.retro_serialize(buffer,n)
 raw=buffer.raw;p=12
 while p+5<n:
  kind,size=struct.unpack_from('<BI',raw,p);p+=5
  if kind==3:
   source=raw[p:p+size];out=bytearray(size);out[::2]=source[1::2];out[1::2]=source[::2];return out
  p+=size
 raise AssertionError('Native VRAM missing from state')

def main(region='auto'):
 image=t.ROM.read_bytes();shared=nemesis((ROOT/'artnem/MM Shared Terrain.bin').read_bytes())
 destination=len(shared);command=0x40000000|((destination&0x3fff)<<16)|((destination&0xc000)>>14)
 body=image[t.address('MM_LoadArt'):t.address('MM_GetObjectList')]
 commands=[struct.unpack('>I',m[1])[0]for m in re.finditer(b'\x23\xfc(.{4})\x00\xc0\x00\x04',body,re.S)]
 assert command in commands,('Unique terrain art does not target VRAM',hex(destination),hex(command),list(map(hex,commands)))
 mappings=json.loads((ROOT/'levels/mm-runtime-tile-remaps.json').read_text())['variants']
 mutable=set(map(int,json.loads((ROOT/'artunc/MM Scenery/mutable-first-tiles.json').read_text())['source_tiles']))
 results=[]
 for act in range(5):
  for time in(0,2,4,6):
   stem=f'MM{act+1}-'+('SN'if time>=4 else'MD')
   expected=shared+nemesis((ROOT/f'artnem/{stem} Runtime Terrain.bin').read_bytes())
   animated={mappings[stem][str(i)]for i in mutable}
   static=[i for i in range(len(expected)//32)if i not in animated]
   c=t.core(region,1,act,time,reset_transition_loader=True)
   checked=0
   for elapsed in(0,32):
    if elapsed:c.run(elapsed)
    actual=vram(c)
    bad=[i for i in static if actual[i*32:(i+1)*32]!=expected[i*32:(i+1)*32]]
    assert not bad,('Native static terrain art missing/corrupt',region,act+1,time,elapsed,len(bad),bad[:32])
    checked+=len(static)*64
   results.append(dict(act=act+1,time=time,static_tiles=len(static),source_pixels_checked=checked))
   print('PASS',region,act+1,time,len(static),'static tiles',flush=True)
 report=dict(rom_sha256=hashlib.sha256(image).hexdigest(),region=region,variants=len(results),vram_destination=hex(destination),vdp_command=hex(command),all_static_tiles_checked_after_entry_and_gameplay=True,animated_tiles_checked_separately_by_scenery_oracle=True,results=results)
 (ROOT/f'32x/generated/test-mm-native-vram-art-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(main(sys.argv[1]if len(sys.argv)>1 else'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
