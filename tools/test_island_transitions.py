"""Repeated old-bank/Island entries with no emulator serialization or cache flush."""
import hashlib,json,os,struct,sys
from pathlib import Path
import test_sound as em
from test_island_32x import ROOT,OUT,ROM,address,long,blank,base

def scenario(region):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,3);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 report=json.loads((OUT/'isl-render-source.json').read_text());bank=(OUT/'isl-object-bank.bin').read_bytes();palette=struct.unpack_from('>96H',bank,report['palette_base']);primitive=report['models'][0][4][0][2];offset,w,sh,h,scale=report['primitives'][primitive]
 from build_32x_ssz import decode_stream
 data=decode_stream(bank[report['pixel_base']+offset:],w*sh);dx,dy=report['models'][0][4][0][:2]
 targets=[(7,0,3)]
 for old in range(7):targets.extend(((old,0,1 if old&1 else 3),(7,old%5,3 if old&1 else 1)))
 rows=[]
 # Do not call retro_serialize/RenderState anywhere in this test. That would
 # invalidate PicoDrive's translated code and could conceal bank coherency bugs.
 for zone,act,mode in targets:
  c.word(0xff84,mode);c.word(0xfe10,zone*256+act);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Entry failed',zone,act,mode)
  start=c.word(0xfe04);c.run(120);updates=(c.word(0xfe04)-start)&65535;assert updates>=119,('Transition gameplay stalled',zone,act,mode,updates)
  pixels_checked=0
  if zone==7:
   # Use a real aligned native object slot, searched from the high end.
   slot=next(a for a in reversed(range(0xd940,0xf500,74))if c.word(a)==0 and c.word(a+2)==0);blank(c,slot);long(c,slot,address('DisplaySprite'));long(c,slot+12,address('Map_IslandObjects'));c.byte(slot+4,0x44);c.byte(slot+7,32);c.word(slot+8,0);c.word(slot+16,c.word(0xf700)+270);c.word(slot+20,c.word(0xf704)+112);c.run(8)
   image=base.pixels(c)
   for y in range(h):
    for x in range(w):
     value=data[y*w+x]
     if value:assert image[112+dy+y][270+dx+x]==base.rgb(palette[value]),('Stale Island bank data/code after transition',zone,act,mode,x,y);pixels_checked+=int(bool(value))
  rows.append(dict(zone=zone,act=act,mode=mode,entry_updates=updates,source_object_pixels=pixels_checked));print('TRANSITION',zone,act,mode,updates,pixels_checked,flush=True)
 result=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),cases=rows,no_serialization_or_cache_flush=True,all_seven_existing_zones=True)
 (OUT/f'test-island-transitions-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 try:print('REPORT',json.dumps(scenario(sys.argv[1]if len(sys.argv)>1 else'auto')),flush=True);os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
