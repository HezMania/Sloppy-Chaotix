"""Fixed MM2 water plane: real native routines, live CLUT and strict busy timing.

Select an immutable ENGINE_TEST_ROM/LISTING/SH2_LISTING bundle. Each invocation
owns a fresh emulator; no timing thresholds are relaxed for the water effect.
"""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
ROM=Path(os.environ['ENGINE_TEST_ROM'])
os.environ['MM_TEST_ROM']=str(ROM)
os.environ['SPRING_TEST_ROM']=str(ROM)
from test_spring2 import Native,P,Q
from test_mm_32x import core,long,address,blank
from test_ring_loss import RenderState

def native(region):
 n=Native(region);c=n.c;checks=[]
 for zone in (0,0x100,0x200,0x500,0x501,0x502,0x504,0x800):
  c.word(0xfe10,zone);n.call('Water_LevelInit')
  assert c.byte(0xf64c)==(zone==0x501)
 checks.append('water restricted to MM Act 2')
 c.word(0xfe10,0x501);n.call('Water_LevelInit')
 for mode in range(4):
  c.word(0xff84,mode)
  for a in (P,Q):
   n.actor(a,1000,0x750,vx=0x600,vy=0x400)
   n.call('Sonic_Water',a)
   assert c.byte(a+0x2a)&64 and c.word(a+0x18)==0x300 and c.word(a+0x1a)==0x100
   n.call('Sonic_Water',a)
   assert c.word(a+0x18)==0x300 and c.word(a+0x1a)==0x100
   c.word(a+0x14,0x700);c.word(a+0x1a,0xfd00);n.call('Sonic_Water',a)
   assert not c.byte(a+0x2a)&64 and c.word(a+0x1a)==0xfa00
 checks.append('both actors enter/exit once in every character mode')
 for camera,line in ((0,225),(0x6ce,97),(0x72e,1),(0x750,1)):
  c.word(0xf704,camera);out=n.call('Mars_WaterFlags',d2=0)
  assert out[2]==line,(camera,out[2],line)
 checks.append('waterline packet clamps to the viewport independently of actor roles')
 # Speed-shoes ownership is engine-global; use the known variable from Variables.asm.
 import re
 shoes=int(re.search(r'v_shoes:\s*equ \$FFFF([0-9A-F]+)',(ROOT/'Variables.asm').read_text())[1],16)
 for active in (0,1):
  c.byte(shoes,active);n.actor(P,1000,0x760);n.call('Sonic_Water',P)
  assert c.word(0xf760)==(0x600 if active else 0x300)
  assert c.word(0xf762)==(12 if active else 6)
 c.byte(shoes,0);checks.append('underwater speed shoes retain their boost')
 c.word(0xff84,1);n.actor(P,1000,0x760);n.actor(Q,1000,0x760)
 n.call('Water_LevelInit');c.word(0xfe08,0)
 for tick in range(59):
  n.call('Water_Breath')
  assert c.word(0xfe14)==30 and c.byte(0xf64d)==30
 n.call('Water_Breath');assert c.word(0xfe14)==29 and c.byte(0xf64d)==29
 n.call('Water_LevelInit')
 checks.append('air seconds decrement once per 60 gameplay updates')
 c.byte(0xf7ce,1);c.byte(0xf7cf,1);n.call('Water_Breath')
 assert c.word(0xfe14)==29 and c.byte(0xf64d)==29
 c.word(P+0x14,0x720);n.call('Water_Breath')
 assert c.word(0xfe14)==30 and c.byte(0xf64d)==29
 c.word(0xfe08,1);n.call('Water_Breath');assert c.byte(0xf64d)==30
 c.word(0xfe08,0);c.word(P+0x14,0x760)
 c.word(0xfe14,1);c.byte(0xf7ce,1);n.call('Water_Breath');assert c.byte(P+5)==6
 c.byte(0xf64d,1);c.byte(0xf7cf,1);n.call('Water_Breath')
 assert c.byte(0xf64d)==30 and c.byte(Q+5)==2
 checks.append('independent air, surface refill, debug safety, drowning and follower recall')
 # All 512 RGB combinations, both packed positions: saturated subtraction.
 colors=[(r<<8)|(g<<4)|b for r in range(0,16,2) for g in range(0,16,2) for b in range(0,16,2)]
 for at in range(0,len(colors),64):
  for i,v in enumerate(colors[at:at+64]):c.word(0xfb00+i*2,v)
  for y,line,state in ((0x600,255,0),(0x6ce,95,0),(0x72e,255,1),(0x750,255,1)):
   c.word(0xf704,y);n.call('Water_UpdateDisplay')
   assert c.byte(0xf625)==line and c.byte(0xf64e)==state
  for i,v in enumerate(colors[at:at+64]):
   expected=sum(max(0,((v>>s)&14)-2)<<s for s in (0,4,8))
   assert c.word(0xfa80+i*2)==expected
 checks.append('all native palette colors and dry/mixed/submerged viewport states')
 return dict(region=region,checks=checks,native_calls=n.calls)

def chunks(state):
 state.sample();raw=state.buffer.raw;at=12;out={}
 while at+5<len(raw):
  kind,length=struct.unpack_from('<BI',raw,at);at+=5
  out[kind]=raw[at:at+length];at+=length
 return out

def busy(region,time,mode,line,effects=0):
 c=core(region,mode,1,time);c.byte(0xf744,1)
 c.word(0xf700,1850);c.word(0xf704,0x72e-line)
 # A resident test callback keeps both bodies visible while running the real
 # entry/exit logic. Actual level objects and a real 32-ring burst remain active.
 code=struct.pack('>HIHI',0x4eb9,address('Sonic_Water'),0x4ef9,address('DisplaySprite'))
 for i,v in enumerate(code):c.byte(0xf5c0+i,v)
 for a,sub in ((P,mode>>1),(Q,1-(mode>>1))):
  long(c,a,0xfffff5c0);c.byte(a+0x2c,sub)
  c.word(a+16,2010+(32 if a==Q else 0));c.word(a+20,0x72e+30)
  c.byte(a+0x2a,2);c.byte(a+5,2)
 c.run(12)
 slots=range(0xd940,0xf500,74)
 if effects:
  emitters=[a for a in slots if (c.word(a)<<16|c.word(a+2))==address('Water_Spawner')]
  assert len(emitters)==2
  for i,a in enumerate(emitters):
   c.word(a+16,1978+i*128);c.word(a+20,0x72e+128);c.word(a+0x30,95);c.byte(a+0x32,2)
  for a in (P,Q):c.byte(a+0x2a,c.byte(a+0x2a)&~64)
 burst=next(a for a in slots if not(c.word(a)<<16|c.word(a+2)))
 blank(c,burst);long(c,burst,address('RingLoss'))
 c.word(burst+16,2010);c.word(burst+20,0x72e+12);c.word(0xfe20,99)
 state=RenderState(c);first=previous=state.sample()[0]
 start=c.word(0xfe04);held=longest=peak=0;seen=set();stalls=[]
 for frame in range(600):
  if effects:
   air=12-2*(frame//100);c.word(0xfe14,air);c.byte(0xf64d,air)
   c.byte(0xf7ce,60-frame%60);c.byte(0xf7cf,60-frame%60)
  c.word(P+0x34,127);c.word(Q+0x34,123);c.run(1)
  current,models=state.sample();seen.update(models);held=held+1 if current==previous else 0
  longest=max(longest,held);previous=current
  if held:
   cs=chunks(state)
   raw=cs[36];mem=bytearray(len(raw));mem[::2]=raw[1::2];mem[1::2]=raw[::2]
   print('BINS',frame,sum(v.bit_count()for v in mem[0x12fb0+19456+1024:0x12fb0+19456+2144]),sorted(models),flush=True)
   stalls.append((frame,held,hex(struct.unpack_from('<I',cs[26],64)[0]),hex(struct.unpack_from('<I',cs[29],64)[0])))
  peak=max(peak,sum((c.word(a)<<16|c.word(a+2))==address('RingLoss') for a in slots))
 result=dict(region=region,time=time,mode=mode,water_screen_line=line,video_frames=600,
  updates=(c.word(0xfe04)-start)&65535,presented=previous-first,max_hold=longest,peak_rings=peak,stalls=stalls)
 if effects:
  art=json.loads((ROOT/'32x/generated/water-art-source.json').read_text())
  result['water_models']=sorted(seen&set(art['splash']+art['surface']+art['spawners']+art['bubbles']+art['outlines']+art['numbers']+[art['air']]))
  assert art['air']in seen and set(art['numbers'])<=seen,('Busy water families missing',result)
 (ROOT/'TEMPfolder/water-busy-diagnostic.json').write_text(json.dumps(result,indent=2))
 assert result['updates']>=598 and result['presented']>=598 and longest<=1 and peak==32,result
 assert c.byte(P+0x2a)&64 and c.byte(Q+0x2a)&64
 actual_line=0x72e-c.word(0xf704)
 assert c.byte(0xf625)==(actual_line-1 if 0<actual_line<224 else 255),(line,actual_line,c.byte(0xf625))
 result['final_water_screen_line']=actual_line
 assert c.byte(0xf64e)==(actual_line<=0)
 # Source RGB555 values and HUD ownership checked directly in actual 32X CRAM.
 palette=struct.unpack('<256H',chunks(state)[38])
 source=struct.unpack('>256H',(ROOT/'32x/generated/ttz-palette.bin').read_bytes())
 plan=json.loads((ROOT/'32x/generated/water-palette-plans.json').read_text())['plans'][time//2]
 assert list(palette)==plan['palette'],'Resident exact-color water plan differs from live CRAM'
 for i in (*range(116,124),*range(240,256)):assert palette[i]==source[i],('HUD palette changed',i)
 c.save_frame(str(ROOT/f'TEMPfolder/mm-water-{region}-time{time}-mode{mode}-line{line}.png'))
 if line==0:
  from test_level_entry import enter_stage
  enter_stage(c,0x500)
  assert c.byte(0xf64c)==0 and c.byte(0xf64e)==0
  restored=struct.unpack('<256H',chunks(state)[38])
  for i in range(96,256):assert restored[i]==source[i],('Dry palette did not restore',i)
  result['dry_transition_verified']=True
 return result

if __name__=='__main__':
 try:
  result=native(sys.argv[2]) if sys.argv[1]=='native' else busy(sys.argv[1],*map(int,sys.argv[2:]))
  result['rom_sha256']=hashlib.sha256(ROM.read_bytes()).hexdigest()
  target=ROOT/('32x/generated/test-mm-water-'+'-'.join(sys.argv[1:])+'.json')
  target.write_text(json.dumps(result,indent=2)+'\n');print('REPORT',json.dumps(result),flush=True)
 except BaseException:traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
 os._exit(0)

