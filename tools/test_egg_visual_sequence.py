"""Selected visual checks; no gameplay-hit or performance assertions."""
import hashlib,json,os,sys,traceback
import test_egg_barrier as t

def main():
 c=t.boot(1);t.press(c,3);c.run(480)
 c.byte(0xffcd,0);c.byte(0xf76c,0);c.word(0xfe30,0);c.word(0xff8e,2)
 t.request_stage(c,0x504,encounter=1)
 out=t.ROOT/'32x/generated/egg-correction-visual';out.mkdir(exist_ok=True)
 rows=[];background=[];first_update=None;last_phase=None;phase_start=0;seen=set();actor=t.addr('EggBarrierActor')
 for video in range(10000):
  c.word(t.P+0x34,127);c.word(t.Q+0x34,123);c.run(1);root=c.word(t.WORK)
  if c.byte(0xf600)!=12 or not root or c.word(t.WORK+0x6e)!=8:continue
  update=c.word(0xfe04)
  if first_update is None:first_update=update
  elapsed=(update-first_update)&65535;phase=c.byte(root+0x25)
  if elapsed<=120:background.append((c.word(0xf708),c.word(0xf70c)))
  if phase!=last_phase:phase_start=elapsed
  if phase!=last_phase or elapsed in(1,2,8,30,60,120) or elapsed-phase_start in(4,16,40,80):
   name=f'update-{elapsed:04d}-phase-{phase:02x}.png';c.save_frame(str(out/name));rows.append(dict(update=elapsed,phase=phase,capture=name,bg=list(background[-1])if background else None));last_phase=phase
  seen.add(phase)
  if elapsed>=6000:break
 assert background and len(set(background))==1,('Background moved on entry',sorted(set(background)))
 assert {0x18,0x1c,0x20,0x26,0x28,0x2a,0x2c}<=seen,sorted(seen)
 # A production retry must enter the same room rather than ease in from a
 # stale MM ship offset. This checks camera placement only, not playability.
 t.request_stage(c,0x504,encounter=1);c.run(240);assert(c.word(0xf708),c.word(0xf70c))==background[0]
 c.save_frame(str(out/'retry.png'))
 report=dict(rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),background_seed=list(background[0]),background_stable_on_entry=True,retry_same_background=True,observed_boss_phases=sorted(seen),captures=rows,scope='Visual sequence and background state only; no timing or gameplay-hit checks')
 (out/'report.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items()if k!='captures'}),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
