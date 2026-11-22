"""Full source MM framebuffer and clipped dirty-restore oracle, both banks."""
import ctypes as C,hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'

def scenario(region):
 source=json.loads((OUT/'mm-render-source.json').read_text());contract=json.loads((ROOT/'artunc/MM Chaotix/Source.json').read_text())
 original_path=t.ROM;image=bytearray(original_path.read_bytes());signature=bytes.fromhex('60e3c810');at=image.find(signature);assert at>=0 and image.find(signature,at+1)<0 and image[at+6:at+10]==bytes.fromhex('000b0009')
 # Test-only HUD drawing suppression, installed before boot/I-cache fill.
 # Native HUD callback remains live solely to retain the display-enable bit.
 image[at:at+4]=bytes.fromhex('000b0009');struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);probe=ROOT/f'TEMPfolder/mm-gradient-probe-{os.getpid()}.32x';probe.write_bytes(image)
 t.ROM=probe
 try:c=t.core(region,0,0,0)
 finally:t.ROM=original_path
 c.byte(0xf744,1)
 hud_callback=c.word(0xd04a)<<16|c.word(0xd04c)
 for slot in range(128):t.long(c,0xd000+slot*74,0)
 # Keep the HUD packet's display-enable flag so common object overlays still
 # run. Suppress only unrelated HUD painting in this isolated visual fixture.
 t.long(c,0xd04a,hud_callback)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buffer=C.create_string_buffer(size)
 c.run(12)
 def chunks():
  assert c.dll.retro_serialize(buffer,size);raw=buffer.raw;at=12;out={}
  while at+5<size:
   kind,n=struct.unpack_from('<BI',raw,at);at+=5
   if not n:break
   out[kind]=raw[at:at+n];at+=n
  return out
 canvases=[]
 for night in (0,1):
  original=bytes.fromhex(source['backdrop_pixels'][night]);assert len(original)==320*224
  canvases.append(bytes(0 if not v else 64+v-96 for v in original))
 checked=cases=painted_cases=0
 def verify(act,time,tag):
  nonlocal checked,cases
  data=chunks();raw=data[37];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];expected=canvases[int(time==3)]
  assert struct.unpack_from('<H',data[32],0x40)[0]&0x83==1
  for slot in range(64,80):assert struct.unpack_from('<H',data[38],slot*2)[0]==contract['palettes'][act*4+time][slot-64]^0x8000,('Palette',act,time,slot)
  for bank in range(2):
   for y in range(224):
    actual=ram[bank*131072+512+y*512:bank*131072+512+y*512+320];want=expected[y*320:(y+1)*320]
    if actual!=want:
     x=next(i for i,(a,b)in enumerate(zip(actual,want))if a!=b);raise AssertionError(('Full source backdrop',tag,act,time,bank,x,y,actual[x],want[x]))
    checked+=320
  cases+=1
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x500+act);c.word(0xff8e,time*2);c.run(12);verify(act,time,'variant')
 # Exercise actual dirty rectangles through source bridge, flyer and gate
 # dimensions. Four-pixel destination rounding and right/bottom clipping are
 # performed by the real renderer, never simulated by this oracle.
 probes=[(-64,112),(0,112),(1,112),(2,112),(3,112),(7,112),(159,112),(249,112),(313,112),(319,112),(320,112),(240,-8),(240,0),(240,7),(240,217),(240,224),(0,0),(319,223)]
 models=[source['public_models'][name]for name in('MM_Frame_140_0','MM_Frame_0E0_0','MM_Frame_15C_0')]
 bank=(OUT/'mm-object-bank.bin').read_bytes();model_points={}
 for model in models:
  points=[]
  for dx,dy,primitive,flags in source['models'][model][4]:
   offset,w,sh,height,scale=source['primitives'][primitive];data=t.unrle(bank[source['pixel_base']+offset:],w*sh)
   for y in range(height):
    sy=(height-1-y if flags&2 else y)*scale//256
    if sy>=sh:continue
    for x in range(w):
     color=data[sy*w+(w-1-x if flags&1 else x)]
     if color:points.append((dx+x,dy+y))
  assert points;model_points[model]=points
 obj=0xd940
 for time in range(4):
  c.word(0xfe10,0x500);c.word(0xff8e,time*2);c.run(12);verify(0,time,'before dirty')
  for model in models:
   for x,y in probes:
    t.blank(c,obj);t.long(c,obj,t.address('Mars_QueueMMObject'));t.long(c,obj+12,t.address('Map_MMObjects'));c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180);c.word(obj+0x3e,256);c.byte(obj+0x22,model)
    c.word(obj+16,(c.word(0xf700)+x)&65535);c.word(obj+20,(c.word(0xf704)+y)&65535);c.run(8)
    visible=[(x+px,y+py)for px,py in model_points[model]if 0<=x+px<320 and 0<=y+py<224]
    if visible:
     dirty=chunks()[37];ram=bytearray(len(dirty));ram[::2]=dirty[1::2];ram[1::2]=dirty[::2];expected=canvases[int(time==3)]
     # The non-displayed bank may already be cleared for the next frame.
     # Require real paint in at least one bank before testing restoration.
     assert any(ram[framebuffer*131072+512+py*512+px]!=expected[py*320+px]for framebuffer in range(2)for px,py in visible),('Dirty model never painted',model,x,y,time)
     painted_cases+=1
    t.long(c,obj,0);c.run(8);verify(0,time,('clipped restore',model,x,y))
 return dict(region=region,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),test_only_hud_paint_suppressed=True,test_rom_sha256=hashlib.sha256(image).hexdigest(),stage_time_variants=20,full_framebuffer_cases=cases,source_indexed_pixels_checked=checked,both_framebuffer_banks=True,clipped_restore_models=len(models),clipped_positions=len(probes),all_four_times_dirty_restore=True,nonvacuous_painted_dirty_cases=painted_cases,source_backdrop_capture_proof='exports/Marina Madness/backdrop-source-proof.json')
if __name__=='__main__':
 try:
  region=sys.argv[1]if len(sys.argv)>1 else'auto';report=scenario(region);(OUT/f'test-mm-gradient-full-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)

