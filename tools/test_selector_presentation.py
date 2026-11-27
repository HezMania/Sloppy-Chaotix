"""Standing camera pan and controller-driven contact with Selector's bumper."""
import os,sys,json,hashlib,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import wait_mapped_title
from boss_combat_entry import enter
ROOT=Path(__file__).resolve().parents[1]

def main(mode):
 image=Path(os.environ['ENGINE_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);wait_mapped_title(c)
 c.buttons={3};c.run(2);c.buttons.clear();c.run(480);c.word(0xff84,mode)
 for a in(0xff86,0xff8e,0xff90,0xff98,0xffd6,0xffe8):c.word(a,2)
 enter(c,0x800,6);camera=[];ys=[]
 def tick():
  c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
  assert c.byte(0xd005)<6,'Unexpected player death'
 for _ in range(1800):tick();camera.append(c.word(0xf704));ys.append(c.word(0xd014))
 assert camera[0]==0 and camera[-1]==112,(min(camera),max(camera))
 assert all(a<=b for a,b in zip(camera,camera[1:])),'Pan reversed'
 assert max(ys)-min(ys)<=1,'Standing player moved vertically'
 c.save_frame(ROOT/f'TEMPfolder/selector-presentation-standing-{mode}.png')
 c.buttons={7};samples=[]
 for _ in range(180):
  tick();vx=c.word(0xd018);vy=c.word(0xd01a)
  samples.append(dict(x=c.word(0xd010),y=c.word(0xd014),vx=vx if vx<32768 else vx-65536,vy=vy if vy<32768 else vy-65536,phase=c.word(c.word(0x9e80)+0x24)))
 c.buttons.clear()
 assert any(s['vx']<=-0x300 for s in samples),('No bumper rebound',samples[-10:])
 c.save_frame(ROOT/f'TEMPfolder/selector-presentation-bounce-{mode}.png')
 report=dict(passed=True,sha256=hashlib.sha256(image).hexdigest(),mode=mode,camera_pan_without_jump=[camera[0],camera[-1]],standing_y=[min(ys),max(ys)],real_right_input=True,no_player_position_or_boss_state_edits=True,minimum_rebound_vx=min(s['vx']for s in samples),samples=samples,performance_not_tested=True)
 (ROOT/f'TEMPfolder/selector-presentation-controls-{mode}.json').write_text(json.dumps(report,indent=2));print(json.dumps({k:v for k,v in report.items()if k!='samples'}),flush=True)

if __name__=='__main__':
 try:main(int(sys.argv[1]));sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
