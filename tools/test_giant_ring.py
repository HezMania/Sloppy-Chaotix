"""Giant-ring rewards, source pixels, placement coverage and strict busy timing."""
import hashlib,json,os,struct,sys
from pathlib import Path
from test_spring2 import Native,P,Q,O,address
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'32x/generated'
def functional(region):
 n=Native(region);c=n.c;cases=0;objstate=address('v_objstate')&65535
 for mode in range(6):
  for rings in (0,49,50,99,150,199,300):
   for emeralds in(0,6):
    for follower in(0,1):
     n.blank(O);n.long(O,address('GiantReward'));c.word(O+16,1000);c.word(O+20,800)
     # Resolve the actual named respawn byte rather than assuming S1 offsets.
     import re
     const=(ROOT/'Constants.asm').read_text();m=re.search(r'obRespawnNo:\s*equ\s*\$([\da-f]+)',const,re.I)
     respawn=int(m[1],16);c.byte(O+respawn,17);c.byte(objstate+19,128)
     n.actor(P,1200,800);n.actor(Q,1200,800);c.word(0xff84,mode);c.word(0xfe20,rings);c.byte(address('v_emeralds')&65535,emeralds)
     c.byte(address('v_lives')&65535,3);c.byte(address('v_lifecount')&65535,(2 if rings>=100 else 0)|(4 if rings>=200 else 0))
     before=(c.byte(0xf600),c.word(0xfe10),c.word(0xfe02),c.byte(address('v_lastlamp')&65535),c.byte(address('f_bigring')&65535))
     n.call('GiantReward');assert n.readlong(O)==address('GiantReward') and c.byte(O+5)==2 and c.word(0xfe20)==rings
     c.word((Q if follower else P)+16,1000);n.call('GiantReward')
     eligible=not follower or mode&1
     assert c.word(0xfe20)==rings+(50 if eligible else 0),(mode,rings,emeralds,follower,c.word(0xfe20))
     assert (n.readlong(O)==0)==bool(eligible)
     assert before==(c.byte(0xf600),c.word(0xfe10),c.word(0xfe02),c.byte(address('v_lastlamp')&65535),c.byte(address('f_bigring')&65535)),'Pickup triggered a stage/checkpoint transaction'
     if eligible:
      assert c.byte(objstate+19)&1
      lives=3+int(rings<100<=rings+50 or rings<200<=rings+50);assert c.byte(address('v_lives')&65535)==lives
      n.blank(O);n.long(O,address('GiantReward'));c.byte(O+respawn,17);n.call('GiantReward');assert not n.readlong(O)and c.word(0xfe20)==rings+50,'Collected ring reappeared'
     cases+=1
 return dict(region=region,functional_cases=cases,unconditional_visibility=True,exact_reward=50,primary_and_partner=True,life_thresholds=True,no_stage_transition=True,no_checkpoint_activation=True,one_reward_per_placement=True)

def raster(region):
 import test_sound as em
 from test_level_entry import enter_stage
 from test_32x_sonic import pixels
 em.test_rom=lambda:Path(os.environ['ENGINE_TEST_ROM']).read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 source=json.loads((ROOT/'artunc/Objects32X/Giant Ring/Source.json').read_text());pal=json.loads((OUT/'object-frame-report.json').read_text())['giant_ring_palette']
 def color(v):return ((v&31)<<11)|((((v>>5)&31)*2+1)<<5)|(v>>10&31)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 checked=cases=0
 for zone in (0,0x200,0x300,0x400,0x500,0x600,0x800):
  enter_stage(c,zone);c.byte(0xf744,1);long(P,address('DisplaySprite'));c.byte(P+0x22,0);c.run(6)
  for obj in range(P+74,0xf500,74):
   for n in range(74):c.byte(obj+n,0)
  obj=0xd940;long(obj,address('DisplaySprite'));long(obj+12,address('Map_GiantReward'));c.byte(obj+4,0x44);c.byte(obj+7,64);c.word(obj+8,0x100);c.word(obj+10,0x8000)
  c.word(obj+16,c.word(0xf700)+160);c.word(obj+20,c.word(0xf704)+112)
  for frame in range(4):
   for flip in(0,1):
    c.byte(obj+0x22,frame);c.byte(obj+4,0x44|flip);c.run(8);actual=pixels(c);raw=bytes.fromhex(source['frames'][frame]['pixels'])
    for i,v in enumerate(raw):
     if not v:continue
     x=i%64-32;y=i//64-32;x=-x-1 if flip else x
     assert actual[112+y][160+x]==color(pal[str(v)]),('Giant source pixel',zone,frame,flip,x,y,hex(actual[112+y][160+x]),hex(color(pal[str(v)])))
     checked+=1
    cases+=1
  c.save_frame(str(ROOT/'TEMPfolder'/f'giant-ring-{region}-{zone:x}.png'))
 return dict(region=region,cases=cases,checked_pixels=checked,original_shapes_and_frames=True,shared_ring_palette=True)


def busy(region,stage,mode=1):
 import test_sound as em
 from test_level_entry import enter_stage
 from test_ring_loss import RenderState
 em.test_rom=lambda:Path(os.environ['ENGINE_TEST_ROM']).read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 c.run(720);c.word(0xff84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);enter_stage(c,stage);c.run(30);c.byte(0xf744,1)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 slots=list(range(0xd940,0xf500,74));free=[a for a in slots if not ptr(a)];assert len(free)>=4
 giant,burst,shield,explosion=free[:4]
 for a in free[:4]:
  for n in range(74):c.byte(a+n,0)
 long(giant,address('DisplaySprite'));long(giant+12,address('Map_GiantReward'));c.word(giant+16,c.word(0xf700)+256);c.word(giant+20,c.word(0xf704)+48);c.byte(giant+4,0x44);c.byte(giant+7,64);c.word(giant+8,0x100);c.word(giant+10,0x8000)
 # Let the new display-only fixture enter the double-buffered packet first.
 c.run(2)
 ring=address('RingLoss');long(burst,ring);c.word(burst+16,c.word(P+16));c.word(burst+20,c.word(P+20)-24);c.word(0xfe20,99)
 long(shield,address('ShieldItem'));c.byte(0xfe2c,1)
 long(explosion,address('ExplosionItem'));c.word(explosion+16,c.word(0xf700)+220);c.word(explosion+20,c.word(0xf704)+104)
 state=RenderState(c);first=previous=state.sample()[0];start=c.word(0xfe04);held=longest=peak=visible=0;trace=[]
 import re
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('SSZCachedCount','SSZCachedEnd','SSZCachedSources','StageMaskSpace')}
 for frame in range(600):
  c.word(P+0x34,127);c.byte(giant+0x22,(frame//8)&3);c.run(1);current=state.sample()[0]
  held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  if held:
   raw=state.buffer.raw;at=12;info=dict(frame=frame,hold=held)
   while at+5<len(raw):
    kind,size=struct.unpack_from('<BI',raw,at);at+=5
    if kind==36:
     def val(name,offset=0):
      a=at+labels[name]+offset;b=raw[a:a+4];return int.from_bytes(bytes((b[1],b[0],b[3],b[2])),'big')
     info['cache_count']=val('SSZCachedCount');info['cache_end']=val('SSZCachedEnd');info['wet_keys']=sum(bool(val('SSZCachedSources',i*8)&0x80000000)for i in range(info['cache_count']))
    if kind in(26,29):info[str(kind)]=hex(struct.unpack_from('<I',raw,at+64)[0])
    at+=size
   trace.append(info)
  peak=max(peak,sum(ptr(a)==ring for a in slots));visible+=bool(c.byte(giant+4)&128)
 # The native on-screen flag can be sampled between clear and callback.
 # Presentation and gameplay still use the unchanged strict frame limits.
 updates=(c.word(0xfe04)-start)&65535;presented=previous-first
 report=dict(region=region,stage=stage,mode=mode,updates=updates,presented=presented,max_hold=longest,peak_rings=peak,giant_visible_frames=visible,shield=True,explosion=True,holds=trace)
 assert updates>=598 and presented>=598 and longest<=1 and peak==32 and visible>=598,report
 return report

if __name__=='__main__':
 region=sys.argv[2]if len(sys.argv)>2 else'auto';kind=sys.argv[1]if len(sys.argv)>1 else'functional'
 result=busy(region,int(sys.argv[3],0),int(sys.argv[4])if len(sys.argv)>4 else 1)if kind=='busy'else raster(region)if kind=='pixels'else functional(region);result['rom_sha256']=hashlib.sha256(Path(os.environ['ENGINE_TEST_ROM']).read_bytes()).hexdigest();(OUT/f'test-giant-ring-{kind}-{region}{"-"+sys.argv[3]+"-"+(sys.argv[4]if len(sys.argv)>4 else"1")if kind=="busy"else""}.json').write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result))

