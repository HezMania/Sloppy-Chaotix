"""Actual68000 World selection/clock/ownership contracts against original rules."""
import hashlib,itertools,json,os,struct,subprocess,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup);P=0xD000;Q=P+16*74;O=P+60*74;C=O+74

def scenario(region='auto'):
 path=Path(os.environ['WORLD_TEST_ROM']).resolve();image=path.read_bytes();em.test_rom=lambda:image
 stem=ROOT/f'TEMPfolder/world-native-harness-{region}'
 stem.with_suffix('.asm').write_text(''' org $FFFFA300
 move.w #$2700,sr
wait:
 move.w ($FFFFA3D0).w,d0
 cmp.w ($FFFFA3D2).w,d0
 beq.s wait
 move.w d0,($FFFFA3DA).w
 movem.l ($FFFFA400).w,d0-d7/a0-a6
 jsr (a5)
 movem.l d0-d7/a0-a6,($FFFFA500).w
 move.w sr,($FFFFA53C).w
 move.w ($FFFFA3DA).w,($FFFFA3D2).w
 bra.s wait
''')
 result=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True,text=True);assert result.returncode==0,result.stdout+result.stderr
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 def blank(a):
  for n in range(74):c.byte(a+n,0)
 c.run(720);c.word(0xFF84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);c.word(0xFE10,0x800);c.word(0xFE02,1);c.run(480)
 assert c.byte(0xF600)==12 and c.byte(P+5)==2
 for i,b in enumerate(stem.with_suffix('.bin').read_bytes()):c.byte(0xA300+i,b)
 c.word(0xA3D0,0);c.word(0xA3D2,0);long(P,0xFFFFA300);c.run(2)
 def invoke(label,a0=O,a1=P,d0=0):
  for off in range(0,1024,128):c.word(0xAC00+off,0)
  c.word(0xF590,0)
  regs=[0x11330000+i*0x10101 for i in range(15)];regs[0]=d0;regs[7]=0x13579BDF;regs[8]=0xFFFF0000+a0;regs[9]=0xFFFF0000+a1;regs[13]=address(label)
  for i,v in enumerate(regs):long(0xA400+i*4,v)
  token=(c.word(0xA3D0)+1)&65535;c.word(0xA3D0,token)
  for _ in range(3):
   c.run(1)
   if c.word(0xA3D2)==token:break
  assert c.word(0xA3D2)==token,('Native helper stalled',label)
  out=[ptr(0xA500+i*4)for i in range(15)];assert out[7]==regs[7],('ExecutorD7 clobbered',label)
  return out,c.word(0xA53C)
 tests={};total=0
 for subtype in(8,12,16,36,64,68,80,92,112,128):
  for a in range(P+32*74,0xF500,74):blank(a)
  out,sr=invoke('World_SpawnProgram',d0=subtype)
  child=out[9]&65535;assert sr&4 and child==P+32*74
  expected=struct.unpack_from('>I',image,address('World_Programs')+subtype)[0]
  assert ptr(child)==expected and c.byte(child+0x2c)==subtype
  assert out[10]==0x11330000+10*0x10101,('Child allocator clobbered A2',subtype)
 for a in range(P+32*74,0xF500,74):blank(a);long(a,address('TTZ_Return'))
 before=bytes(c.byte(a)for a in range(P+32*74,0xF500));_,sr=invoke('World_SpawnProgram',d0=8)
 assert not sr&4 and before==bytes(c.byte(a)for a in range(P+32*74,0xF500))
 tests['direct_S3K_child_callbacks_source_subtype_and_pool_exhaustion']=11

 for completed,time,index,oldmask in itertools.product(range(31),(0,2,6),range(5),(0,0x15,0x1f)):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else i+1)
  c.word(0xFFE8,time);c.word(0x9FA4,index);c.byte(0x9FAD,oldmask)
  expected=index
  for _ in range(5):
   expected+=-1 if time==0 else 1
   if expected<0:expected=4
   if expected>=5:expected=0
   if not completed>>expected&1:break
  invoke('World_AdvanceIndex')
  assert c.word(0x9FA4)==c.byte(0xFFCE)==expected,(completed,time,index,expected,c.word(0x9FA4))
  assert c.byte(0x9FAD)==((oldmask|1<<index)&~(1<<expected)),('Original cumulative palette mask',completed,time,index)
  total+=1
 tests['source_direction_skip_completed_and_cumulative_palette_cases']=total
 def source_rng(seed):
  seed=seed or 0x2A6D365A
  mixed=seed*41&0xffffffff
  low=((mixed&65535)+(mixed>>16))&65535
  return((low<<16)|(mixed&65535)),(seed&0xffff0000)|low
 max_tries=0
 for completed,index,seed in itertools.product(range(31),range(5),range(16)):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
  c.word(0xFFE8,4);c.word(0x9FA4,index);c.byte(0x9FAD,0x15);long(0xF636,seed)
  expected=index;expected_seed=seed;tries=0
  while True:
   expected_seed,value=source_rng(expected_seed);expected+=((value>>4)&3)+1
   if expected>=5:expected=0
   tries+=1;assert tries<100000
   if not completed>>expected&1:break
  invoke('World_AdvanceIndex');assert c.word(0x9FA4)==expected and not completed>>expected&1,(completed,index,seed,expected,c.word(0x9FA4))
  assert ptr(0xF636)==expected_seed,('RNG draws changed by arbitrary retry bound or fallback',completed,index,seed,tries)
  assert c.byte(0x9FAD)==((0x15|1<<index)&~(1<<expected))
  max_tries=max(max_tries,tries)
 tests['evening_all31_progress_masks_5_indices_16_seeds_exact_RNG_draws']=31*5*16
 for i in range(5):c.byte(0xFFC8+i,6)
 c.word(0x9FA4,3);c.byte(0x9FAD,0x1f);long(0xF636,0x12345678);invoke('World_AdvanceIndex')
 assert(c.word(0x9FA4),c.byte(0x9FAD),ptr(0xF636))==(3,0x1f,0x12345678)
 tests['zero_eligible_progress_guard_without_rng_draw_or_state_change']=1
 for completed in range(32):
  for i in range(5):c.byte(0xFFC8+i,6 if completed>>i&1 else 1)
  invoke('World_ResetPaletteMask');assert c.byte(0x9FAD)==completed
  out,sr=invoke('World_AllFinished');assert bool(sr&4)==(completed==31)
 tests['completed_initialization_and_all_finished_cases']=32
 for mode in range(4):
  c.word(0xFF84,mode);blank(O);blank(P);blank(Q);c.byte(P+0x1e,19);c.byte(Q+0x1e,15);c.word(P+18,0x1234);c.word(P+22,0xABCD);c.word(Q+18,0x5678);c.word(Q+22,0xEF01)
  c.word(0xF568,0);c.word(0xF56A,0);invoke('World_Capture');assert c.word(0xF568)==O and c.byte(P+0x33)==1
  assert c.word(0xF56A)==(O if mode&1 else 0) and c.byte(Q+0x33)==bool(mode&1)
  invoke('World_HoldPair');assert(c.word(P+16),c.word(P+20),c.word(P+18),c.word(P+22))==(2872,169,0x1234,0xABCD)
  if mode&1:assert(c.word(Q+16),c.word(Q+20),c.word(Q+18),c.word(Q+22))==(2872,173,0x5678,0xEF01)
  invoke('World_Release');assert c.word(0xF568)==c.word(0xF56A)==0 and c.byte(P+0x33)==c.byte(Q+0x33)==0
  c.word(0xF568,C);c.word(0xF56A,C);c.byte(P+0x33,7);c.byte(Q+0x33,9);invoke('World_Release');assert(c.word(0xF568),c.word(0xF56A),c.byte(P+0x33),c.byte(Q+0x33))==(C,C,7,9)
 tests['all_four_modes_capture_release_other_owner_and_fraction_preservation']=4
 for time in(0,2,4,6):
  for i in range(5):c.byte(0xFFC8+i,1)
  c.word(0xFFE8,time);c.word(0x9FA4,0);c.word(0x9FA8,180);c.byte(0x9FA6,20);c.byte(0x9FA7,1)
  for frame in range(180):invoke('World_SlowClock');assert c.word(0x9FA8)==179-frame
  before=c.word(0x9FA4);invoke('World_SlowClock');assert c.word(0x9FA8)==0 and c.word(0x9FA4)==before
 tests['source180_tick_slowdown_durations']=4
 blank(C);long(C,address('World_Obj274'));c.byte(C+0x2c,0x48);blank(O);long(O,address('World_Obj274'));c.byte(O+0x2c,0x40);c.word(O+0x40,C);c.word(O+16,1712);c.word(O+20,16);c.byte(0x9FA2,0)
 phases=[]
 for tick in range(280):invoke('World_ClawTop');phases.append((c.byte(0x9FAA),c.byte(0x9FAB)));assert c.byte(0x9FAC)==1
 expectedA=[]
 for i,d in enumerate((2,5,2,5,2,5,2,5)):expectedA.extend([i]*d)
 assert phases==[(expectedA[t%28],(t//4)%10)for t in range(280)],('Native original cabinet palette phases',phases[:45])
 c.byte(0x9FA2,8);before=(c.word(O+0x30),c.word(O+0x32),c.byte(0x9FAA),c.byte(0x9FAB))
 for _ in range(20):invoke('World_ClawTop')
 assert before==(c.word(O+0x30),c.word(O+0x32),c.byte(0x9FAA),c.byte(0x9FAB)) and c.byte(0x9FAC)==1
 long(C,0);invoke('World_ClawTop');assert not ptr(O) and c.byte(0x9FAC)==0
 tests['actual_child_palette_clock_frames_and_pause_release']=301
 blank(O);long(O,address('World_ClawPanel'));c.byte(O+0x2c,0x3c);c.word(O+16,1600);c.word(O+20,200);c.word(0xF700,1440);c.word(0xF704,0);c.byte(0x9FA2,0)
 panel=[]
 for tick in range(280):invoke('World_ClawPanel');panel.append(c.word(O+0x38))
 expectedPanel=[]
 for phase in range(16):expectedPanel.extend([phase]*(5 if phase&1 else 2))
 assert panel==[expectedPanel[t%56]for t in range(280)]
 c.byte(0x9FA2,8);before=(c.word(O+0x32),c.word(O+0x38))
 for _ in range(20):invoke('World_ClawPanel')
 assert before==(c.word(O+0x32),c.word(O+0x38))
 tests['independent_source_Down_panel_palette_frames_and_pause']=300
 blank(O);long(O,address('World_Announcement'));c.byte(O+0x2c,0x80);flashes=[]
 for tick in range(1,9):
  invoke('World_Announcement')
  if c.word(0xF590):flashes.append(tick)
 assert flashes==[4] and not ptr(O),('Source flash pulse lifetime',flashes,hex(ptr(O)))
 tests['source_impact_flash_single_visible_tick4_and_delete_tick8']=8
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),native_d7_preserved=True,checks=tests,maximum_evening_rng_draws=max_tries)
 (ROOT/f'32x/generated/test-world-native-contracts-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('REPORT '+json.dumps(report),flush=True)
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
