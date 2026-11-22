"""Direct supplied-PNG oracle for commonFX RLE, row tails, flips and clipping."""
import array,ctypes as C,hashlib,itertools,json,os,struct,sys,traceback
from pathlib import Path
import test_mm_32x as t
import test_sound as em
from build_title_art import png_pixels
ROOT=t.ROOT;OBJ=0xd940

def main(region='auto'):
 image=t.ROM.read_bytes();em.test_rom=lambda:image;c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region);c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xff8e,2);c.word(0xff00,0x500);c.word(0xfe02,1);c.run(480);assert c.word(0xfe10)==0x500 and c.word(0xfe02)==0;c.byte(0xf744,1);c.byte(0xfe1e,0);c.word(0xfe20,17);c.word(0xfe22,0);c.word(0xfe24,0)
 for a in range(0xd000,0xf500,74):t.blank(c,a)
 t.long(c,0xd000,t.address('DisplaySprite'));c.byte(0xd005,2);c.byte(0xd004,4);c.word(0xd010,c.word(0xf700)-256);c.word(0xd014,c.word(0xf704)+112)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def capture():
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12;chunks={}
  while at+5<len(raw):
   k,n=struct.unpack_from('<BI',raw,at);at+=5
   if not n:break
   chunks[k]=raw[at:at+n];at+=n
  fb=chunks[37];ram=bytearray(len(fb));ram[::2]=fb[1::2];ram[1::2]=fb[::2];bank=struct.unpack_from('<H',chunks[32],0x4a)[0]&1;base=bank*131072
  pixels=b''.join(ram[base+struct.unpack_from('>H',ram,base+y*2)[0]*2:base+struct.unpack_from('>H',ram,base+y*2)[0]*2+320]for y in range(224));palette=struct.unpack('<256H',chunks[38]);lut=[t.rgb(v)for v in palette]
  return array.array('H',(lut[p]for p in pixels)).tobytes()
 def stable():
  c.run(8);previous=capture()
  for _ in range(8):
   c.run(2);current=capture()
   if current==previous:return current
   previous=current
  raise AssertionError('Static FX fixture did not settle')
 blank=stable();sheet=png_pixels(ROOT/'artunc/Objects32X/Explosions.png',alpha=True)[2];frames=[];dimensions=[]
 def rgb(p):
  r,g,b,a=p;return ((r*31+127)//255)<<11|(((g*31+127)//255)*2+1)<<5|((b*31+127)//255)
 for left,width in((0,16),(16,24),(40,32),(88,32),(120,48),(168,48),(216,48),(264,48)):
  points={(x,y):rgb(row[left+x])for y,row in enumerate(sheet)for x in range(width)if row[left+x][3]};x0=min(x for x,y in points)&~1;x1=(max(x for x,y in points)+2)&~1;y0=min(y for x,y in points);y1=max(y for x,y in points)+1
  frames.append({(x-x0-(x1-x0)//2,y-y0-(y1-y0)//2):v for(x,y),v in points.items()});dimensions.append([x1-x0,y1-y0])
 sites=[(160+a,112)for a in range(4)]+[(-4,112),(324,112),(160,-4),(160,228),(319,0),(319,223)];cases=checked=0
 for frame,flip,(x,y)in itertools.product(range(8),range(4),sites):
  t.blank(c,OBJ);t.long(c,OBJ,t.address('DisplaySprite'));t.long(c,OBJ+12,t.address('Map_ExplodeItem'));c.byte(OBJ+4,0x44|flip);c.byte(OBJ+7,32);c.byte(OBJ+0x22,frame);c.word(OBJ+8,0x80);c.word(OBJ+10,0x8000);c.word(OBJ+16,(c.word(0xf700)+x)&65535);c.word(OBJ+20,(c.word(0xf704)+y)&65535)
  actual=stable();expected=bytearray(blank);visible=0
  for(dx,dy),color in frames[frame].items():
   px=x+(-dx-1 if flip&1 else dx);py=y+(-dy-1 if flip&2 else dy)
   if 0<=px<320 and 0<=py<224:struct.pack_into('<H',expected,(py*320+px)*2,color);visible+=1
  assert actual==expected,('FX source/transparent pixels differ',frame,flip,x,y,[(i//2%320,i//640,a,b)for i,(a,b)in enumerate(zip(actual,expected))if a!=b][:16])
  assert visible>0;checked+=visible;cases+=1
 assert t.ROM.read_bytes()==image;report=dict(region=region,rom_path=str(t.ROM.resolve()),rom_sha256=hashlib.sha256(image).hexdigest(),cases=cases,source_opaque_pixels=checked,dimensions=dimensions,production_deferred_stage_transaction=True,all8_frames_all4_flips=True,all4_xmod4=True,edges_and_corners=True,entire320x224_rgb565_transparency_exact=True,dedicated146_149_RLE_and_odd_width_row_tails=True)
 (t.OUT/f'test-fx-unmasked-source-pixels-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
