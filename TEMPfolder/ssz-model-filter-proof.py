import sys;sys.path.insert(0,'tools')
"""Shipping-ROM SSZ model pixels, original RGB555 palettes and busy timing."""
import json,os,re,struct,sys,traceback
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
 rom=bytearray((ROOT/'sonic-engine.32x').read_bytes());rom[5110:5118]=bytes.fromhex('4ef90007ff004e71');rom[524032:524086]=bytes.fromhex('700010020440001b0c40001c62000022223c1800001b0101670000160c42001b660000084ef90000142a4ef9000013fe4ef9000014a2');struct.pack_into('>H',rom,0x18e,sum(struct.unpack('>'+str((len(rom)-0x200)//2)+'H',rom[0x200:]))&65535);em.test_rom=lambda:bytes(rom)
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 return c
def long(c,a,v):c.word(a,v>>16);c.word(a+2,v)
def blank(c,a):
 for i in range(0x4a):c.byte(a+i,0)

def sh2_long(state,name):
 listing=(OUT/'sh2.lst').read_text()
 p=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 raw=state.buffer.raw;offset=12
 while offset+5<state.size:
  kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
  if kind==36:
   a=offset+p
   return int.from_bytes(bytes((raw[a+1],raw[a],raw[a+3],raw[a+2])),'big')
  offset+=length
 raise AssertionError('Missing renderer RAM')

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
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2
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
 long(c,obj+12,address('Map_SSZSpring'))
 springs=0
 for subtype,frames in report['spring_table'].items():
  c.word(obj+0x36,int(subtype))
  for pose,frame in enumerate(frames):
   c.byte(obj+0x22,pose);c.byte(obj+4,0x44);c.byte(obj+0x2a,0);c.run(8)
   actual=pixels(c);e=expected(frame,0,1)
   for (x,y),color in e.items():assert actual[y][x]==color,('Original spring selector',subtype,pose,x,y)
   checked+=len(e);springs+=1
 long(c,obj+12,mapping)
 # Time/act palette changes preserve every source RGB555 signature.
 frame=report['public_models']['SSZ_Frame_158_0'];c.byte(obj+0x22,frame);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x300+act);c.word(0xff90,time*2);c.run(8);e=expected(frame,act,time);actual=pixels(c)
   for (x,y),color in e.items():assert actual[y][x]==color,('Time palette',act,time,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e)
 state=RenderState(c)
 for frame in (93,94):
  c.byte(obj+0x22,frame);c.run(8);state.sample()
  assert sh2_long(state,'BBZWallCount')==0,('SSZ pose became a BBZ foreground wall',frame)
 # Returning through both previous resident banks must invalidate decoded poses
 # and restore the native mask-bank ownership before SSZ is loaded again.
 for level in (0x200,0,0x300):
  c.word(0xfe10,level);c.word(0xfe02,1);c.run(480)
 c.byte(0xf744,1);long(c,0xd000,idle);c.run(4)
 for a in range(0xd940,0xf500,0x4a):blank(c,a)
 long(c,obj,display);long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 frame=report['public_models']['SSZ_Frame_158_0'];c.byte(obj+0x22,frame);c.word(0xff90,2);c.run(8)
 actual=pixels(c)
 for (x,y),color in expected(frame,0,1).items():assert actual[y][x]==color,('Resident-bank return pixel',x,y)
 result=dict(region=region,models=models,spring_selectors=springs,checked_pixels=checked,original_source_pixels=original_checked,all_twenty_palettes=True,bank_roundtrip=True,ssz_has_no_bbz_walls=True,resident_bytes=64576,packed_bytes=report['bank_bytes'])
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
  if held>=2:stalls.append(frame)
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
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2,('Level/player stopped',c.byte(0xf600),c.byte(0xd005))
 return result

def placed_performance(region,act=0,mode=1,live=False):
 # Original placement clusters, not injected artwork. Let the normal loader
 # create their actual gameplay callbacks and any compound children.
 sites=((1488,1776,1664,1869),(1440,1584,1472,1773),
        (2080,1600,2240,1641),(256,1184,416,1261),(768,2496,832,2665))
 c=core(region);c.word(0xff84,mode);c.word(0xff90,2);c.word(0xfe10,0x300+act);c.word(0xfe02,1);c.run(480)
 cx,cy,px,py=sites[act];c.byte(0xf744,0 if live else 1);c.word(0xf700,cx);c.word(0xf704,cy)
 for p in (0xd000,0xd4a0):
  c.word(p+16,px);c.word(p+20,py);c.word(p+0x18,0);c.word(p+0x1a,0);c.word(p+0x1c,0);c.word(p+0x34,120)
 c.run(120)
 mapping=address('Map_SSZObjects');ring=address('RingLoss')
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 burst=next(a for a in range(0xd940,0xf500,0x4a) if not pointer(a))
 blank(c,burst);long(c,burst,ring);c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0]
 held=longest=peak=object_frames=player_frames=render_frames=render_peak=0;models_seen=set();callbacks=set();stalls=[]
 def rendered_originals():
  raw=state.buffer.raw;offset=12
  while offset+5<state.size:
   kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
   if kind==36:
    data=raw[offset:offset+length];p=state.labels['ObjectFrameCount']
    count=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    return sum((data[state.labels['ObjectFrame']+n*6+5]&0xc0)==0x80 for n in range(count))
   offset+=length
  raise AssertionError('Missing renderer object packet')
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,models=state.sample()
  held=held+1 if previous==current else 0;longest=max(longest,held);previous=current
  rendered=rendered_originals();render_frames+=bool(rendered);render_peak=max(render_peak,rendered)
  if held>=2:stalls.append(frame)
  active=[a for a in range(0xd940,0xf500,0x4a) if pointer(a)]
  originals=[a for a in active if pointer(a+12)==mapping]
  object_frames+=bool(originals);player_frames+=c.byte(0xd005)==2
  callbacks.update(hex(pointer(a)) for a in originals);models_seen.update(c.byte(a+0x22) for a in originals)
  peak=max(peak,sum(pointer(a)==ring for a in active))
 result=dict(region=region,act=act+1,mode=mode,live_camera=live,camera=[cx,cy],final_camera=[c.word(0xf700),c.word(0xf704)],video_frames=600,
  gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,
  peak_rings=peak,original_object_frames=object_frames,active_player_frames=player_frames,
  original_render_frames=render_frames,peak_original_render_records=render_peak,
  original_models=sorted(models_seen),callbacks=sorted(callbacks),stalls=stalls)
 (OUT/f'test-ssz-placed-{region}-level{act+1}-mode{mode}{"-live" if live else ""}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 # Real enemies may walk beyond the viewport; require substantial actual
 # rendering without forcing them back into an artificial camera-relative pose.
 assert peak==32 and object_frames>=598 and player_frames>=598 and render_frames>=100,result
 return result

def children_performance(region,mode=1):
 c=core(region);c.word(0xff84,mode);c.word(0xfe10,0x300);c.word(0xfe02,1);c.run(480)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 slots=[a for a in range(0xd940,0xf500,0x4a) if not pointer(a)]
 parent,enemy,burst=slots[-3:]
 for a,label,x,y in ((parent,'SSZ_Obj140',160,128),(enemy,'SSZ_Obj2C0',248,96)):
  blank(c,a);long(c,a,address(label));c.word(a+16,c.word(0xf700)+x);c.word(a+20,c.word(0xf704)+y)
 c.run(2)
 # Reach the bridge's last real countdown tick; its own handler must create
 # the four falling children while the normal ring-loss handler creates 32 rings.
 c.byte(parent+0x3c,1);c.word(parent+0x32,1)
 ring=address('RingLoss');piece=address('SSZ_BridgePiece');parasite=address('SSZ_Obj2C0')
 blank(c,burst);long(c,burst,ring);c.word(burst+16,c.word(0xf700)+160);c.word(burst+20,c.word(0xf704)+80);c.word(0xfe20,99)
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0]
 held=longest=peak_rings=peak_pieces=parasite_frames=0;seen=set();stalls=[]
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,models=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held>=2:stalls.append(frame)
  active=[a for a in range(0xd940,0xf500,0x4a) if pointer(a)]
  pieces=[a for a in active if pointer(a)==piece]
  peak_pieces=max(peak_pieces,len(pieces));peak_rings=max(peak_rings,sum(pointer(a)==ring for a in active))
  seen.update(c.byte(a+0x22) for a in pieces if c.byte(a+5)==2)
  parasite_frames+=any(pointer(a)==parasite for a in active)
 result=dict(region=region,mode=mode,video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,
  presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak_rings,
  peak_bridge_pieces=peak_pieces,bridge_piece_models=sorted(seen),parasite_callback_frames=parasite_frames,stalls=stalls)
 (OUT/f'test-ssz-children-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak_pieces==4 and seen=={9,10,11,12} and peak_rings==32 and parasite_frames>=100,result
 return result
if __name__=='__main__':
 try:
  arg=sys.argv[1] if len(sys.argv)>1 else 'auto'
  result=children_performance(arg[9:],int(sys.argv[2]) if len(sys.argv)>2 else 1) if arg.startswith('children-') else placed_performance(arg[12:],int(sys.argv[2])-1 if len(sys.argv)>2 else 0,int(sys.argv[3]) if len(sys.argv)>3 else 1,True) if arg.startswith('placed-live-') else placed_performance(arg[7:],int(sys.argv[2])-1 if len(sys.argv)>2 else 0,int(sys.argv[3]) if len(sys.argv)>3 else 1) if arg.startswith('placed-') else performance(arg[5:],int(sys.argv[2])-1 if len(sys.argv)>2 else 0,int(sys.argv[3]) if len(sys.argv)>3 else 1,int(sys.argv[4]) if len(sys.argv)>4 else 8,not(len(sys.argv)>5 and sys.argv[5]=='no-rings')) if arg.startswith('perf-') else scenario(arg)
  print('REPORT '+json.dumps(result),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
