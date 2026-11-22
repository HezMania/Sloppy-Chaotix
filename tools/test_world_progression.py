"""Execute hub visit transactions and actual stage loading in the native CPU."""
import functools,hashlib,json,os,struct,subprocess,sys,traceback
from pathlib import Path
import test_sound as em
from test_32x_sonic import address as lookup
ROOT=Path(__file__).resolve().parents[1];address=functools.lru_cache(None)(lookup)

def scenario(region):
 image=Path(os.environ['WORLD_TEST_ROM']).read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 code=f''' org $FFFFA300
 movem.l d0-d7/a0-a6,-(sp)
 move.w ($FFFFA382).w,d0
 movea.l ($FFFFA384).w,a1
 jsr (a1)
 move.w d0,($FFFFA388).w
 move.w ($FFFFFE02).w,($FFFFA38A).w
 clr.w ($FFFFFE02).w
 movem.l (sp)+,d0-d7/a0-a6
 move.l #${address('TTZ_Return'):X},(a0)
 move.b #1,($FFFFA380).w
 rts
'''
 stem=f'TEMPfolder/world-progression-probe-{os.getpid()}'
 (ROOT/(stem+'.asm')).write_text(code)
 p=subprocess.run([str(ROOT/'asm68k.exe'),'/p','/o','ae-',stem+'.asm,'+stem+'.bin'],cwd=ROOT,capture_output=True)
 assert p.returncode==0,p.stdout
 payload=(ROOT/(stem+'.bin')).read_bytes();assert len(payload)<128
 c.run(720);assert c.word(0xff84)==0
 c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 def call(label,arg=0):
  # Runtime RAM trampoline only; the cartridge and callee remain unchanged.
  for i,b in enumerate(payload):c.byte(0xa300+i,b)
  c.byte(0xa380,0);c.word(0xa382,arg);long(0xa384,address(label))
  obj=0xd000+30*74 # Keep the probe in the always-executed system slots, including frozen/death frames.
  for i in range(74):c.byte(obj+i,0)
  c.word(obj+16,2976);long(obj,0xffffa300)
  c.run(1);assert c.byte(0xa380),label
  return c.word(0xa388),c.word(0xa38a)
 def enter(zone):
  c.word(0xfe30,0);c.word(0xfe10,zone);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.word(0xfe10)==zone and c.byte(0xd005)==2,('entry',hex(zone))
 def commit():
  c.word(0xfe02,1);c.run(480)
 zones=[2,3,4,6,5];times=[0xff86,0xff90,0xff98,0xffd6,0xff8e];rows=[]
 for chosen,z in enumerate(zones):
  for act in range(5):
   enter(0x800)
   for i in range(5):c.byte(0xffc8+i,1)
   c.byte(0xffc8+chosen,act+1);c.word(0xffe8,(act%4)*2)
   c.byte(0xfe30,7) # A destination must not inherit an old checkpoint.
   _,restart=call('World_RequestAttraction',chosen)
   assert restart==1 and c.word(0xfe10)==0x800,'mid-frame zone mutation'
   assert c.word(0xff00)==z*256+act and c.byte(0xffcd)==1
   assert c.word(times[chosen])==(act%4)*2 and c.byte(0xfe30)==0
   commit();assert c.word(0xfe10)==z*256+act and c.word(0xff00)==0
   assert c.byte(0xffcd)==1 and c.byte(0xffce)==chosen
   previous_time=c.word(0xffe8)
   # Same hook used by the real result card; preserve the restart until the
   # next game loop so the transaction can be inspected before it commits.
   result,restart=call('World_OnLevelClear')
   assert result==restart==1 and c.word(0xfe10)==z*256+act
   assert c.byte(0xffc8+chosen)==act+2 and c.word(0xff00)==0x800
   assert c.word(0xffe8)==(previous_time+2)&6
   commit();assert c.word(0xfe10)==0x800 and c.byte(0xffcd)==0
   assert c.word(0xf700)<384,'Return immediately re-entered roulette'
   rows.append(dict(attraction=chosen,zone=z,act=act+1,returned=True))
 # Direct level select and stale mismatched visit state cannot advance a set.
 enter(0x200);c.byte(0xffcd,0)
 before=bytes(c.byte(0xffc8+i)for i in range(5));result,restart=call('World_OnLevelClear')
 assert result==restart==0 and before==bytes(c.byte(0xffc8+i)for i in range(5))
 c.byte(0xffcd,1);c.byte(0xffce,4);result,restart=call('World_OnLevelClear')
 assert result==restart==0
 # No absent final stage: the last successful attraction reopens replay.
 enter(0x604)
 for i in range(5):c.byte(0xffc8+i,6)
 c.byte(0xffcb,5);c.byte(0xffce,3);c.byte(0xffcd,1)
 result,restart=call('World_OnLevelClear');assert result==restart==1
 assert bytes(c.byte(0xffc8+i)for i in range(5))==bytes([1]*5)
 commit();assert c.word(0xfe10)==0x800
 report=dict(status='PASS',region=region,rom_sha256=hashlib.sha256(image).hexdigest(),destinations=rows,deferred_zone_commit=True,checkpoint_isolation=True,source_start_return=True,direct_selection_isolated=True,completed_set_replay=True,default_sonic_alone=True)
 (ROOT/f'32x/generated/test-world-progression-{region}.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',region,len(rows),'actual round trips')
if __name__=='__main__':
 try:scenario(sys.argv[1]if len(sys.argv)>1 else'auto');os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
