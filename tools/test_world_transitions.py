"""World bank transitions: source RGB pixels without serializing emulator state."""
import hashlib,json,os,struct,sys
import test_world_32x as w
from build_title_art import png_pixels
from build_32x_cttz import decode_cttz
from build_world_thumbnails import decode_thumbnail

def scenario(region):
 c=w.core(region);r=json.loads((w.OUT/'world-render-source.json').read_text());bank=(w.OUT/'world-object-bank.bin').read_bytes();sheet=png_pixels(w.ROOT/'artunc/Objects32X/Rings.png',alpha=True)[2]
 def rgb(p):
  rr,g,b,a=p;return((rr*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
 def source_world():
  actual={slot:p0 for slot,p0,pu,pc,group in[struct.unpack_from('>5H',bank,r['palette_program']+i*10)for i in range(r['palette_records'])]};e={}
  for dx,dy,p,flags in r['models'][8][4]:
   off,ww,sh,h,scale=r['primitives'][p];raw=decode_cttz(bank[r['pixel_base']+off:],ww*sh)
   for i,v in enumerate(raw):
    if v:
     a=actual[v]&32767;e[270+dx+i%ww,112+dy+i//ww]=((a&31)<<11)|((((a>>5)&31)*2+1)<<5)|((a>>10)&31)
  return e
 rows=[];targets=[8]
 for old in range(8):targets.extend((old,8))
 for zone in targets:
  c.word(0xff84,1 if len(rows)&1 else 3);c.word(0xfe10,zone*256);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12 and c.byte(0xd005)==2
  start=c.word(0xfe04);c.run(120);updates=(c.word(0xfe04)-start)&65535;assert updates>=119,(zone,updates)
  c.byte(0xf744,1)
  for a in range(0xd000,0xf500,74):w.blank(c,a)
  slot=0xd940;w.long(c,slot,w.address('DisplaySprite'));w.long(c,slot+12,w.address('Map_WorldObjects'if zone==8 else'Map_Ring'));c.byte(slot+4,0x44);c.byte(slot+7,72);c.word(slot+8,0x180);c.word(slot+10,0x8000);c.byte(slot+34,8 if zone==8 else 4);c.word(slot+16,c.word(0xf700)+270);c.word(slot+20,c.word(0xf704)+112);c.run(8);image=w.base.pixels(c)
  e=source_world()if zone==8 else{(266+x,104+y):rgb(sheet[y][64+x])for y in range(16)for x in range(8)if sheet[y][64+x][3]}
  for(x,y),v in e.items():assert image[y][x]==v,('TransitionRGB',zone,x,y,hex(image[y][x]),hex(v))
  rows.append(dict(zone=zone,updates=updates,source_pixels=len(e)));print('TRANSITION',zone,updates,len(e),flush=True)
 result=dict(passed=True,region=region,rom_sha256=hashlib.sha256(w.ROM.read_bytes()).hexdigest(),no_serialization_or_cache_flush=True,all_eight_previous_zones=True,cases=rows)
 (w.OUT/f'test-world-transitions-{region}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True);os._exit(0)
if __name__=='__main__':scenario(sys.argv[1]if len(sys.argv)>1 else'auto')
