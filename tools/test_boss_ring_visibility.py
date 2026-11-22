"""Actual68000 boss ring visibility matches ordinary ring collision semantics."""
import hashlib,itertools,json,os,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;o=f.O;cases=0
 for dx,dy,flags in itertools.product((-9,-8,-1,0,319,327,328,1000),(-33,-32,0,223,255,256,1000),(0x44,0xc4)):
  x=(840+dx)&65535;y=(688+dy)&65535
  def actor(enc):
   c.byte(0xff8d,enc);c.byte(o+4,flags);c.word(o+16,x);c.word(o+20,y);c.word(0xf700,840);c.word(0xf704,688)
  actor(0);n.call('Mars_QueueLostRing');expected=c.byte(o+4)
  assert bool(expected&128)==(-8<=dx<328 and -32<=dy<256)
  for enc in range(1,8):
   actor(enc);before_d7=0x11330000+7*0x10101;regs=n.call('EB_QueueLostRing')
   assert c.byte(o+4)==expected,('Visible flag',enc,dx,dy,flags,c.byte(o+4),expected)
   assert c.word(0xf590)==1,('Offscreen pose policy changed',enc,dx,dy)
   assert n.readlong(0xc800)==x<<16|y and c.word(0xc804)==0xdc20
   assert regs[7]==before_d7,'Native actor loop counter changed'
   cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),cases=cases,actual68000=True,ordinary_visibility_exact=True,all_bosses=True,offscreen_poses_retained=True,actor_loop_register_preserved=True,performance_not_established=True)
 (R/'32x/generated/test-boss-ring-visibility.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
