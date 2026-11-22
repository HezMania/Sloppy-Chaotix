"""Original Marina Madness resident bitmap/palette/cache and busy-scene checks."""
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from build_32x_ssz import decode_stream as unrle
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
ROM=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x')))
LIST=Path(os.environ.get('ENGINE_TEST_LISTING',str(ROOT/'sonic32x.lst')))

@lru_cache(maxsize=None)
def address(name):
 m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+name+':',LIST.read_text(),re.M);assert m,name
 eq=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(eq[1] if eq else m[1],16)
def long(c,a,v):c.word(a,v>>16);c.word(a+2,v)
def blank(c,a):
 for n in range(74):c.byte(a+n,0)
def pixels(c):
 data,w,h,pitch,fmt=c.frame;assert fmt==2
 return [struct.unpack_from('<'+str(w)+'H',data,y*pitch) for y in range(h)]
def rgb(v):return ((v&31)<<11)|(((v>>5&31)*2+1)<<5)|(v>>10&31)
def coherent_native_source(raw,flags,publish_ranges):
 """Read completed native submission flags, excluding interrupted packing."""
 pc=struct.unpack_from('<I',raw,81)[0];sr=struct.unpack_from('<I',raw,85)[0]&65535
 if ((sr>>8)&7)>=6 or any(lo<=pc<hi for lo,hi in publish_ranges):return None
 return (flags&6)==6

def core(region,mode=0,act=0,time=2,reset_transition_loader=False):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 # A forced test transition can interrupt the old native frame before its
 # restart check. Discard its legacy OPL initialization before changing zones,
 # so an intervening MM scan cannot interpret an old pointer as a count.
 if reset_transition_loader:c.byte(0xf76c,0)
 c.word(0xff8e,time);c.word(0xff00,0x500+act);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2 and c.word(0xfe10)==0x500+act and c.word(0xfe02)==0
 state=RenderState(c);state.sample();shader=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',str(OUT/'sh2.lst'))).read_text();address_bank=int(re.search(r'^([0-9A-F]+)[^\n]*\bObjectArtBank:',shader,re.M)[1],16)&0x3ffff;raw=state.buffer.raw;at=12
 while at+5<len(raw):
  kind,length=struct.unpack_from('<BI',raw,at);at+=5
  if kind==36:
   a=at+address_bank;bank=int.from_bytes(bytes((raw[a+1],raw[a],raw[a+3],raw[a+2])),'big');assert bank==(5 if time&6==6 else 4),('MM active render bank',bank,time);break
  at+=length
 else:raise AssertionError('MM renderer bank state unavailable')
 return c

def scenario(region):
 c=core(region);c.byte(0xf744,1);long(c,0xd000,address('TTZ_Return'));c.run(4)
 c.word(0xd010,c.word(0xf700)-256)
 for a in range(0xd940,0xf500,74):blank(c,a)
 obj=0xd940;mapping=address('Map_MMObjects');display=address('DisplaySprite')
 long(c,obj,display);long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 report=json.loads((OUT/'mm-render-source.json').read_text());bank=(OUT/'mm-object-bank.bin').read_bytes()
 contract=json.loads((ROOT/'artunc/MM Chaotix/Source.json').read_text());checked=0
 def palette(act=0,time=1):
  values=list(struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes()));values[:96]=struct.unpack_from('>96H',bank,report['palette_base']+(act*4+time)*192);return values
 def expected(frame,act=0,time=1,flip=0):
  result={};colors=palette(act,time)
  for dx,dy,p,flags in report['models'][frame][4]:
   offset,w,sh,h,scale=report['primitives'][p];data=unrle(bank[report['pixel_base']+offset:],w*sh)
   if flip&1:dx=-dx-w
   if flip&2:dy=-dy-h
   flags^=flip
   for y in range(h):
    yy=(h-1-y if flags&2 else y)*scale//256
    if yy>=sh:continue
    for x in range(w):
     index=data[yy*w+(w-1-x if flags&1 else x)]
     if index and 0<=160+dx+x<320 and 0<=112+dy+y<224:result[160+dx+x,112+dy+y]=rgb(colors[index])
  return result
 # Source-contract pixels independently validate palette allocation and RLE.
 source_checks=0
 for key,f in report['frames'].items():
  b,n=map(int,key.split(':'))
  if b==2000:
   old=json.loads((OUT/'water-art-source.json').read_text())['frames'][n]
  else:old=contract['source']['banks'][str(b)][n]
  data=unrle(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for time,pal in enumerate(contract['palettes']):
   actual=list(struct.unpack('>256H',(OUT/'ttz-palette.bin').read_bytes()));actual[:96]=struct.unpack_from('>96H',bank,report['palette_base']+time*192)
   for before,after in zip(bytes.fromhex(old['pixels']),data):
    if not before:assert not after;continue
    if b==2000:
     assert actual[after]==struct.unpack_from('>H',(OUT/'ttz-palette.bin').read_bytes(),before*2)[0],('Water source bitmap/color',key,time,before,after)
     continue
    r,g,blue=contract['source']['palette'][before]
    color=0x8000|((blue*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    if 96<=before&127<128:color=0x8000|pal[(before&127)-96]
    assert actual[after]==color,('Original bitmap/color',key,time,before,after)
   source_checks+=len(data)
 for frame in range(report['model_count']):
  c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);actual=pixels(c);e=expected(frame,flip=flip)
   for (x,y),color in e.items():assert actual[y][x]==color,('MM model',frame,flip,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e)
 long(c,obj+12,address('Map_MMSpring'))
 springs=0
 for subtype,frames in report['spring_table'].items():
  c.word(obj+0x36,int(subtype))
  for pose,frame in enumerate(frames):
   c.byte(obj+0x22,pose);c.byte(obj+4,0x44);c.byte(obj+0x2a,0);c.run(8);actual=pixels(c);e=expected(frame)
   for (x,y),color in e.items():assert actual[y][x]==color,('MM original spring selector',subtype,pose,x,y)
   checked+=len(e);springs+=1
 long(c,obj+12,mapping)
 frame=report['public_models']['MM_Frame_0E0_0'];c.byte(obj+0x22,frame);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x500+act);c.word(0xff8e,time*2);c.run(8);actual=pixels(c);e=expected(frame,act,time)
   for (x,y),color in e.items():assert actual[y][x]==color,('MM original palette',act,time,x,y)
   checked+=len(e)
 c.word(0xfe10,0x500);c.word(0xff8e,2)
 # Command-F is the original 32X background clear, verified before native
 # composition so opaque MD terrain does not obscure the row-pattern oracle.
 import ctypes as C
 def chunks():
  c.dll.retro_serialize_size.restype=C.c_size_t
  size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size)
  result={};raw=buf.raw;at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if not length:break
   result[kind]=raw[at:at+length];at+=length
  return result
 def background_rows(time):
  original=bytes.fromhex(report['backdrop_pixels'][int(time==3)])
  mapped=bytes(0 if not v else 64+v-96 for v in original)
  return [mapped[y*320:(y+1)*320]for y in range(224)]+[bytes(320)]*16
 def buffers():
  raw=chunks()[37];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2];return ram
 gradient_checks=0
 c.byte(obj+0x22,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x500+act);c.word(0xff8e,time*2);c.run(8);data=chunks();ram=buffers();rows=background_rows(time)
   assert struct.unpack_from('<H',data[32],0x40)[0]&0x83==1,'MM engine global priority changed'
   for slot in range(64,80):
    actual=struct.unpack_from('<H',data[38],slot*2)[0];assert actual==(contract['palettes'][act*4+time][slot-64]^0x8000),('MM normalized gradient priority and RGB555',act,time,slot)
   for bank_index in range(2):
    for y in range(224):
     for x in(300,301):
      assert ram[bank_index*131072+512+y*512+x]==rows[y][x],('MM commandF row',act,time,bank_index,x,y)
      gradient_checks+=1
 c.word(0xfe10,0x500);c.word(0xff8e,2);c.run(8)
 for pose in (report['public_models']['MM_Frame_140_0'],report['public_models']['MM_Frame_0E0_0']):
  c.word(obj+16,c.word(0xf700)+160);c.byte(obj+0x22,pose);c.run(8)
  c.word(obj+16,c.word(0xf700)-256);c.run(8);ram=buffers();rows=background_rows(1)
  for bank_index in range(2):
   for y in range(94,132):
    for x in range(96,224):
     assert ram[bank_index*131072+512+y*512+x]==rows[y][x],('MM gradient dirty restoration',pose,bank_index,x,y)
     gradient_checks+=1
 # Edge/corner dirty boxes retain the original fixed screen backdrop too.
 for px,py,x0,x1,y0,y1 in ((0,112,0,64,94,132),(312,112,248,320,94,132),(240,0,176,304,0,8),(240,224,176,304,206,224)):
  c.byte(obj+0x22,report['public_models']['MM_Frame_140_0']);c.word(obj+16,c.word(0xf700)+px);c.word(obj+20,c.word(0xf704)+py);c.run(8)
  c.word(obj+16,c.word(0xf700)-256);c.run(8);ram=buffers();rows=background_rows(1)
  for bank_index in range(2):
   for y in range(y0,y1):
    for x in range(x0,x1):
     assert ram[bank_index*131072+512+y*512+x]==rows[y][x],('MM clipped backdrop restoration',px,py,bank_index,x,y)
     gradient_checks+=1
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 # Poison all unused resident tail bytes, reset cache as on a bank switch,
 # then decode all models. The packed source/kernel must never read this tail.
 import ctypes as C
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',str(OUT/'sh2.lst'))).read_text()
 def shlabel(name):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
 size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);assert c.dll.retro_serialize(buf,size)
 snapshot=bytearray(buf.raw);at=12
 while at+5<len(snapshot):
  kind,length=struct.unpack_from('<BI',snapshot,at);at+=5
  if kind==36:
   raw=snapshot[at:at+length];ram=bytearray(length);ram[::2]=raw[1::2];ram[1::2]=raw[::2]
   active_used=struct.unpack_from('>I',ram,shlabel('BGTexture')+28)[0]
   assert active_used<=report.get('runtime_used_bytes',report['bank_bytes'])
   start=shlabel('BGTexture')+active_used;end=shlabel('BGTexture')+64576
   ram[start:end]=bytes((i*73+91)&255 for i in range(end-start))
   for label in ('SSZCachedCount','SSZCachedEnd','MirroredObjectSource'):struct.pack_into('>I',ram,shlabel(label),0)
   raw=bytearray(length);raw[::2]=ram[1::2];raw[1::2]=ram[::2];snapshot[at:at+length]=raw;break
  at+=length
 assert c.dll.retro_unserialize(C.create_string_buffer(bytes(snapshot)),size)
 for frame in range(report['model_count']):
  c.byte(obj+0x22,frame);c.run(8);actual=pixels(c);e=expected(frame)
  for (x,y),color in e.items():assert actual[y][x]==color,('MM poisoned tail',frame,x,y)
  checked+=len(e)
 # An invalid scripted frame must not become an arbitrary RLE pointer.
 state=RenderState(c);before=state.sample()[0];native=c.word(0xfe04);c.byte(obj+0x22,255);c.run(8);after,_=state.sample()
 assert after-before>=7 and ((c.word(0xfe04)-native)&65535)>=7,'Invalid resident frame stalled the engine'
 ram=buffers();rows=background_rows(1)
 for bank_index in range(2):
  assert ram[bank_index*131072+512+112*512+160]==rows[112][160],'Invalid frame drew over source backdrop'
 result=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),bitmap_models=report['model_count'],checked_pixels=checked,source_color_pixels=source_checks,original_palettes=20,spring_selectors=springs,poisoned_cache_tail=True,invalid_frame_guard=True,gradient_pixels=gradient_checks,resident_bytes=64576,packed_bytes=report['bank_bytes'])
 (OUT/f'test-mm-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result

def effects(region,mode=0):
 c=core(region,mode,reset_transition_loader=True);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):blank(c,a)
 p=0xd000;display=address('DisplaySprite');long(c,p,display);c.byte(p+0x22,1);c.byte(p+0x26,0);c.byte(p+0x2a,0)
 c.byte(p+4,4);c.word(p+10,0x780);c.byte(0xf570,0);c.word(0xf56e,0)
 # This frozen bitmap probe must not inherit stage-entry damage flashing.
 c.word(p+0x34,0)
 tail=address('v_tails_tail')&65535
 if mode==2:long(c,tail,display)
 def advance():
  before=c.word(0xfe04);c.run(8)
  assert ((c.word(0xfe04)-before)&65535)>=7,'Frozen visual fixture did not advance gameplay'
 def place(x,y):
  c.word(p+16,x);c.word(p+20,y)
  if mode==2:c.word(tail+16,x);c.word(tail+20,y)
 cx,cy=c.word(0xf700),c.word(0xf704);place(cx-256,cy+112);advance();background=pixels(c)
 place(cx+160,cy+112);advance();normal=pixels(c)
 c.word(0xf56e,1200);c.byte(0xf570,1);advance();small=pixels(c);checked=0
 for dy in range(-24,25):
  for dx in range(-24,25):
   x,y=160+2*dx,112+2*dy
   if normal[y][x]!=background[y][x]:
    assert small[112+dy][160+dx]==normal[y][x],('Primary half-size pixel',mode,dx,dy,hex(small[112+dy][160+dx]),hex(normal[y][x]))
    checked+=1
 assert checked>30,('No visible body/tail source coverage',mode,checked)
 c.byte(0xf570,0);c.word(0xf56e,0);c.run(8)
 c.byte(0xf562,1);advance();grown=pixels(c);grown_checks=0
 for dy in range(-24,25):
  for dx in range(-24,25):
   x,y=160+dx,112+dy
   if normal[y][x]!=background[y][x]:
    assert grown[112+2*dy][160+2*dx]==normal[y][x],('Primary double-size pixel',mode,dx,dy)
    grown_checks+=1
 assert grown_checks>100
 result=dict(region=region,mode=mode,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),half_size_pixels=checked,double_size_pixels=grown_checks)
 (OUT/f'test-mm-render-effects-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n');return result

def busy(region,act=0,mode=1,fade=False,warmup=30,time=2):
 # Acts1/2 retain the original dense stress sites. Acts3..5 stand on original
 # MM220 hulls (subtypes5/21/2), keeping both radii supported while real
 # source objects animate/spawn nearby. Act5 uses its all-times patroller
 # at1856,161 rather than the daytime-only swimmers in the previous site.
 # See source-grounded-busy-sites.json.
 sites=((1904,1347),(1482,512),(2472,111),(3306,1055),(1769,159))
 c=core(region,mode,act,time);cx,cy=sites[act];c.byte(0xf744,0)
 c.word(0xf700,cx);c.word(0xf704,cy)
 for p in(0xd000,0xd4a0):
  c.word(p+16,cx+160);c.word(p+20,cy+80);c.byte(p+0x2a,2)
  for off in(0x18,0x1a,0x1c):c.word(p+off,0)
  c.word(p+0x34,127 if p==0xd000 else 123)
 if act>=2:
  from mm_busy_fixture import seed_grounded_spawn
  seed_grounded_spawn(c,cx+160,cy+80)
 # Follower tests memory after decrement:123 and122 both have bit2 clear;
 # resetting124 between SUBQ/BTST would briefly hide an otherwise visible body.
 for _ in range(warmup):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 slots=range(0xd940,0xf500,74);ring=address('RingLoss');mapping=address('Map_MMObjects')
 burst=next(a for a in slots if not pointer(a));blank(c,burst);long(c,burst,ring)
 c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 # Marina Madness has no Amazing Arena power switch.
 listing=Path(os.environ.get('ENGINE_TEST_SH2_LISTING',str(OUT/'sh2.lst'))).read_text()
 pose_labels={name:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff for name in ('PackedFrame','Command','TailsCommands','DrawTarget')}
 native_publish_ranges=((address('Mars_Publish'),address('Mars_SendStage')),(address('Mars_ReadPose'),address('Mars_TailFrameIDs')))
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0]
 longest=held=peak=render_frames=player_frames=original_frames=0;seen=set();stalls=[];updates64=None;submitted_visible=pose_visible=raw_mode_visible=safe_source_samples=0;committed_source_present=False
 for frame in range(600):
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1);current,models=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held>=2:stalls.append(frame)
  if frame==63:updates64=(c.word(0xfe04)-start)&65535
  active=[a for a in slots if pointer(a)];original=[a for a in active if pointer(a+12)==mapping]
  original_frames+=bool(original);seen.update(c.byte(a+0x22) for a in original)
  raw_mode_visible+=(c.word(0xf586)&6)==6
  player_frames+=c.byte(0xd005)==2;peak=max(peak,sum(pointer(a)==ring for a in active))
  # Raw packet tags distinguish resident stage originals from common actors.
  raw=state.buffer.raw;offset=12
  source_sample=coherent_native_source(raw,c.word(0xf586),native_publish_ranges)
  if source_sample is not None:
   committed_source_present=source_sample;safe_source_samples+=1
  submitted_visible+=committed_source_present
  while offset+5<state.size:
   kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
   if kind==36:
    data=raw[offset:offset+length];p=state.labels['ObjectFrameCount']
    count=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    render_frames+=any((data[state.labels['ObjectFrame']+n*6+5]&0xc0)==0x80 for n in range(count))
    def sw(name):
     q=pose_labels[name];return data[q+1]<<8|data[q]
    # DrawActors temporarily borrows Command for the separate tail/body. The
    # immutable packed Sonic index is exactly DecodeFrame's presence predicate.
    sonic=bool(sw('PackedFrame')&127);tails=bool(sw('TailsCommands')&0x200)
    q=pose_labels['DrawTarget'];target=int.from_bytes(bytes((data[q+1],data[q],data[q+3],data[q+2])),'big')
    pose_visible+=sonic and tails and(target!=0 or bool(sw('Command')&0x200))
    break
   offset+=length
 result=dict(region=region,act=act+1,mode=mode,power_fade=fade,warmup_frames=warmup,time=time,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),
  video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,
  first64_updates=updates64,peak_rings=peak,original_frames=original_frames,original_render_frames=render_frames,models=sorted(seen),
  active_player_frames=player_frames,submitted_visible_actor_frames=submitted_visible,raw_native_mode_visible_frames=raw_mode_visible,coherent_source_packet_samples=safe_source_samples,submitted_visibility_predicate="latched native mode flags outside publication/pose helpers and IRQ mask6/7; independent decoded pose flags",visible_pose_packet_frames=pose_visible,final_camera=[c.word(0xf700),c.word(0xf704)],stalls=stalls)
 (OUT/f'test-mm-busy-{region}-level{act+1}-mode{mode}{"-fade" if fade else ""}{"-warm"+str(warmup) if warmup!=30 else ""}{"-time"+str(time) if time!=2 else ""}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert seen<=set(json.loads((OUT/'mm-render-source.json').read_text())['public_models'].values()),('MM callback emitted invalid frame',result)
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and original_frames>=100 and render_frames>=100 and player_frames>=598,result
 if mode in(1,3):assert submitted_visible>=598 and pose_visible>=598 and safe_source_samples>=100,('Paired actors must remain visibly rendered',result)
 return result

def children_busy(region,mode=1):
 c=core(region,mode);slots=range(0xd940,0xf500,74)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 parent,burst=[a for a in slots if not pointer(a)][-2:]
 blank(c,parent);long(c,parent,address('MM_Obj140'));c.word(parent+16,c.word(0xf700)+160);c.word(parent+20,c.word(0xf704)+128);c.run(2)
 c.byte(parent+0x3c,1);c.word(parent+0x38,1)
 ring=address('RingLoss');piece=address('AA_BridgePiece')
 blank(c,burst);long(c,burst,ring);c.word(burst+16,c.word(0xf700)+160);c.word(burst+20,c.word(0xf704)+80);c.word(0xfe20,99)
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0];held=longest=peak=pieces=0;seen=set()
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,_=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  active=[a for a in slots if pointer(a)];children=[a for a in active if pointer(a)==piece]
  peak=max(peak,sum(pointer(a)==ring for a in active));pieces=max(pieces,len(children));seen.update(c.byte(a+0x22) for a in children if c.byte(a+5)==2 and c.byte(a+4)&0x80)
 result=dict(region=region,mode=mode,video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,
  longest_renderer_hold=longest,peak_rings=peak,peak_bridge_pieces=pieces,bridge_piece_models=sorted(seen),rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest())
 (OUT/f'test-mm-children-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and pieces==4 and seen=={2,3,4,5},result
 return result

def blast_busy(region,mode=1):
 c=core(region,mode);slots=range(0xd940,0xf500,74)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 parent,burst=[a for a in slots if not pointer(a)][-2:]
 blank(c,parent);long(c,parent,address('MM_Blast1B4'));c.word(parent+16,c.word(0xf700)+160);c.word(parent+20,c.word(0xf704)+112)
 ring=address('RingLoss');spark=address('MM_BlastSpark')
 blank(c,burst);long(c,burst,ring);c.word(burst+16,c.word(0xf700)+160);c.word(burst+20,c.word(0xf704)+80);c.word(0xfe20,99)
 report=json.loads((OUT/'mm-render-source.json').read_text());expected={report['public_models'][f'MM_Frame_Spark_{i}'] for i in range(3)}
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0];held=longest=peak=sparks=0;seen=set()
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,_=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  active=[a for a in slots if pointer(a)];children=[a for a in active if pointer(a)==spark]
  peak=max(peak,sum(pointer(a)==ring for a in active));sparks=max(sparks,len(children));seen.update(c.byte(a+0x22) for a in children if c.byte(a+5)==2 and c.byte(a+4)&0x80)
 result=dict(region=region,mode=mode,video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,peak_rings=peak,peak_original_sparks=sparks,spark_models=sorted(seen),rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest())
 (OUT/f'test-mm-blast-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and sparks==6 and seen==expected,result
 return result

if __name__=='__main__':
 try:
  arg=sys.argv[1] if len(sys.argv)>1 else 'auto'
  result=blast_busy(arg[6:],int(sys.argv[2]) if len(sys.argv)>2 else 1) if arg.startswith('blast-') else children_busy(arg[9:],int(sys.argv[2]) if len(sys.argv)>2 else 1) if arg.startswith('children-') else busy(arg[5:],int(sys.argv[2])-1,int(sys.argv[3]),False,int(sys.argv[4]) if len(sys.argv)>4 else 30,int(sys.argv[5]) if len(sys.argv)>5 else 2) if arg.startswith('busy-') else effects(arg[8:],int(sys.argv[2]) if len(sys.argv)>2 else 0) if arg.startswith('effects-') else scenario(arg)
  print('REPORT',json.dumps(result),flush=True)
 except BaseException:
  traceback.print_exc();sys.stdout.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
