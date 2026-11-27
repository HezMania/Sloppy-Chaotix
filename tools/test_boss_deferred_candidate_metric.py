"""Actual68000 MM builder normal-list vs deferred host-metric parity."""
import hashlib,itertools,json,os,random,sys,traceback
from pathlib import Path
import test_spring2 as f
from boss_candidate_metric import ring_candidates
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c;ring=f.address('RingLoss');slots=list(range(0xd940,0xf500,74));rng=random.Random(0xFFFF47);cases=0
 for height0,height1,anchor in itertools.product((14,19,28),(14,19),(0,127,256,65520)):
  c.byte(0xff8d,1);c.byte(0xfe10,5);c.word(0xd010,anchor);c.word(0xd014,320);c.word(0xd4b0,(anchor+32)&65535);c.word(0xd4b4,336);c.byte(0xd01e,height0);c.byte(0xd4be,height1);c.byte(0x9ffa,0)
  for i,a in enumerate(slots):
   n.blank(a);n.long(a,ring);c.byte(a+4,128 if i%7 else 0);c.byte(a+0x28,0x47)
   x=(anchor+(-48,-47,-46,-45,0,45,46,47,48,128)[i%10])&65535;y=(320+(-100,-67,-66,-57,-56,-52,0,52,56,57,66,67,100)[i%13])&65535;c.word(a+16,x);c.word(a+20,y)
  c.word(0xd034,0);c.word(0xd4d4,0);n.call('MM_BuildCollisionCandidates')
  expected=[ring_candidates(c,base,i,ring,slots,1)['coarse']for i,base in enumerate((0xa000,0xa100))]
  c.word(0xd034,127);c.word(0xd4d4,123);n.call('MM_BuildCollisionCandidates');assert c.word(0xa000)==c.word(0xa100)==65535
  for i,base in enumerate((0xa000,0xa100)):
   result=ring_candidates(c,base,i,ring,slots,1);assert result['deferred'] and result['coarse']==expected[i] and result['fullscan_visible']==sum(i%7!=0 for i in range(96)),('Metric parity',height0,height1,anchor,i,result,expected)
   cases+=1
 # A documented sentinel remains valid after a timer changes, because response
 # uses exact fallback or the protected inert return rather than stale timing.
 c.word(0xd034,0);c.word(0xd4d4,0);ring_candidates(c,0xa000,0,ring,slots,1)
 rejected=0
 for enc,zone,valid in((2,5,1),(1,4,1),(1,5,0)):
  c.byte(0xff8d,enc);c.byte(0xfe10,zone);c.byte(0x9ffa,valid)
  try:ring_candidates(c,0xa000,0,ring,slots,enc)
  except AssertionError:rejected+=1
  else:raise AssertionError('Invalid deferred context accepted')
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_MM_builder_normal_vs_deferred_role_cases=cases,negative_context_cases=rejected,heights14_19_28=True,anchor_wrap_and_width_height_edges=True,current_timer_change_allowed=True,workload_and_thresholds_unchanged=True,host_metric_only=True,performance_not_established=True)
 (R/'32x/generated/test-boss-deferred-candidate-metric.json').write_text(json.dumps(report,indent=2));print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
