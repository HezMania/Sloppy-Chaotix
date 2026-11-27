"""Unsaved native cold ownership and actual Debug Mode transition exercise.

This checks lifecycle ownership/progress, not strict NTSC speed or pixel equality.
"""
import hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_level_entry import request_stage
R=Path(__file__).resolve().parents[1]
STAGES={1:0x504,2:0x204,3:0x304,4:0x404,5:0x604,6:0x800,7:0x800}

def main(enc=3):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();base_sha=hashlib.sha256(image).hexdigest();probe=os.environ.get('BOSS_FIFO_POLICY_PROBE')=='1';hook=None
 if probe:
  from test_32x_sonic import address,rom_bytes,pack_rom
  at=address('BPN_FifoBegin');assert rom_bytes(image,at,6)==bytes.fromhex('23CAFFFF7BDC')
  stem=R/f'TEMPfolder/fifo-policy-{os.getpid()}'
  stem.with_suffix('.asm').write_text(f' org $FFFF7C00\n addq.l #1,($FFFF7C20).l\n move.l a2,($FFFF7BDC).l\n jmp (${at+6:X}).l\n')
  r=subprocess.run([str(R/'asm68k.exe'),'/p','/o','ae-',str(stem.with_suffix('.asm'))+','+str(stem.with_suffix('.bin'))],capture_output=True);assert not r.returncode,r.stdout+r.stderr
  hook=stem.with_suffix('.bin').read_bytes();image=bytearray(image);pack_rom('>HI',image,at,0x4ef9,0xffff7c00)
  struct.pack_into('>H',image,0x18e,sum(struct.unpack('>'+str((len(image)-512)//2)+'H',image[512:]))&65535);image=bytes(image)
 em.test_rom=lambda:image
 c=em.Core(R/'tools/32x/picodrive_libretro.dll',region='auto')
 c.run(720);__import__('test_32x_sonic').wait_mapped_title(c);c.word(0xff84,1);c.buttons={3,1};c.run(2);c.buttons.clear();c.run(480)
 assert c.byte(0xfffa)==1,'Held A debug permission'
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 def long(a):return c.word(a)<<16|c.word(a+2)
 observed_phases=set();blocked_checks=0
 def run(frames):
  nonlocal blocked_checks
  for _ in range(frames):
   phase=c.byte(0xf5af);native=c.word(0xfe04);owner=c.word(0xf5aa)
   c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
   observed_phases.add(c.byte(0xf5af))
   if phase and owner!=0x4250 and c.byte(0xf5af):
    assert c.word(0xfe04)==native,'Cold handoff advanced simulation without ownership'
    blocked_checks+=1
 def wait(predicate,limit=1800):
  for i in range(limit):
   run(1)
   if predicate():return i+1
  raise AssertionError(('Lifecycle timeout',dict(owner=c.word(0xf5aa),phase=c.byte(0xf5af),mode=c.word(0x7b82),fault=c.word(0x7bac),debug=c.word(0xfe08),hub_effects8=c.word(0xf568),permission=c.byte(0xfffa),routine=c.byte(0xd005),control=c.byte(0xd033),held=c.byte(0xf604),pressed=c.byte(0xf605))))
 c.word(0xf5ac,2)
 request_stage(c,STAGES[enc],encounter=enc)
 entry=wait(lambda:c.word(0xf5aa)==0x4250 and long(0x7bb4)>=20)
 assert c.byte(0xff8d)==enc and c.word(0xf5ac)==0 and not c.byte(0xf5af)
 assert not c.word(0x7bac)
 if probe:
  # The transition owns/clears all low terrain RAM. Install only after entry.
  for i,b in enumerate(hook):c.byte(0x7c00+i,b)
  c.word(0x7c20,0);c.word(0x7c22,0)
 if probe or os.environ.get('BOSS_PIPELINE_FIFO')=='1':c.word(0x7bda,1)
 if os.environ.get('BOSS_MAIN_CAPTURE')=='1':
  assert 1<=enc<=7;c.byte(0x7d79,1)
  for _ in range(60):c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 epochs=[c.word(0x7b84)]; rounds=[]
 for repeat in range(3):
  if os.environ.get('BOSS_INPUT_TRACE'):
   print('PRE_B',repeat,c.word(0xfe04),c.word(0xf568),c.word(0xfe08),c.byte(0xf605),flush=True)
  c.buttons.add(0)
  for video in range(2):
   run(1)
   if os.environ.get('BOSS_INPUT_TRACE'):print('B',video,c.word(0xfe04),c.word(0xf568),c.word(0xfe08),c.byte(0xf604),c.byte(0xf605),flush=True)
  c.buttons.clear()
  entered=wait(lambda:bool(c.word(0xfe08)),240)
  assert c.word(0xf5aa)==0 and c.word(0x7b82)==0 and long(0x7b92)==0,'Debug exposed an armed frame'
  assert c.byte(0xf5ae)==1
  run(10);c.buttons.add(8);run(2);c.buttons.clear();run(8)
  c.buttons.add(0);run(2);c.buttons.clear()
  resumed=wait(lambda:not c.word(0xfe08) and c.word(0xf5aa)==0x4250 and long(0x7bb4)>=20,600)
  assert c.word(0x7b84)!=epochs[-1] and not c.byte(0xf5ae) and not c.byte(0xf5af)
  assert not c.word(0x7bac)
  if os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1':
   assert c.word(0x7bda)==1 and c.byte(0x7d79)==1,('Preview defaults not restored after Debug Mode',repeat)
  epochs.append(c.word(0x7b84));rounds.append(dict(debug_entry_frames=entered,resume_frames=resumed))
 calls=long(0x7c20) if probe else None
 if probe:
  egg_control=os.environ.get('BOSS_EGG_FIFO_CONTROL')=='1' or os.environ.get('BOSS_EGG_FIFO_SUPPORTED')=='1'
  assert (calls==0 if enc==1 and not egg_control else calls>0),('FIFO encounter policy',enc,calls,egg_control)
 report=dict(passed=True,base_rom_sha256=base_sha,diagnostic_fifo_policy_probe=probe,fifo_entry_calls=calls,rom_sha256=hashlib.sha256(image).hexdigest(),encounter=enc,cold_entry_frames=entry,debug_rounds=rounds,epochs=epochs,observed_cold_phases=sorted(observed_phases),blocked_update_checks=blocked_checks,no_state_save_load=True,main_capture=os.environ.get('BOSS_MAIN_CAPTURE')=='1',automatic_preview_defaults=os.environ.get('BOSS_MENU_EXPECT_OWNED')=='1',final_fifo=c.word(0x7bda),final_main_capture=c.byte(0x7d79),strict_speed_not_established=True,physical_MD_FS_pixel_equivalence_not_established=True)
 (R/f'32x/generated/test-boss-pipeline-cold-debug-{enc}{"-fifo-guard"if probe else""}.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main(*(int(a)for a in sys.argv[1:]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)

