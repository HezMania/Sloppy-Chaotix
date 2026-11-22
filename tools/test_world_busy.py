"""Original World machines, full actors/AI and32-ring bursts under strict NTSC timing."""
import hashlib,json,os,re,struct,sys,threading,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_ring_loss import RenderState
from mm_busy_fixture import seed_grounded_spawn
from test_mm_32x import coherent_native_source
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)

def scenario(region,time,mode,site='cabinet'):
 timer=threading.Timer(120,lambda:os._exit(2));timer.daemon=True;timer.start()
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.word(0xFF84,mode);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFFE8,time);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480)
 assert c.byte(0xF600)==12 and c.byte(0xD005)==2
 slots=range(0xD940,0xF500,74)
 x,y=(1712,168)if site=='cabinet'else(2700,168)
 c.word(0xF700,x-160);c.word(0xF704,0);seed_grounded_spawn(c,x,y)
 for _ in range(30 if site=='cabinet'else 400):c.word(0xD034,127);c.word(0xD4D4,123);c.run(1)
 assert(ptr(0xD000),ptr(0xD4A0))==(address('SonicPlayer'),address('TailsFollower'))
 if site in('roulette','repair'):
  wheel=next(a for a in slots if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x14)
  assert c.word(wheel+0x30)==7,('Actual source roulette not free-spinning',c.word(wheel+0x30))
 burst=next(a for a in slots if not ptr(a))
 for n in range(74):c.byte(burst+n,0)
 ring=address('RingLoss');put(burst,ring);c.word(burst+16,c.word(0xD010));c.word(burst+20,c.word(0xD014)-24);c.word(0xFE20,99)
 if site=='repair':c.word(0x9f66,16) # Real bounded plane-B rebuild during the burst.
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)&0x3ffff for n in('PackedFrame','Command','TailsCommands','DrawTarget')}
 publication=((address('Mars_Publish'),address('Mars_SendStage')),(address('Mars_ReadPose'),address('Mars_TailFrameIDs')))
 state=RenderState(c);native=c.word(0xFE04);previous=state.sample()[0];first=previous;held=longest=peak=original=players=submitted=decoded_visible=safe_samples=0;models=set();positions=set();committed=False;raw_visible=0;hold_trace=[]
 for frame in range(600):
  c.word(0xD034,127);c.word(0xD4D4,123);c.run(1);current,commands=state.sample();held=held+1 if current==previous else 0;longest=max(longest,held);previous=current
  assert c.word(0xFE08)==0 and c.byte(0xF600)==12 and c.word(0xFE10)==0x800
  active=[a for a in slots if ptr(a)];peak=max(peak,sum(ptr(a)==ring for a in active))
  if held>1 and len(hold_trace)<24:
   pop=[(c.byte(a+0x2c),c.word(a+0x3a),c.word(a+0x3e))for a in active if ptr(a)==address('World_Obj274')and 0x28<=c.byte(a+0x2c)<=0x38 and c.word(a+16)>=2816]
   hold_trace.append(dict(video_frame=frame,held=held,native_count=c.word(0xFE04),ring_count=sum(ptr(a)==ring for a in active),selection=c.word(0x9FA4),pop_states=pop))
  source=[a for a in active if ptr(a+12)==address('Map_WorldObjects')and c.byte(a+4)&128];original+=bool(source);models.update(c.byte(a+34)for a in source)
  players+=int((ptr(0xD000),ptr(0xD4A0))==(address('SonicPlayer'),address('TailsFollower'))and c.byte(0xD005)==c.byte(0xD4A5)==2)
  raw_visible+=int(c.word(0xF586)&6==6);positions.add((c.word(0xD010),c.word(0xD014)))
  raw=state.buffer.raw;sample=coherent_native_source(raw,c.word(0xF586),publication)
  if sample is not None:committed=sample;safe_samples+=1
  submitted+=committed;at=12
  while at+5<len(raw):
   kind,length=struct.unpack_from('<BI',raw,at);at+=5
   if kind==36:
    data=raw[at:at+length]
    def word(n):p=labels[n];return data[p+1]<<8|data[p]
    p=labels['DrawTarget'];target=int.from_bytes(bytes((data[p+1],data[p],data[p+3],data[p+2])),'big')
    decoded_visible+=bool(word('PackedFrame')&127)and bool(word('TailsCommands')&0x200)and(target!=0 or bool(word('Command')&0x200))
    break
   at+=length
 updates=(c.word(0xFE04)-native)&65535;presented=(previous-first)&65535
 report=dict(region=region,time=time,mode=mode,site=site,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),video_frames=600,native_updates=updates,presented_frames=presented,max_hold=longest,peak_lost_rings=peak,original_render_frames=original,normal_player_frames=players,raw_both_visible=raw_visible,submitted_both_visible=submitted,decoded_both_visible=decoded_visible,coherent_samples=safe_samples,original_models=sorted(models),positions=len(positions),hold_trace=hold_trace)
 out=ROOT/f'32x/generated/test-world-busy-{region}-{time}-{mode}-{site}.json';out.write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
 if site=='repair':assert c.word(0x9f66)==0,'Background repair did not finish'
 assert path.read_bytes()==image
 assert updates>=598 and presented>=598 and longest<=1,report
 assert peak==32 and original>=100 and players==600 and submitted>=598 and decoded_visible>=598,report
 timer.cancel()
if __name__=='__main__':
 try:scenario(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]if len(sys.argv)>4 else'cabinet');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
