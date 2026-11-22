"""Shipping/staged AA original bitmap, palette, polygon and arch priority checks."""
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from build_32x_ssz import decode_stream as unrle
from test_ring_loss import RenderState
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
ROM=Path(os.environ.get('AA_TEST_ROM',str(ROOT/'sonic-engine.32x')))
LIST=Path(os.environ.get('ENGINE_TEST_LISTING',str(ROOT/'sonic32x.lst')))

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
def core(region,mode=0,act=0,time=2):
 em.test_rom=lambda:ROM.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xff98,time);c.word(0xfe10,0x400+act);c.word(0xfe02,1);c.run(480)
 assert c.byte(0xf600)==12 and c.byte(0xd005)==2
 return c

def scenario(region):
 c=core(region);c.byte(0xf744,1);long(c,0xd000,address('TTZ_Return'));c.run(4)
 c.word(0xd010,c.word(0xf700)-256)
 for a in range(0xd940,0xf500,74):blank(c,a)
 obj=0xd940;mapping=address('Map_AAObjects');display=address('DisplaySprite')
 long(c,obj,display);long(c,obj+12,mapping);c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
 c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
 report=json.loads((OUT/'aa-render-source.json').read_text());bank=(OUT/'aa-object-bank.bin').read_bytes()
 contract=json.loads((ROOT/'artunc/AA Chaotix/Source.json').read_text());checked=0
 def palette(act=0,time=1):return struct.unpack_from('>96H',bank,report['palette_base']+(act*4+time)*192)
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
  b,n=map(int,key.split(':'));old=contract['source']['banks'][str(b)][n]
  data=unrle(bank[report['pixel_base']+f['offset']:],f['width']*f['height'])
  for time,pal in enumerate(contract['palettes']):
   actual=struct.unpack_from('>96H',bank,report['palette_base']+time*192)
   for before,after in zip(bytes.fromhex(old['pixels']),data):
    if not before:assert not after;continue
    r,g,b=contract['source']['palette'][before]
    color=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    if 96<=before&127<128:color=0x8000|pal[(before&127)-96]
    assert actual[after]==color,('Original bitmap/color',key,time,before,after)
   source_checks+=len(data)
 for frame in range(report['model_count']):
  c.byte(obj+0x22,frame)
  for flip in range(4):
   c.byte(obj+4,0x44|flip);c.byte(obj+0x2a,flip);c.run(8);actual=pixels(c);e=expected(frame,flip=flip)
   for (x,y),color in e.items():assert actual[y][x]==color,('AA model',frame,flip,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e)
 long(c,obj+12,address('Map_AASpring'))
 for kind,subtype in enumerate((0,2,3,8)):
  c.word(obj+0x36,subtype)
  for pose in range(3):
   c.byte(obj+0x22,pose);c.byte(obj+4,0x44);c.byte(obj+0x2a,0);c.run(8);actual=pixels(c);e=expected(82+kind*3+pose)
   for (x,y),color in e.items():assert actual[y][x]==color,('AA original spring selector',subtype,pose,x,y)
   checked+=len(e)
 long(c,obj+12,mapping)
 frame=report['public_models']['AA_Frame_050_0'];c.byte(obj+0x22,frame);c.byte(obj+4,0x44);c.byte(obj+0x2a,0)
 for act in range(5):
  for time in range(4):
   c.word(0xfe10,0x400+act);c.word(0xff98,time*2);c.run(8);actual=pixels(c);e=expected(frame,act,time)
   for (x,y),color in e.items():assert actual[y][x]==color,('AA original palette',act,time,x,y)
   checked+=len(e)
 c.word(0xfe10,0x400);c.word(0xff98,2)
 # The original meshes have four/five/four flat vertices, not 5/6/7 vertices:
 # those latter numbers identify resources uploaded by command $0B.
 sine=struct.unpack('>256h',bytes.fromhex(contract['runtime']['sine']))
 def polygon(kind,angle,act=0,time=1):
  sin,cos=sine[angle],sine[(angle+64)&255]
  points=[(160+((x*cos-y*sin)>>14),112+((x*sin+y*cos)>>14)) for x,y in contract['runtime']['mesh_vertices'][kind]]
  rows={}
  for (x,y),(xx,yy) in zip(points,points[1:]+points[:1]):
   dx=abs(xx-x);sx=1 if x<xx else -1;dy=-abs(yy-y);sy=1 if y<yy else -1;error=dx+dy
   while True:
    rows.setdefault(y,[]).append(x)
    if x==xx and y==yy:break
    e=error*2
    if e>=dy:error+=dy;x+=sx
    if e<=dx:error+=dx;y+=sy
  source_color=105 if kind==0 else 96;color=rgb(palette(act,time)[report['source_color_map'][str(source_color)]])
  return {(x,y):color for y,row in rows.items() for x in range(min(row),max(row)+1) if 0<=x<320 and 0<=y<224}
 long(c,obj+12,address('Map_AAMesh'));meshes=0
 for kind in range(3):
  c.byte(obj+0x22,kind)
  for angle in range(256):
   c.byte(obj+0x26,angle);c.run(4);actual=pixels(c);e=polygon(kind,angle)
   for (x,y),color in e.items():assert actual[y][x]==color,('Original mesh',kind,angle,x,y,hex(actual[y][x]),hex(color))
   checked+=len(e);meshes+=1
 # Flat command colors and all three mesh resources also retain each theme.
 for act in range(5):
  for time in range(4):
   source_palette=contract['palettes'][act*4+time]
   for source_color in(96,105,62):
    r,g,b=contract['source']['palette'][source_color]
    color=0x8000|((b*31+127)//255)<<10|((g*31+127)//255)<<5|((r*31+127)//255)
    if source_color>=96:color=0x8000|source_palette[source_color-96]
    assert palette(act,time)[report['source_color_map'][str(source_color)]]==color,('Original procedural color',act,time,source_color)
   c.word(0xfe10,0x400+act);c.word(0xff98,time*2)
   for kind in range(3):
    c.byte(obj+0x22,kind);c.byte(obj+0x26,47);c.run(4);actual=pixels(c);e=polygon(kind,47,act,time)
    for (x,y),color in e.items():assert actual[y][x]==color,('Mesh palette',act,time,kind,x,y)
    checked+=len(e)
 result=dict(region=region,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),bitmap_models=report['model_count'],checked_pixels=checked,
  source_color_pixels=source_checks,original_palettes=20,mesh_phases=meshes,mesh_palette_cases=60,procedural_source_colors=60,spring_selectors=12,bank_bytes=report['bank_bytes'],resident_bytes=64576)
 (OUT/f'test-aa-32x-{region}.json').write_text(json.dumps(result,indent=2)+'\n');return result

def effects(region,mode=0):
 c=core(region,mode);c.byte(0xf744,1)
 for a in range(0xd940,0xf500,74):blank(c,a)
 p=0xd000;display=address('DisplaySprite');long(c,p,display);c.byte(p+0x22,1);c.byte(p+0x26,0);c.byte(p+0x2a,0)
 c.byte(p+4,4);c.word(p+10,0x780);c.byte(0xf570,0);c.word(0xf56e,0)
 tail=address('v_tails_tail')&65535
 if mode==2:long(c,tail,display)
 def place(x,y):
  c.word(p+16,x);c.word(p+20,y)
  if mode==2:c.word(tail+16,x);c.word(tail+20,y)
 cx,cy=c.word(0xf700),c.word(0xf704);place(cx-256,cy+112);c.run(8);background=pixels(c)
 place(cx+160,cy+112);c.run(8);normal=pixels(c)
 c.word(0xf56e,1200);c.byte(0xf570,1);c.run(8);small=pixels(c);checked=0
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
  obj=0xd940;report=json.loads((OUT/'aa-render-source.json').read_text());bank=(OUT/'aa-object-bank.bin').read_bytes()
  f=json.loads((ROOT/'artunc/AA Chaotix/Source.json').read_text())['source']['banks']['41'][20]
  colors=struct.unpack_from('>96H',bank,report['palette_base']+192);raw=bytes.fromhex(f['pixels'])
  shape={(160+f['x']+x,112+f['y']+y):rgb(colors[report['source_color_map'][str(v)]]) for y in range(f['height']) for x in range(f['width']) if (v:=raw[y*f['width']+x])}
  best=[];bestx=0;body=None
  for ox in (-48,-32,32,48):
   c.word(p+16,cx+160+ox);c.run(8);candidate=pixels(c)
   points=[(x,y) for (x,y),color in shape.items() if candidate[y][x]!=background[y][x] and candidate[y][x]!=color]
   if len(points)>len(best):best=points;bestx=ox;body=candidate
  assert len(best)>10,('Arch/body fixture has no overlap',len(best))
  c.word(p+16,cx+160+bestx)
  long(c,obj,display);long(c,obj+12,address('Map_AAObjects'));c.byte(obj+4,0x44);c.byte(obj+7,127);c.word(obj+8,0x180)
  c.byte(obj+0x22,report['public_models']['AA_Frame_008_0']);c.word(obj+16,cx+160);c.word(obj+20,cy+112)
  c.word(obj+10,0);c.run(8);front=pixels(c)
  for x,y in best:assert front[y][x]==body[y][x],('Inactive arch masked the player',x,y)
  c.word(obj+10,8);c.run(8);behind=pixels(c)
  for x,y in best:assert behind[y][x]==shape[x,y],('Active arch failed to cover player',x,y,hex(behind[y][x]),hex(shape[x,y]))
  arch_checks=len(best)
 result=dict(region=region,mode=mode,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),half_size_pixels=checked,arch_priority_pixels=arch_checks)
 (OUT/f'test-aa-render-effects-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n');return result

def busy(region,act=0,mode=1,fade=False,warmup=30,time=2):
 # Densest original parent-origin windows; real loader/handlers spawn children.
 sites=((514,3276),(960,1592),(748,636),(232,832),(984,1256))
 c=core(region,mode,act,time);cx,cy=sites[act];c.byte(0xf744,0)
 c.word(0xf700,cx);c.word(0xf704,cy)
 for p in(0xd000,0xd4a0):
  c.word(p+16,cx+160);c.word(p+20,cy+80);c.byte(p+0x2a,2)
  for off in(0x18,0x1a,0x1c):c.word(p+off,0)
  c.word(p+0x34,120)
 for _ in range(warmup):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 slots=range(0xd940,0xf500,74);ring=address('RingLoss');mapping=address('Map_AAObjects')
 burst=next(a for a in slots if not pointer(a));blank(c,burst);long(c,burst,ring)
 c.word(burst+16,c.word(0xd010));c.word(burst+20,c.word(0xd014)-24);c.word(0xfe20,99)
 if fade:c.byte(0xf56c,c.byte(0xf56c)|1)
 state=RenderState(c);start=c.word(0xfe04);first=previous=state.sample()[0]
 longest=held=peak=render_frames=player_frames=original_frames=0;seen=set();stalls=[];updates64=None
 for frame in range(600):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);current,models=state.sample()
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held>=2:stalls.append(frame)
  if frame==63:updates64=(c.word(0xfe04)-start)&65535
  active=[a for a in slots if pointer(a)];original=[a for a in active if pointer(a+12)==mapping]
  original_frames+=bool(original);seen.update(c.byte(a+0x22) for a in original)
  player_frames+=c.byte(0xd005)==2;peak=max(peak,sum(pointer(a)==ring for a in active))
  # Raw packet tags distinguish resident stage originals from common actors.
  raw=state.buffer.raw;offset=12
  while offset+5<state.size:
   kind,length=struct.unpack_from('<BI',raw,offset);offset+=5
   if kind==36:
    data=raw[offset:offset+length];p=state.labels['ObjectFrameCount']
    count=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    render_frames+=any((data[state.labels['ObjectFrame']+n*6+5]&0xc0)==0x80 for n in range(count));break
   offset+=length
 result=dict(region=region,act=act+1,mode=mode,power_fade=fade,warmup_frames=warmup,time=time,rom_sha256=hashlib.sha256(ROM.read_bytes()).hexdigest(),
  video_frames=600,gameplay_updates=(c.word(0xfe04)-start)&65535,presented_frames=previous-first,longest_renderer_hold=longest,
  first64_updates=updates64,peak_rings=peak,original_frames=original_frames,original_render_frames=render_frames,models=sorted(seen),
  active_player_frames=player_frames,final_camera=[c.word(0xf700),c.word(0xf704)],stalls=stalls)
 (OUT/f'test-aa-busy-{region}-level{act+1}-mode{mode}{"-fade" if fade else ""}{"-warm"+str(warmup) if warmup!=30 else ""}{"-time"+str(time) if time!=2 else ""}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and original_frames>=100 and render_frames>=100 and player_frames>=598,result
 return result

def children_busy(region,mode=1):
 c=core(region,mode);slots=range(0xd940,0xf500,74)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 parent,burst=[a for a in slots if not pointer(a)][-2:]
 blank(c,parent);long(c,parent,address('AA_Obj140'));c.word(parent+16,c.word(0xf700)+160);c.word(parent+20,c.word(0xf704)+128);c.run(2)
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
 (OUT/f'test-aa-children-{region}-mode{mode}.json').write_text(json.dumps(result,indent=2)+'\n')
 assert result['gameplay_updates']>=598 and longest<=1,result
 assert peak==32 and pieces==4 and seen=={2,3,4,5},result
 return result

if __name__=='__main__':
 try:
  arg=sys.argv[1] if len(sys.argv)>1 else 'auto'
  result=children_busy(arg[9:],int(sys.argv[2]) if len(sys.argv)>2 else 1) if arg.startswith('children-') else busy(arg[5:],int(sys.argv[2])-1,int(sys.argv[3]),len(sys.argv)>4 and sys.argv[4]=='fade',int(sys.argv[5]) if len(sys.argv)>5 else 30,int(sys.argv[6]) if len(sys.argv)>6 else 2) if arg.startswith('busy-') else effects(arg[8:],int(sys.argv[2]) if len(sys.argv)>2 else 0) if arg.startswith('effects-') else scenario(arg)
  print('REPORT '+json.dumps(result),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
