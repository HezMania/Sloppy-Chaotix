"""Actual menu/controller debug opt-in, retries, hub and pause navigation."""
import os,sys,json,hashlib,traceback
from pathlib import Path
import test_sound as em
ROOT=Path(__file__).resolve().parents[1]
def main():
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();rows=[]
 for entry in(sys.argv[1],):
  for enabled in(bool(int(sys.argv[2])),):
   c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720)
   held=len(sys.argv)>3 and sys.argv[3]=='held'
   if held:c.word(0xff84,1)
   def tap(button,settle=2):c.buttons.add(button);c.run(2);c.buttons.clear();c.run(settle)
   if entry=='level':
    for _ in range(3):tap(5)
    assert c.word(0xa820)==3
    tap(3,30);assert c.word(0xa822)==1
    tap(5);assert c.word(0xa820)==1
   c.buttons={3,1}if enabled else{3};c.run(2);c.buttons={1}if held else set();c.run(480);c.buttons.clear()
   assert c.byte(0xf600)==12 and c.byte(0xfffa)==int(enabled) and c.byte(0xffe2)==int(enabled),(entry,enabled,c.byte(0xfffa),c.byte(0xffe2))
   assert not c.word(0xfe08)
   if held:assert c.byte(0xd02c)==0,'Held launch A swapped the starting leader'
   tap(0)
   assert bool(c.word(0xfe08))==enabled,('B debug permission',entry,enabled,c.word(0xfe08))
   if enabled:tap(0);assert not c.word(0xfe08)
   else:
    tap(1);tap(0);assert not c.word(0xfe08),'A during gameplay unlocked debug'
   # The launch permission, rather than whatever is held during loading, persists.
   c.word(0xfe02,1);c.run(480);assert c.byte(0xfffa)==int(enabled)
   tap(3);assert c.word(0xf63a)==1
   tap(1,480);assert c.byte(0xf600)==12 and c.word(0xfe10)==0x800 and not c.word(0xf63a)
   assert c.byte(0xfffa)==int(enabled),'Paused A changed debug permission'
   tap(3);assert c.word(0xf63a)==1
   tap(0,240);assert c.byte(0xf600)==4 and not c.word(0xf63a)
   # A normal menu start explicitly revokes any earlier enabled session.
   tap(3,480);assert c.byte(0xf600)==12 and not c.word(0xfffa) and not c.byte(0xffe2)
   rows.append(dict(entry=entry,held_A=enabled,held_through_loading=held,permission_correct=True,B_toggle_correct=True,retry_preserves_permission=True,pause_A_world_preserves_permission=True,pause_B_title=True,normal_relaunch_clears_permission=True))
   print('PASS',entry,enabled,flush=True)
 report=dict(passed=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest(),cases=rows,performance_not_selected=True)
 suffix='-held'if len(sys.argv)>3 else ''
 (ROOT/f'32x/generated/test-debug-launch-{sys.argv[1]}-{sys.argv[2]}{suffix}.json').write_text(json.dumps(report,indent=2)+'\n')
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
