"""Actual switch-child selection and current-player RGB pixels in all four modes."""
import hashlib,json,os,sys
from pathlib import Path
from test_island_32x import core,address,long,blank,base,ROOT,OUT,ROM
from build_32x_sonic import tails_art_sources
from export_sonic_sprites import render,palette
from png_indexed import read

def source(character):
 if character=='Sonic':
  w,h,p,colors=read(ROOT/'artunc/Players/Sonic32X.png');pixels=b''.join(p[y*w+64:y*w+128]for y in range(64));width=64;anchor=32
 else:
  art,maps,scripts,_=tails_art_sources();tail,_,_=render(maps,scripts,art,9,cell=128);body,_,_=render(maps,scripts,art,1,cell=128);pixels=bytes(b or t for b,t in zip(body,tail));width=128;anchor=64;colors=palette(ROOT/'artunc/Players/Sonic and Tails Palette.bin')[0]
 foot=max(i//width-anchor for i,v in enumerate(pixels)if v)+1;offset=20-foot;rgb=[((r*31//255)<<11)|(((g*31//255)*2+1)<<5)|(b*31//255)for r,g,b in colors]
 return {(i%width-anchor,i//width-anchor+offset):rgb[v]for i,v in enumerate(pixels)if v}

def scenario(region):
 results=[];c=core(region,0)
 for mode in range(4):
  if mode:c.word(0xff84,mode);c.word(0xfe02,1);c.run(480)
  c.byte(0xf744,1);long(c,0xd000+74,0);long(c,0xd000+17*74,0)
  for a in range(0xd940,0xf500,74):blank(c,a)
  cx,cy=c.word(0xf700),c.word(0xf704);p=0xd000;q=p+16*74
  for a in(p,q):long(c,a,address('TTZ_Return'));c.byte(a+5,2);c.byte(a+0x2a,2);c.byte(a+0x32,0);c.byte(a+0x33,0);c.word(a+0x34,0);c.word(a+16,cx+160);c.word(a+20,cy+116);c.byte(a+0x1e,19);c.byte(a+0x1f,9)
  for role,label in enumerate(('Island_Obj0F4','Island_Obj0FC')):
   for a in range(0xd940,0xf500,74):blank(c,a)
   obj=0xd940;long(c,obj,address(label));c.word(obj+16,cx+160);c.word(obj+20,cy+140);c.run(12)
   assert c.byte(obj+0x3a)==1,('Actual switch was not pressed',mode,role)
   child=c.word(obj+0x44);assert child and(c.word(child)<<16|c.word(child+2))==address('Island_Indicator')
   character='Tails'if(mode>=2)else'Sonic'
   if role and mode&1:character='Sonic'if mode==3 else'Tails'
   expected_id=21 if character=='Sonic'else 22;assert c.byte(child+0x22)==expected_id,(mode,role,character,c.byte(child+0x22))
   c.run(8);image=base.pixels(c);expected=source(character)
   for(dx,dy),color in expected.items():assert image[112+dy][160+dx]==color,('Current player indicator pixel',mode,role,character,dx,dy,hex(image[112+dy][160+dx]),hex(color))
   results.append(dict(mode=mode,role=role,character=character,source_pixels=len(expected),actual_child_callback=True))
 report=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),cases=results,all_four_modes=True,current_player_palette_exact=True)
 (OUT/f'test-island-indicators-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT',json.dumps(scenario(sys.argv[1]if len(sys.argv)>1 else'auto')),flush=True);os._exit(0)
 except Exception:
  import traceback;traceback.print_exc();sys.stderr.flush();os._exit(1)
