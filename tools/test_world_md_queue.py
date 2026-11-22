"""Original six-byte MD map geometry through the actual queued S1 SAT builder."""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup);P=0xD000;O=P+60*74

def scenario(region='auto'):
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 asm=f''' org $FFFFA300
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
 org $FFFFA340
 jsr (${address('World_SetMD'):X}).l
 jsr (${address('World_DrawMD'):X}).l
 move.l d7,($FFFFA3B0).w
 jsr (${address('BuildSprites'):X}).l
 rts
'''
 stem=ROOT/f'TEMPfolder/world-md-sat-{region}';stem.with_suffix('.asm').write_text(asm);p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert p.returncode==0,p.stdout+p.stderr
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 c.run(720);c.word(0xFF84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480)
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA300+i,b)
 c.word(0xA3D0,0);c.word(0xA3D2,0);long(P,0xFFFFA300);c.run(2);c.word(0xF700,0);c.word(0xF704,0);c.word(0xFE08,0)
 maps={m['source']:m for m in json.loads((ROOT/'artunc/World Scenery/native-decoration-runtime.json').read_text())['maps']};cases=pieces=0
 for index,flip,offset in itertools.product((15,16),range(4),(-220,-124,0,112)):
  for n in range(74):c.byte(O+n,0)
  long(O,address('World_Curtain'));c.byte(O+4,0x14|flip);c.byte(O+0x1e,128);c.byte(O+7,112);c.word(O+8,0x380);c.word(O+16,160);logical_y=(224 if flip&2 else 0)+offset;c.word(O+20,logical_y)
  for off in range(0,1024,128):c.word(0xAC00+off,0)
  regs=[0]*15;regs[0]=index;regs[1]=0x6000;regs[7]=0x13579BDF;regs[8]=0xFFFF0000+O;regs[13]=0xFFFFA340
  for i,v in enumerate(regs):long(0xA400+i*4,v)
  token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xA3D2)==token:break
  assert c.word(0xA3D2)==token
  assert ptr(0xA3B0)==0x13579BDF,'World mapping/queue helper clobbered executorD7'
  bias=-96 if flip&2 else 96
  assert c.word(O+20)==(logical_y+bias)&65535,('Render origin was not persistent through pointer queue',index,flip,offset,c.word(O+20),logical_y+bias)
  source=maps['unk_9BEA7A'if index==15 else'unk_9BEACE']['pieces'];assert c.byte(0xF62C)==len(source),(index,flip,offset,c.byte(0xF62C),len(source))
  for i,(ys,pattern,xs)in enumerate(source):
   size=ys>>12;dy=ys&4095;dy=dy-4096 if dy&2048 else dy;dx=xs&32767;dx=dx-32768 if dx&16384 else dx;width=((size>>2&3)+1)*8;height=((size&3)+1)*8;tile=(pattern+0x6000)&65535
   if flip&1:dx=-dx-width;tile^=0x800
   if flip&2:dy=-dy-height;tile^=0x1000
   expected=((logical_y+dy+128)&65535,size,tile,(160+dx+128)&511)
   a=0xF800+i*8;actual=(c.word(a),c.byte(a+2),c.word(a+4),c.word(a+6));assert actual==expected,('Original native SAT geometry mismatch',index,flip,offset,i,actual,expected);pieces+=1
  cases+=1
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),actual_native_SAT_cases=cases,original_piece_positions_sizes_patterns=pieces,all_four_flips=True,partially_visible_top_and_bottom=True,persistent_96_pixel_origin_bias=True,explicit_128_radius_for_224_pixel_curtain=True,queued_pointer_semantics_verified=True,d7_preserved_before_external_sprite_builder=True)
 (ROOT/f'32x/generated/test-world-md-sat-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

