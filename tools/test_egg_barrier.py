"""Selected Egg Barrier entry, fight, graphics and unchanged NTSC timing checks."""
import os,sys,re,json,struct,hashlib,traceback,ctypes as C,subprocess,math
from functools import lru_cache
from pathlib import Path
import test_sound as em
from test_ring_loss import RenderState
from test_level_entry import request_stage
from test_32x_sonic import wait_mapped_title
from boss_gameplay_capture import Capture
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
ROM=Path(os.environ.get('ENGINE_TEST_ROM',ROOT/'TEMPfolder/egg-barrier.32x'))
LIST=Path(os.environ.get('ENGINE_TEST_LISTING',ROOT/'TEMPfolder/egg-barrier.lst'))
os.environ.setdefault('ENGINE_TEST_SH2_LISTING',str(ROOT/'TEMPfolder/egg-barrier-sh2.lst'))
P=0xD000;Q=0xD4A0;WORK=0x9E80
@lru_cache(maxsize=None)
def addr(name):
 s=LIST.read_text();m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',s,re.M);assert m,name
 eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1]if eq else m[1],16)
def lng(c,a,v=None):
 if v is None:return c.word(a)<<16|c.word(a+2)
 c.word(a,v>>16);c.word(a+2,v)
def boot(mode=1):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);wait_mapped_title(c);c.word(0xff84,mode);return c
def press(c,key,n=2):c.buttons.add(key);c.run(n);c.buttons.clear();c.run(2)
def enter(c):
 press(c,3);c.run(480)
 owned=os.environ.get('BOSS_EGG_OWNED_FIFO')=='1'
 if owned:c.word(0xf5ac,2)
 for t in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(t,2)
 request_stage(c,0x504,encounter=1);c.run(240)
 if owned:
  for _ in range(1200):
   if c.word(0xf5aa)==0x4250 and lng(c,0x7bb4)>=5:break
   c.run(1)
  else:raise AssertionError('Egg owned cold setup')
  c.word(0x7bda,1);c.byte(0x7d79,1);c.run(60)
 assert c.byte(0xf600)==12 and c.word(0xfe10)==0x504 and c.byte(0xff8d)==1
 assert (c.word(0xf700),c.word(0xf704))==(0xec0,0x30)
 assert c.word(WORK) and c.word(WORK+0x6e)==8
 return c
def capture(c,name):
 p=OUT/f'egg-{name}.png';c.save_frame(str(p));return str(p)
def state_chunks(c):
 c.dll.retro_serialize_size.restype=C.c_size_t;n=c.dll.retro_serialize_size();b=C.create_string_buffer(n);assert c.dll.retro_serialize(b,n)
 raw=b.raw;at=12;result={}
 while at+5<len(raw):
  k,size=struct.unpack_from('<BI',raw,at);at+=5
  if not size:break
  result[k]=raw[at:at+size];at+=size
 return result
def swapped(b):
 r=bytearray(len(b));r[::2]=b[1::2];r[1::2]=b[::2];return r
def profile(c,name,frames=600):
 state=RenderState(c);first=previous=state.sample()[0];start=c.word(0xfe04);hold=longest=peak=0;phases=set()
 for i in range(frames):
  c.word(P+0x34,127);c.word(Q+0x34,123);c.run(1)
  now,models=state.sample();hold=hold+1 if now==previous else 0;longest=max(longest,hold);previous=now;peak=max(peak,len(models))
  root=c.word(WORK)
  if hold==3:
   print('HOLD',i,'PC',hex(struct.unpack_from('<I',state.buffer.raw,81)[0]),'flag',c.byte(0xff8d),'PLC',hex(lng(c,0xf680)),flush=True)
   (ROOT/'TEMPfolder/egg-busy-hold.state').write_bytes(state.buffer.raw)
  if root:phases.add(c.byte(root+0x25))
 report=dict(name=name,video_frames=frames,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_records=peak,phases=sorted(phases))
 print(report,flush=True)
 assert report['gameplay_updates']>=598 and report['presented_frames']>=598 and longest<=1,report
 return report
def timing(mode):
 c=enter(boot(mode));rows=[profile(c,'sealed-shield')]
 for _ in range(5000):
  root=c.word(WORK)
  if c.byte(root+0x25)>=0x28:break
  c.word(P+0x34,120);c.word(Q+0x34,120);c.run(1)
 else:raise AssertionError('Original shield never opened')
 rows.append(profile(c,'detaching-shields-and-cockpit'))
 return dict(mode=mode,cases=rows,capture=capture(c,f'timing-mode{mode}'))
def busy(mode):
 c=enter(boot(mode));rows=[]
 def burst():
  free=next(a for a in range(0xd940,0xf500,74)if not lng(c,a))
  lng(c,free,addr('RingLoss'));c.word(free+16,c.word(P+16));c.word(free+20,c.word(P+20)-24);c.word(0xfe20,99)
 burst();rows.append(profile(c,'sealed-shield-with-32-ring-loss'))
 for _ in range(5000):
  if c.byte(c.word(WORK)+0x25)>=0x28:break
  c.word(P+0x34,127);c.word(Q+0x34,123);c.run(1)
 else:raise AssertionError('No shield opening')
 burst();rows.append(profile(c,'detached-shields-with-32-ring-loss'))
 return dict(mode=mode,cases=rows,capture=capture(c,f'busy-mode{mode}'))
def trace(mode):
 c=enter(boot(mode));rows=[];last=None
 for i in range(6000):
  root=c.word(WORK);phase=c.byte(root+0x25)
  key=(phase,c.word(WORK+0x6e))
  if key!=last:
   row=dict(tick=i,phase=phase,hp=key[1],x=c.word(root+8),y=c.word(root+12),parts=sum(lng(c,a)==addr('EggBarrierActor')for a in range(0xd940,0xf500,74)))
   rows.append(row);print(row,flush=True);capture(c,f'trace-{phase:02x}-mode{mode}');last=key
  c.word(P+0x34,120);c.word(Q+0x34,120);c.run(1)
 return dict(mode=mode,transitions=rows)
def fight(mode):
 c=enter(boot(mode));hits=[];states=set();last=8;actor=P
 pictures=Capture(c,1,mode);pictures.take('entry')
 c.word(0xfe20,99)
 for tick in range(16000):
  if c.word(0xfe10)==0x800:
   assert last==0 and c.byte(0xff8d)==0
   pictures.take('exit',defeat=True)
   return dict(mode=mode,hits=hits,phases=sorted(states),returned_to_world=True,score=lng(c,0xfe26),capture=capture(c,f'victory-mode{mode}'))
  root=c.word(WORK);cockpit=c.word(WORK+0x6a)
  if root:
   phase=c.byte(root+0x25)
   if phase not in states:pictures.take('phase-'+str(phase),phase=phase)
   states.add(phase)
  if cockpit and 6<=c.byte(cockpit+0x25)<0x14 and c.byte(cockpit+0x34)==255:
   actor=Q if mode in(1,3,5)and len(hits)%2 else P
   c.word(0xfe20,99) # Artificial contact placement must not exhaust the fixture's rings.
   c.byte(actor+5,2) # Model a fresh normal jump, rather than pinning a hurt actor in midair.
   c.word(actor+16,c.word(cockpit+8));c.word(actor+20,c.word(cockpit+12)-8)
   c.word(actor+24,0);c.word(actor+26,0xfe00);c.byte(actor+0x20,2);c.byte(actor+0x2a,6)
   c.byte(actor+0x1e,14);c.byte(actor+0x40,0);c.word(actor+0x34,0)
  else:
   for a in(P,Q):c.word(a+0x34,120)
  c.run(1);hp=c.word(WORK+0x6e)
  if hp!=last:
   assert hp==last-1,(last,hp,tick)
   hits.append(dict(tick=tick,hp=hp,actor=hex(actor)));print(hits[-1],flush=True);last=hp
   pictures.take('hit-'+str(hp),health=hp)
 raise AssertionError(('Boss did not finish',mode,last,states,'P routine',c.byte(P+5),'P status',c.byte(P+0x2a),'rings',c.word(0xfe20),'cockpit',hex(cockpit),c.byte(cockpit+0x25)if cockpit else None))
def menu(mode):
 c=boot(mode);c.word(0xa820,3);press(c,3);c.run(30)
 assert c.word(0xa822)==1
 # Reach the actual new row through the production navigation and redraw.
 for _ in range(35):press(c,5)
 assert c.word(0xa820)==35
 pic=capture(c,'level-select');press(c,3);c.run(480)
 assert c.byte(0xff8d)==1 and c.word(WORK+0x6e)==8 and c.word(0xfe10)==0x504
 start=capture(c,'entry');c.word(0xfe02,1);c.run(480)
 assert c.byte(0xff8d)==1 and c.word(WORK+0x6e)==8
 press(c,3);assert c.word(0xf63a)==1
 press(c,1);c.run(480)
 assert c.word(0xfe10)==0x800 and c.byte(0xff8d)==0,('Pause A',hex(c.word(0xfe10)),c.byte(0xff8d),hex(c.word(0xff00)),c.word(0xf63a),c.byte(0xf600))
 press(c,3);press(c,0);c.run(120)
 assert c.byte(0xf600)==4 and not c.byte(0xff8d)
 return dict(level_select=pic,entry=start,retry=True,pause_A_world=True,pause_B_title=True,mode=mode)
def artwork(mode):
 from build_32x_cttz import decode_cttz
 from test_mm_32x import pixels,rgb
 report=json.loads((OUT/'egg-render-source.json').read_text());source=json.loads((ROOT/'artunc/Egg Barrier/Source.json').read_text())
 bank=(OUT/'egg-object-bank.bin').read_bytes();checked=0
 for key,f in report['frames'].items():
  frame=source['banks']['44'][int(key.split(':')[1])]
  decoded=decode_cttz(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for t,pal in enumerate(report['source_palettes']):
   actual=struct.unpack_from('>96H',bank,report['palette_base']+t*192)
   for before,after in zip(bytes.fromhex(frame['pixels']),decoded):
    assert bool(before)==bool(after)
    if before:assert actual[after]&32767==pal[before]&32767;checked+=1
 c=enter(boot(mode));idle=addr('TTZ_Return');lng(c,P,idle);lng(c,Q,0);lng(c,Q+74,0)
 c.byte(P+0x22,0);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 obj=0xd940;lng(c,obj,addr('DisplaySprite'));lng(c,obj+12,addr('Map_MMObjects'))
 c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180);c.word(obj+16,0xf60);c.word(obj+20,0xa0)
 samples=opaque=0
 for hp,flash in((8,False),(3,False),(1,True)):
  c.word(WORK+0x6e,hp);c.word(WORK+0x6a,0xa700);c.byte(0xa734,2 if flash else 255)
  pal=report['source_palettes'][hp*2+int(flash)]
  for index,f in enumerate(source['banks']['44']):
   for flip in range(4):
    c.byte(obj+0x22,index);c.byte(obj+4,0x44|flip);c.run(4);actual=pixels(c)
    for j,value in enumerate(bytes.fromhex(f['pixels'])):
     if not value:continue
     x=f['x']+j%f['width'];y=f['y']+j//f['width']
     if flip&1:x=-1-x
     if flip&2:y=-1-y
     x+=160;y+=112
     if not(0<=x<320 and 0<=y<224):continue
     assert actual[y][x]==rgb(pal[value]),('Source pixel',hp,flash,index,flip,x,y,hex(actual[y][x]),hex(rgb(pal[value])))
     opaque+=1
    samples+=1
 capture(c,'artwork-last-frame')
 return dict(source_color_checks=checked,rendered_cases=samples,opaque_pixels=opaque,source_shapes_and_RGB555=True,mode=mode)
def scaled_artwork(mode):
 from test_mm_32x import pixels,rgb
 source=json.loads((ROOT/'artunc/Egg Barrier/Source.json').read_text());report=json.loads((OUT/'egg-render-source.json').read_text())
 stem=ROOT/'TEMPfolder/egg-display-fixture'
 stem.with_suffix('.asm').write_text(f''' org $FFFFA300
 movem.l d7/a6,-(sp)
 lea 8(a0),a6
 jsr (${addr('EB_Queue'):X}).l
 movem.l (sp)+,d7/a6
 rts
''')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 c=enter(boot(mode));lng(c,P,addr('TTZ_Return'));lng(c,Q,0);lng(c,Q+74,0);c.byte(P+0x22,0);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 obj=0xd940;a6=obj+8;lng(c,obj,0xffffa300);c.word(a6+4,0x8080);c.word(a6+8,0xf60);c.word(a6+12,0xa0)
 pal=report['source_palettes'][16];c.word(WORK+0x6e,8);c.word(WORK+0x6a,0)
 cases=opaque=0
 for frame,label in enumerate(('EB_unk_8BA4D2','EB_unk_8BA4D6','EB_unk_8BA4DA')):
  f=source['banks']['44'][frame];w=f['width'];h=f['height'];raw=bytes.fromhex(f['pixels'])
  lng(c,a6+16,addr(label)|0x02000000)
  for scale in(256,253,190,127,64,32):
   c.word(a6+0x3c,scale);c.word(a6+0x3e,scale)
   for flip in range(4):
    c.word(a6+0x20,0x2c00|flip);st=RenderState(c);before=st.sample()[0];c.run(24);after=st.sample()[0];assert after-before>=23;actual=pixels(c)
    x0=160+math.trunc((-f['x']-w if flip&1 else f['x'])*256/scale)
    y0=112+math.trunc((-f['y']-h if flip&2 else f['y'])*256/scale)
    for y in range(max(0,y0),min(224,y0+math.ceil(h*256/scale))):
     v=(y-y0)*scale//256
     if flip&2:v=h-1-v
     for x in range(max(0,x0),min(320,x0+math.ceil(w*256/scale))):
      if 16<=x<128 and 8<=y<56 or 16<=x<76 and 200<=y<216:continue
      u=(x-x0)*scale//256
      if flip&1:u=w-1-u
      value=raw[v*w+u]
      if value:
       if actual[y][x]!=rgb(pal[value]):
        capture(c,'scaled-failure');chunks=state_chunks(c);(ROOT/'TEMPfolder/egg-scaled-failure.ram').write_bytes(swapped(chunks[36]));(ROOT/'TEMPfolder/egg-scaled-registers.bin').write_bytes(chunks[29]);print('native camera',c.word(0xf700),c.word(0xf704),flush=True)
       assert actual[y][x]==rgb(pal[value]),('Scaled source pixel',frame,scale,flip,x,y,hex(actual[y][x]),hex(rgb(pal[value])))
       opaque+=1
    cases+=1
 return dict(mode=mode,cases=cases,opaque_pixels=opaque,source_inverse_scales=True,capture=capture(c,'scaled-escape'))
def frozen_scene(mode,target):
 stem=ROOT/'TEMPfolder/egg-display-fixture'
 stem.with_suffix('.asm').write_text(f" org $FFFFA300\n movem.l d7/a6,-(sp)\n lea 8(a0),a6\n jsr (${addr(target):X}).l\n movem.l (sp)+,d7/a6\n rts\n")
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True)
 assert not result.returncode,result.stdout+result.stderr
 c=enter(boot(mode));lng(c,P,addr('TTZ_Return'));lng(c,Q,0);lng(c,Q+74,0);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):
  for off in range(74):c.byte(a+off,0)
 c.word(P+16,0);c.word(P+20,0)
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xa300+i,b)
 c.word(WORK+0x6e,8);c.word(WORK+0x6a,0)
 return c,0xd940

def polygon_artwork(mode):
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_Queue');a=obj+8;lng(c,obj,0xffffa300)
 report=json.loads((OUT/'egg-render-source.json').read_text());pal=report['source_palettes'][16]
 shapes=[[(125,60),(200,60),(210,140),(115,140)],[(160,55),(215,150),(105,150)],[(120,55),(190,55),(215,95),(195,155),(125,155),(105,95)],[(5,60),(90,60),(90,145),(5,145)],[(275,60),(325,85),(300,150)],[(140,80),(180,80),(160,80)]]
 checked=top=bottom=cases=0
 for shape in shapes:
  for color in range(111,119):
   for points in (shape,list(reversed(shape))):
    lng(c,a+0x10,0x300|color);c.word(a+4,0x8080);c.byte(a+0x21,len(points)-1)
    for i,(x,y)in enumerate(points):c.word(a+0x40-len(points)*4+i*4,x);c.word(a+0x42-len(points)*4+i*4,y)
    c.run(6);actual=pixels(c)
    if min(y for x,y in points)==max(y for x,y in points):
     samples=[(x,80)for x in range(143,178)]
    else:
     samples=[]
     for y in range(max(57,min(y for x,y in points)+2),min(199,max(y for x,y in points)-1)):
      for x in range(max(0,min(x for x,y in points)+2),min(320,max(x for x,y in points)-1),2):
       crosses=[(bx-ax)*(y-ay)-(by-ay)*(x-ax)for (ax,ay),(bx,by)in zip(points,points[1:]+points[:1])]
       if not(all(v>0 for v in crosses)or all(v<0 for v in crosses)):continue
       if any(v*v<4*((bx-ax)**2+(by-ay)**2)for v,((ax,ay),(bx,by))in zip(crosses,zip(points,points[1:]+points[:1]))):continue
       samples.append((x,y))
    for x,y in samples:
     if actual[y][x]!=rgb(pal[color]):
      capture(c,'polygon-failure');(ROOT/'TEMPfolder/egg-polygon.state').write_bytes(swapped(state_chunks(c)[36]))
     assert actual[y][x]==rgb(pal[color]),('Polygon pixel',points,color,x,y,hex(actual[y][x]),hex(rgb(pal[color])))
     checked+=1;top+=y<80;bottom+=y>=80
    cases+=1
 assert top and bottom
 return dict(mode=mode,cases=cases,pixels=checked,master_pixels=top,slave_pixels=bottom,original_colors=True,both_windings=True,clipping_and_split=True,capture=capture(c,'polygon-split'))

def ring_artwork(mode):
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_QueueLostRing');lng(c,obj,0xffffa300)
 palette=struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes());raw=(OUT/'egg-rings.bin').read_bytes();count=cases=0
 framebyte=addr('v_framebyte')&65535
 for phase in range(8):
  for center in((8,72),(159,80),(160,84),(310,104),(2,78),(318,82)):
   c.word(obj+16,0xec0+center[0]);c.word(obj+20,0x30+center[1])
   for _ in range(8):c.byte(framebyte,phase*4+1);c.run(1)
   actual=pixels(c);rows=raw[phase*1280:phase*1280+320]
   for y in range(16):
    for x in range(20):
     value=rows[y*20+x];px=center[0]-8+x;py=center[1]-8+y
     if value and 0<=px<320 and 0<=py<224:
      assert actual[py][px]==rgb(palette[value]),('Ring pixel',phase,center,x,y,hex(actual[py][px]),hex(rgb(palette[value])))
      count+=1
   cases+=1
 return dict(mode=mode,cases=cases,pixels=count,all_eight_source_views=True,clipping_and_split=True,capture=capture(c,'ring-split'))

def cockpit_layering(mode):
 """Selected visual fixture: exact cockpit pixels over split-CPU polygons."""
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_Queue');a=obj+8;poly=obj+74;b=poly+8
 lng(c,obj,0xffffa300);lng(c,poly,0xffffa300)
 c.word(a+4,0x8080);c.word(a+0x3c,256);c.word(a+0x3e,256)
 lng(c,b+0x10,0x371);c.word(b+4,0x8080);c.byte(b+0x21,3)
 for i,(x,y)in enumerate(((95,0),(225,0),(225,175),(95,175))):
  c.word(b+0x30+i*4,x);c.word(b+0x32+i*4,y)
 source=json.loads((ROOT/'artunc/Egg Barrier/Source.json').read_text())['banks']['44']
 pal=json.loads((OUT/'egg-render-source.json').read_text())['source_palettes'][16]
 checked=cases=top=bottom=0
 for kind in(1,2):
  for frame,label in enumerate(('EB_unk_8BA4D2','EB_unk_8BA4D6','EB_unk_8BA4DA')):
   f=source[frame];lng(c,a+16,addr(label)|(kind<<24))
   for cy in(72,112):
    c.word(a+8,0xec0+160);c.word(a+12,0x30+cy)
    for flip in(0,1):
     c.word(a+0x20,0x2c00|flip);c.run(6)
     for repeat in range(12):
      c.run(1);actual=pixels(c)
      for j,value in enumerate(bytes.fromhex(f['pixels'])):
       if not value:continue
       x=f['x']+j%f['width'];y=cy+f['y']+j//f['width']
       if flip:x=-1-x
       x+=160
       if 16<=x<128 and 8<=y<56:continue
       assert actual[y][x]==rgb(pal[value]),('Cockpit over panel',kind,frame,cy,flip,repeat,x,y)
       checked+=1;top+=y<80;bottom+=y>=80
     cases+=1
 assert top and bottom
 return dict(mode=mode,cases=cases,consecutive_frames_per_case=12,opaque_pixel_checks=checked,master_region_pixels=top,slave_region_pixels=bottom,source_RGB555=True,capture=capture(c,'cockpit-layering'))

def source_depth_layering(mode):
 """Retail wire order: depth88 rear,80 cockpit,78 front, on both CPUs.

 DrawObjects builds ascending layer lists but prepends wire commands; the
 retail SH2 consumes those commands forwards. Distinct depths avoid making
 any assumption about equal-depth native/source object allocation order.
 """
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_Queue');cockpit=obj+8
 rear=obj+74;front=obj+148
 for actor in(obj,rear,front):lng(c,actor,0xffffa300)
 c.word(cockpit+4,0x8080);c.word(cockpit+0x3c,256);c.word(cockpit+0x3e,256)
 def panel(actor,depth,color,left,right):
  a=actor+8;lng(c,a+0x10,0x300|color);c.word(a+4,(depth<<8)|0x80);c.byte(a+0x21,3)
  for i,(x,y)in enumerate(((left,0),(right,0),(right,190),(left,190))):
   c.word(a+0x30+4*i,x);c.word(a+0x32+4*i,y)
 panel(rear,0x88,118,0,320);panel(front,0x78,111,140,175)
 source=json.loads((ROOT/'artunc/Egg Barrier/Source.json').read_text())['banks']['44']
 pal=json.loads((OUT/'egg-render-source.json').read_text())['source_palettes'][16]
 checked=top=bottom=front_checks=rear_checks=sprite_checks=cases=0
 for kind in(1,2):
  for frame,label in enumerate(('EB_unk_8BA4D2','EB_unk_8BA4D6','EB_unk_8BA4DA')):
   data=source[frame];raw=bytes.fromhex(data['pixels'])
   lng(c,cockpit+16,addr(label)|(kind<<24))
   for cy in(72,112):
    c.word(cockpit+8,0xec0+160);c.word(cockpit+12,0x30+cy)
    for flip in(0,1):
     c.word(cockpit+0x20,0x2c00|flip);c.run(8)
     for repeat in range(6):
      c.run(1);actual=pixels(c)
      for j,value in enumerate(raw):
       x=data['x']+j%data['width'];y=cy+data['y']+j//data['width']
       if flip:x=-1-x
       x+=160
       if not(2<=x<318 and 2<=y<188):continue
       if 16<=x<128 and 8<=y<56:continue
       # Stay two pixels away from polygon edges; their Q16 edge rule is
       # independently covered by polygon_artwork, not guessed here.
       if x in range(138,143)or x in range(173,178):continue
       in_front=142<=x<173
       index=111 if in_front else(value if value else 118)
       assert actual[y][x]==rgb(pal[index]),('Retail source depth',kind,frame,cy,flip,repeat,x,y,index,hex(actual[y][x]),hex(rgb(pal[index])))
       checked+=1;top+=y<80;bottom+=y>=80
       front_checks+=in_front;rear_checks+=not in_front and not value;sprite_checks+=not in_front and bool(value)
     cases+=1
 assert top and bottom and front_checks and rear_checks and sprite_checks
 return dict(mode=mode,cases=cases,pixels=checked,master_region_pixels=top,slave_region_pixels=bottom,front_panel_pixels=front_checks,rear_through_alpha_pixels=rear_checks,cockpit_pixels=sprite_checks,original_wire_depth_order=[0x88,0x80,0x78],equal_depth_order_not_changed=True,source_RGB555=True,capture=capture(c,'source-depth-layering'),scope='Pixel/ordering correctness only; no NTSC performance assertions.')

def polygon_stability(mode):
 """Visual continuity only: identical shell geometry across both buffers."""
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_Queue');a=obj+8;lng(c,obj,0xffffa300)
 lng(c,a+0x10,0x371);c.word(a+4,0x8080);c.byte(a+0x21,3)
 for i,(x,y)in enumerate(((130,58),(210,58),(210,162),(130,162))):
  c.word(a+0x30+i*4,x);c.word(a+0x32+i*4,y)
 pal=json.loads((OUT/'egg-render-source.json').read_text())['source_palettes'][16]
 expected=rgb(pal[113]);c.run(8);checked=0
 for frame in range(300):
  c.run(1);actual=pixels(c)
  for y in range(60,161):
   for x in range(132,209):
    assert actual[y][x]==expected,('Static shell flicker',frame,x,y,hex(actual[y][x]),hex(expected))
    checked+=1
 return dict(mode=mode,consecutive_video_frames=300,opaque_pixel_checks=checked,source_RGB555=True,both_CPU_regions=True,scope='Visual continuity only; gameplay update/presentation speed not measured')

def moving_polygon_stability(mode):
 """Visual continuity while geometry changes compact/full packet size."""
 from test_mm_32x import pixels,rgb
 c,obj=frozen_scene(mode,'EB_Queue')
 pal=json.loads((OUT/'egg-render-source.json').read_text())['source_palettes'][16]
 for part in range(7):
  a=obj+part*74;lng(c,a,0xffffa300);a+=8
  lng(c,a+0x10,0x36f+part);c.word(a+4,0x8080);c.byte(a+0x21,3)
 def pose(shift):
  for part in range(7):
   a=obj+part*74+8;x=31+part*36+shift
   for i,(px,py)in enumerate(((x,58),(x+28,58),(x+28,162),(x,162))):
    c.word(a+0x30+i*4,px);c.word(a+0x32+i*4,py)
 pose(0);c.run(8);checked=0;counts=set()
 for frame in range(300):
  pose(frame%7-3);c.run(1);actual=pixels(c);counts.add(c.word(0xf590))
  for part in range(7):
   expected=rgb(pal[111+part]);x0=31+part*36
   for y in range(62,159,2):
    for x in range(x0+8,x0+21,2):
     assert actual[y][x]==expected,('Moving shell flicker',frame,part,x,y,hex(actual[y][x]),hex(expected))
     checked+=1
 assert {14,16}<=counts,counts
 return dict(mode=mode,consecutive_video_frames=300,opaque_pixel_checks=checked,packet_record_counts=sorted(counts),compact_full_and_bulk_transitions=True,both_CPU_regions=True,scope='Visual continuity only; gameplay update/presentation speed not measured')

def main():
 kind=sys.argv[1];mode=int(sys.argv[2])if len(sys.argv)>2 else 1
 result=globals()[kind](mode);result.update(rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),test=kind)
 (OUT/f'test-egg-{kind}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT '+json.dumps(result),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)

