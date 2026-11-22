"""Original CTTZ arch silhouette and conditional actor-priority proof."""
import hashlib,json,os,struct,sys
from test_cttz_32x import *
def effects(region,mode=0):
 c=core(region);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):blank(c,a)
 p=0xd000;display=address('DisplaySprite');long(c,p,display);c.byte(p+0x22,1);c.byte(p+0x26,0);c.byte(p+0x2a,0)
 c.word(p+0x34,0)
 c.byte(p+4,4);c.word(p+10,0x780);c.byte(0xf570,0);c.word(0xf56e,0)
 tail=address('v_tails_tail')&65535
 if mode==2:long(c,tail,display)
 def place(x,y):
  c.word(p+16,x);c.word(p+20,y)
  if mode==2:c.word(tail+16,x);c.word(tail+20,y)
 cx,cy=c.word(0xf700),c.word(0xf704);place(cx-256,cy+112);c.run(8);background=base.pixels(c)
 place(cx+160,cy+112);c.run(8);normal=base.pixels(c)
 c.word(0xf56e,1200);c.byte(0xf570,1);c.run(8);small=base.pixels(c);checked=0
 for dy in range(-24,25):
  for dx in range(-24,25):
   x,y=160+2*dx,112+2*dy
   if normal[y][x]!=background[y][x]:
    assert small[112+dy][160+dx]==normal[y][x],('Primary half-size pixel',mode,dx,dy,hex(small[112+dy][160+dx]),hex(normal[y][x]))
    checked+=1
 assert checked>30,('No visible body/tail source coverage',mode,checked)
 c.byte(0xf570,0);c.word(0xf56e,0);c.run(8)
 arch_checks=0
 if mode==0:
  # Position the visible player against the original arch's opaque pillar.
  obj=0xd940;report=json.loads((OUT/'cttz-render-source.json').read_text());bank=(OUT/'cttz-object-bank.bin').read_bytes()
  f=json.loads((ROOT/'artunc/CTTZ Chaotix/Source.json').read_text())['source']['banks']['40'][45]
  colors=struct.unpack_from('>96H',bank,struct.unpack_from('>I',bank,report['palette_base']+4)[0]);raw=bytes.fromhex(f['pixels'])
  shape={(160+f['x']+x,112+f['y']+y):base.rgb(colors[report['source_color_map'][str(v)]]) for y in range(f['height']) for x in range(f['width']) if (v:=raw[y*f['width']+x])}
  best=[];bestx=0;body=None
  for ox in (-48,-32,32,48):
   c.word(p+16,cx+160+ox);c.run(8);candidate=base.pixels(c)
   points=[(x,y) for (x,y),color in shape.items() if candidate[y][x]!=background[y][x] and candidate[y][x]!=color]
   if len(points)>len(best):best=points;bestx=ox;body=candidate
  assert len(best)>10,('Arch/body fixture has no overlap',len(best))
  c.word(p+16,cx+160+bestx)
  long(c,obj,display);long(c,obj+12,address('Map_CTTZObjects'));c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
  c.byte(obj+0x22,report['public_models']['CTTZ_Frame_008_0']);c.word(obj+16,cx+160);c.word(obj+20,cy+112)
  c.word(obj+10,0);c.run(8);front=base.pixels(c)
  for x,y in best:assert front[y][x]==body[y][x],('Inactive arch masked the player',x,y)
  c.word(obj+10,8);c.run(8);behind=base.pixels(c)
  for x,y in best:assert behind[y][x]==shape[x,y],('Active arch failed to cover player',x,y,hex(behind[y][x]),hex(shape[x,y]))
  arch_checks=len(best)
 result=dict(region=region,mode=mode,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),half_size_pixels=checked,arch_priority_pixels=arch_checks)
 (OUT/f'test-cttz-render-effects-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n');return result

if __name__=='__main__':
 try:r=effects(sys.argv[1]if len(sys.argv)>1 else'auto');print('REPORT',json.dumps(r),flush=True);os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
