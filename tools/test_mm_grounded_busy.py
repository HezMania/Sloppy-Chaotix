"""Independent source support/normal-physics evidence for MM3..5 busy sites."""
import json,os,shutil,sys,traceback
from pathlib import Path
import test_mm_32x as t
ROOT=Path(__file__).resolve().parents[1]
SITES={3:dict(camera=(2472,111),x=2632,y=191,kind=0x220,subtype=5,reference=(2632,216)),4:dict(camera=(3306,1055),x=3466,y=1135,kind=0x220,subtype=21,reference=(3286,1160)),5:dict(camera=(1769,159),x=1929,y=239,kind=0x220,subtype=2,reference=(1929,264))}
def scenario(act,mode=1,time=2,region='auto'):
 assert act in SITES;site=SITES[act];seen=[];oldcore=t.core
 def capture(*a,**kw):
  c=oldcore(*a,**kw);seen.append(c);return c
 t.core=capture
 out=ROOT/f'TEMPfolder/mm-grounded-busy-{region}-act{act}-mode{mode}-time{time}';out.mkdir(exist_ok=True);t.OUT=out;shutil.copyfile(ROOT/'32x/generated/mm-render-source.json',out/'mm-render-source.json')
 try:result=t.busy(region,act-1,mode,False,30,time)
 finally:t.core=oldcore
 c=seen[-1]
 def ptr(a):return c.word(a)<<16|c.word(a+2)
 expected=t.address('MM_Obj220');support=None
 for _ in range(16):
  index=c.byte(0xd041);a=0xd000+74*index
  if c.byte(0xd02a)&8 and index<128 and ptr(a)==expected:
   support=dict(slot=index,callback=hex(ptr(a)),X=c.word(a+16),Y=c.word(a+20),subtype=c.byte(a+0x2c));break
  c.run(1)
 assert support and support['subtype']==site['subtype'],('Not standing on original intended support',act,site,support,c.byte(0xd02a),c.word(0xd010),c.word(0xd014))
 assert ptr(0xd000)==t.address('SonicPlayer') and ptr(0xd4a0)==t.address('TailsFollower')
 assert not c.word(0xfe08) and not c.byte(0xf744) and not c.word(0xf568) and not c.word(0xf56a)
 result.update(source_grounded_site=site,actual_support=support,normal_native_callbacks=True,unfrozen_scenery=True,spawn_histories_seeded=True,rom_path=str(t.ROM.resolve()))
 (ROOT/f'32x/generated/test-mm-grounded-busy-{region}-level{act}-mode{mode}-time{time}.json').write_text(json.dumps(result,indent=2)+'\n');return result
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(int(sys.argv[1]),int(sys.argv[2])if len(sys.argv)>2 else 1,int(sys.argv[3])if len(sys.argv)>3 else 2,sys.argv[4]if len(sys.argv)>4 else'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
