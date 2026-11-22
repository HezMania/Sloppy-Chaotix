import sys,os,json,hashlib,ctypes as C,struct
from pathlib import Path
from functools import lru_cache
sys.path.insert(0,'tools')
import test_sound as e
from test_32x_sonic import address as lookup
from mm_busy_fixture import seed_grounded_spawn
from test_ring_loss import RenderState
from test_level_entry import enter_stage
r=Path.cwd();rom=r/'TEMPfolder/combi-catcher-wip.32x';e.test_rom=lambda:rom.read_bytes();os.environ['ENGINE_TEST_LISTING']=str(r/'TEMPfolder/combi-catcher-wip.lst');address=lru_cache(None)(lookup)
choice=int(sys.argv[1]);c=e.Core(r/'tools/32x/picodrive_libretro.dll');c.run(720);assert c.word(0xff84)==0
c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);assert not c.word(0xd4a0)
c.word(0xf700,1552);seed_grounded_spawn(c,1712,169);c.run(40)
ptr=lambda a:c.word(a)<<16|c.word(a+2)
root=next(a for a in range(0xd940,0xf500,74)if ptr(a)==address('World_Obj274')and c.byte(a+0x2c)==0x48)
def press(button,frames=1):c.buttons.add(button);c.run(frames);c.buttons.clear();c.run(2)
press(5);c.run(12);assert c.word(root+0x30)==1
# Cancel and re-enter; ensure the owned prize objects disappear.
press(1);c.run(8);assert not c.word(root+0x30)
press(5);c.run(12);assert c.word(root+0x30)==1
for _ in range(choice-1):press(7)
assert c.word(root+0x3a)==choice-1
c.save_frame(str(r/f'TEMPfolder/combi-choice-{choice}.png'))
press(8);states=set()
for i in range(400):
 c.run(1);states.add(c.word(root+0x30))
 if c.byte(0xfff6):break
assert c.byte(0xfff6)==choice and set(range(2,9))<=states,(choice,states)
c.run(360);print('wrapper count',c.byte(0xfff7),c.byte(0xa3f1),flush=True);print('persist',c.byte(0xfff6),c.word(0xff84),'routine',c.byte(0xd005),c.byte(0xd4a5),'position',c.word(0xd010),c.word(0xd014),'callbacks',hex(ptr(0xd000)),hex(ptr(0xd4a0)),flush=True);assert ptr(0xd4a0)==address('TailsFollower') and c.byte(0xd4a5)==2
assert c.byte(0xfff7)==0
expected=(1,0)if choice==2 else(0,1)
assert (c.byte(0xd02c),c.byte(0xd4cc))==expected,(choice,c.byte(0xd02c),c.byte(0xd4cc))
c.save_frame(str(r/f'TEMPfolder/combi-delivered-{choice}.png'))
print('delivery',choice,'mode',c.word(0xff84),'tags',expected,flush=True)
# Check leader control, A swapping, and retained identity through a standard stage load.
c.word(0xf500,6);c.word(0xd4b0,1744);c.word(0xd4b4,169);c.word(0xd4d4,0)
press(1);assert c.byte(0xd02c)==expected[1],('swap',choice,c.byte(0xd02c),c.word(0xf500))
press(1);assert c.byte(0xd02c)==expected[0]
enter_stage(c,0x100);assert c.byte(0xfff6)==choice
assert (c.byte(0xd02c),c.byte(0xd4cc))==expected,('transition tags',choice,c.byte(0xd02c),c.byte(0xd4cc))
c.save_frame(str(r/f'TEMPfolder/combi-ghz-{choice}.png'))
state=RenderState(c);first=prev=state.sample()[0];native=c.word(0xfe04);hold=longest=0
for i in range(600):
 c.word(0xd034,127);c.word(0xd4d4,123)
 c.buttons={7}if i%180<90 else{6};c.run(1);now=state.sample()[0];hold=hold+1 if now==prev else 0;longest=max(longest,hold);prev=now
c.buttons.clear();updates=(c.word(0xfe04)-native)&65535;presented=prev-first
if presented<598:
 raw=state.buffer.raw;off=12
 while off+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,off);off+=5
  if k in(26,29):print('SH2',k,hex(struct.unpack_from('<I',raw,off+64)[0]),'regs',struct.unpack_from('<16I',raw,off),flush=True)
  if k==36:
   ram=bytearray(n);ram[::2]=raw[off+1:off+n:2];ram[1::2]=raw[off:off+n:2]
   print('code',ram[0x3b67c:0x3b69c].hex(),'ROM',rom.read_bytes()[0xdb67c:0xdb69c].hex(),flush=True)
   for name in('PlayerBankDirty','PresentedFrames','TailsFrames','TailsCacheOffsets','TailsCacheIDs','TailsPixels','SonicPixels','SonicFrames','SonicCacheOffsets','DrawWork','Command','TailsCommands','DrawTarget','TailFrameIDs'):
    import re
    a=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',(r/'32x/generated/sh2.lst').read_text(),re.M)[1],16)&0x3ffff
    print(name,ram[a:a+32].hex(),flush=True)
  off+=n
 assert False,(choice,updates,presented,longest)
assert updates>=598 and presented>=598 and longest<=1,(choice,updates,presented,longest)
report=dict(choice=choice,default_solo=True,cancel_reentry=True,delivery_states=sorted(states),partner_tags=expected,leader_swap=True,stage_transition=True,updates=updates,presented=presented,longest_hold=longest,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest())
(r/f'32x/generated/test-combi-{choice}.json').write_text(json.dumps(report,indent=2));print('PASS',report,flush=True);os._exit(0)
