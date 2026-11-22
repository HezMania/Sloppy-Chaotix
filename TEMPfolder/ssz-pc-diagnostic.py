import sys;sys.path.insert(0,'tools')
"""Shipping-ROM SSZ model pixels, original RGB555 palettes and busy timing."""
import json,os,struct,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address
from build_32x_ssz import unrle
from test_ring_loss import RenderState
ROOT=Path(r'F:\SonLVL\Dissasemblies\Sonic Engine');OUT=ROOT/'32x/generated'
def pixels(c):
 raw,w,h,pitch,fmt=c.frame
 assert fmt==2
 return [struct.unpack_from('<'+str(w)+'H',raw,y*pitch) for y in range(h)]
def core(region):
 em.test_rom=lambda:(ROOT/'sonic-engine.32x').read_bytes()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 return c
def long(c,a,v):c.word(a,v>>16);c.word(a+2,v)
def blank(c,a):
 for i in range(0x4a):c.byte(a+i,0)

def source_integrity(report,bank):
 # Compare decoded bank data with the preserved original source pixels and
 # original twenty RGB555 palettes, independently of model record generation.
 contract=json.loads((ROOT/'artunc/SSZ Chaotix/Source.json').read_text())
 source=contract['source'];count=0
 for key,f in report['frames'].items():
  b,i=map(int,key.split(':'));original=source['banks'][str(b)][i]
  assert all(f[n]==original[n] for n in ('x','y','width','height'))
  decoded=unrle(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for time,palette in enumerate(contract['palettes']):
   actual=struct.unpack_from('>96H',bank,report['palette_base']+time*192)
   for old,new in zip(bytes.fromhex(original['pixels']),decoded):
    if not old:assert not new;continue
    r,g,b=source['palette'][old]
    expected=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    if 96<=old&127<128:expected=0x8000|palette[(old&127)-96]
    assert actual[new]==expected,('Original RGB555 pixel',key,time,old,new)
   count+=len(decoded)
 return count
def scenario(region):
 c=core(region);c.word(0xfe10,0x300);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2 and not c.byte(0xfc44)
 c.byte(0xf744,1);idle=address('TTZ_Return')
 long(c,0xd000,idle);c.run(4)
 for a in range(0xd940,0xf500,0x4a):blank(c,a)
 obj=0xd940;display=address('DisplaySprite');mapping=address('Map_SSZObjects')
 long(c,obj,display);long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 report=json.loads((OUT/'ssz-render-source.json').read_text());bank=(OUT/'ssz-object-bank.bin').read_bytes();checked=0;models=0
 original_checked=source_integrity(report,bank)
 def expected(frame,act,time,flip=0):
  palette=struct.unpack_from('>96H',bank,report['palette_base']+(act*4+time)*192);result={}
  parts=report['models'][frame][4]
  for dx,dy,p,flags in parts:
   offset,w,sh,h,scale=report['primitives'][p];data=unrle(bank[report['pixel_base']+offset:],w*sh)
   if flip&1:dx=-dx-w
   if flip&2:dy=-dy-h
   flags^=flip
   for y in range(h):
    yy=(h-1-y if flags&2 else y)*scale//256
    if yy>=sh:continue
    for x in range(w):
     index=data[yy*w+(w-1-x if flags&1 else x)]
     if not index:continue
     px,py=160+dx+x,112+dy+y
     if 0<=px<320 and 0<=py<224:
      value=palette[index];color=((value&31)<<11)|(((value>>5&31)*2+1)<<5)|(value>>10&31)
      result[px,py]=color
  return result
 for frame in range(report['model_count']):
  # Scale-bearing public frames select their runtime scale table at 1.0.
  c.word(obj+0x3e,256);c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+0x2a,flip);c.byte(obj+4,0x44|flip);c.run(8)
   e=expected(frame,0,1,flip);actual=pixels(c)
   for (x,y),color in e.items():assert actual[y][x]==color,('Pixel',region,frame,flip,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e)
  models+=1
 # Time/act palette changes preserve every source RGB555 signature.
 frame=report['public_models']['SSZ_Frame_158_0'];c.byte(obj+0x22,frame);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x300+act);c.word(0xff90,time*2);c.run(8);e=expected(frame,act,time);actual=pixels(c)
   for (x,y),color in e.items():assert actual[y][x]==color,('Time palette',act,time,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e)
 result=dict(region=region,models=models,checked_pixels=checked,original_source_pixels=original_checked,all_twenty_palettes=True,resident_bytes=64576,packed_bytes=report['bank_bytes'])
 (OUT/f'test-ssz-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n')
 return result

def performance(region,act=0,mode=1,extras=8,bursts=True):
 # Keep the real player, partner, level objects and terrain updates running.
 # Extra camera-relative poses exercise simultaneous resident-bank cache misses,
 # large shapes, scaling, common artwork and real ring-loss object callbacks.
 c=core(region);c.word(0xff84,mode);c.word(0xfe10,0x300+act);c.word(0xfe02,1);c.run(480)
 state=RenderState(c);report=json.loads((OUT/'ssz-render-source.json').read_text())
 names=report['public_models'];display=address('DisplaySprite');mapping=address('Map_SSZObjects')
 slots=[0xd000+i*0x4a for i in range(116,124)]
 poses=['140_0','158_0','268_0','2D8_0','2DC_0','2C0_0','1E4_1','26C_0']
 for a in slots:blank(c,a)
 def model(a,pose,x,y):
  long(c,a,display);long(c,a+12,mapping);c.byte(a+4,0x44);c.byte(a+7,127)
  c.word(a+8,0x180);c.word(a+10,0x8000);c.word(a+16,c.word(0xf700)+x);c.word(a+20,c.word(0xf704)+y)
  c.byte(a+0x22,names['SSZ_Frame_'+pose]);c.word(a+0x3e,256)
 # A real maximum-size 32-ring burst alongside the ported shapes.
 burst=0xd000+40*0x4a;ring=address('RingLoss')
 start=previous_update=c.word(0xfe04);first=previous=state.sample()[0]
 held=longest=peak=visible=0;stalls=[];native=[]
 for frame in range(600):
  for n,(a,pose) in enumerate(zip(slots[:extras],poses[:extras])):
   # Animate the two enemy pose sets and the original eight column scales.
   if n==1:pose='158_'+str(frame//6%4)
   if n==3:pose='2D8_'+str(frame//8%32)
   if n==5:pose='2C0_'+str(frame//6%11)
   model(a,pose,32+n*36,88+(n%2)*56)
  if bursts and frame==0:
   blank(c,burst);long(c,burst,ring);c.word(burst+16,c.word(0xf700)+160);c.word(burst+20,c.word(0xf704)+64);c.word(0xfe20,99)
  # Invulnerability prevents incidental fixture artwork/level enemies from
  # ending the measurement, while all physics callbacks remain enabled.
  c.word(0xd034,120);c.word(0xd4d4,120)
  c.run(1);current,models=state.sample();now=c.word(0xfe04)
  held=held+1 if current==previous else 0;longest=max(longest,held)
  if held>=2:
   stalls.append(frame)
   if held in (2,8,20):
    raw=state.buffer.raw;offset=12;pcs=[]
    while offset+5<state.size:
     kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
     if kind in (26,29):pcs.append(hex(struct.unpack_from('<I',raw,offset+64)[0]))
     offset+=length
    print('STALLPC',frame,held,pcs,flush=True)
  if now==previous_update:native.append(frame)
  previous_update=now;previous=current;visible+=bool(models)
  peak=max(peak,sum((c.word(a)<<16|c.word(a+2))==ring for a in range(0xd940,0xf500,0x4a)))
 result=dict(region=region,act=act+1,mode=mode,extras=extras,bursts=bursts,video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,
  presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,object_render_frames=visible,
  stalls=stalls,native_stalls=native)
 (OUT/(f'test-ssz-stress-{region}-level{act+1}-mode{mode}-extras{extras}'+('' if bursts else '-no-rings')+'.json')).write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598,result
 assert longest<=1,result
 assert peak>=32 or not bursts,result
 assert visible>=(598 if extras else 100),result
 assert not c.byte(0xfc44),('Native exception',c.byte(0xfc44))
 return result
if __name__=='__main__':
 try:
  arg=sys.argv[1] if len(sys.argv)>1 else 'auto'
  result=performance(arg[5:],int(sys.argv[2])-1 if len(sys.argv)>2 else 0,int(sys.argv[3]) if len(sys.argv)>3 else 1,int(sys.argv[4]) if len(sys.argv)>4 else 8,not(len(sys.argv)>5 and sys.argv[5]=='no-rings')) if arg.startswith('perf-') else scenario(arg)
  print('REPORT '+json.dumps(result),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
