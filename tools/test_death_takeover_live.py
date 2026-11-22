"""Functional live promotion and follower absence until a normal level reload."""
import os,sys,json,hashlib,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address as lookup
from test_level_entry import enter_stage
from mm_busy_fixture import seed_grounded_spawn
ROOT=Path(__file__).resolve().parents[1];address=lru_cache(None)(lookup)
def main(mode,choice):
 rom=Path(os.environ['ENGINE_TEST_ROM']);em.test_rom=lambda:rom.read_bytes();c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll');c.run(720)
 c.word(0xff84,mode);c.byte(0xfff6,choice);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480);enter_stage(c,0x100)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 def put(a,v):c.word(a,v>>16);c.word(a+2,v)
 seed_grounded_spawn(c,256,944);c.run(60);c.word(0xf500,6);c.byte(0xd4d3,0);c.byte(0xd4a5,2)
 before=c.byte(0xd4cc);xy=c.word(0xd4b0),c.word(0xd4b4);lives=c.byte(0xfe12)
 c.byte(0xd005,6);c.byte(0xd01a,0xf9);c.byte(0xd01b,0);c.byte(0xd01d,0)
 c.run(2)
 assert c.byte(0xd005)==2 and c.byte(0xd02c)==before and not ptr(0xd4a0),(mode,choice,c.byte(0xd005),c.byte(0xd02c),before)
 assert abs(c.word(0xd010)-xy[0])<16 and abs(c.word(0xd014)-xy[1])<16,'Survivor teleported'
 assert c.byte(0xfe12)==lives
 c.buttons.add(7);c.run(45);c.buttons.clear()
 assert c.byte(0xd005)<6 and not ptr(0xd4a0),'Fallen character reappeared'
 # Wait longer than the normal AI recovery timer, without benchmarking timing.
 for _ in range(600):c.word(0xd034,127);c.run(1)
 assert not ptr(0xd4a0),'Dead follower respawned'
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(2);assert c.word(0xf63a)==1
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(4);assert not ptr(0xd4a0)
 c.save_frame(str(ROOT/f'TEMPfolder/takeover-{mode}-{choice}.png'))
 c.byte(0xd005,6);c.word(0xd014,c.word(0xf72e)+300);c.word(0xd01a,0);c.run(360)
 assert c.byte(0xfe12)==lives-1 and ptr(0xd4a0)==address('TailsFollower'),'Final death did not restart the team'
 enter_stage(c,0x100);assert ptr(0xd4a0)==address('TailsFollower')and c.byte(0xd4a5)==2
 result=dict(passed=True,mode=mode,choice=choice,survivor_identity=before,promotion_without_teleport=True,fallen_absent_beyond_recovery_delay=True,pause_preserves_absence=True,restart_restores_pair=True,final_death_spends_one_team_life=True,team_life_not_spent_on_takeover=True,performance_not_selected=True,rom_sha256=hashlib.sha256(rom.read_bytes()).hexdigest())
 (ROOT/f'32x/generated/test-death-takeover-live-{mode}-{choice}.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS',result,flush=True)
if __name__=='__main__':
 try:main(int(sys.argv[1]),int(sys.argv[2]));os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
