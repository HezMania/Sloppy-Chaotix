"""AA checkpoints accept different identities in either route direction and retry."""
import hashlib,json,os,re,struct,sys,traceback
from pathlib import Path
import test_sound as em
from import_aa_objects import checkpoint_ids
ROOT=Path(__file__).resolve().parents[1]
def scenario(region='auto'):
 listing=Path(os.environ.get('ENGINE_TEST_LISTING',str(ROOT/'sonic32x.lst'))).read_text()
 def addr(label):
  m=re.search(r'^([0-9A-F]{8})[^\n]*\b'+label+':',listing,re.M);assert m,label
  e=re.match(r'^[0-9A-F]{8}\s+=([0-9A-F]+)',m[0]);return int(e[1] if e else m[1],16)
 em.test_rom=lambda:Path(os.environ.get('AA_TEST_ROM',str(ROOT/'sonic-engine.32x'))).read_bytes()
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 def blank(a):
  for i in range(74):c.byte(a+i,0)
 c.run(720);c.word(0xff84,0);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 c.word(0xfe10,0x400);c.word(0xfe02,1);c.run(480);c.word(0xfe08,0);c.byte(0xfe30,0)
 points={v:k for k,v in checkpoint_ids(1).items()};slot=0xd000+60*74
 for identity in (2,1,2):
  x,y=points[identity];long(0xd000,addr('TTZ_Return'));c.byte(0xf744,1)
  c.word(0xf700,x-160);c.word(0xf704,max(0,y-128))
  c.word(0xd010,x);c.word(0xd014,y);c.byte(0xd005,2);c.byte(0xd02a,0)
  for n in range(32,128):blank(0xd000+n*74)
  c.run(1);blank(slot);long(slot,addr('Lamppost'));c.word(slot+16,x);c.word(slot+20,y);c.byte(slot+0x2c,identity);c.byte(slot+0x47,identity)
  c.run(6)
  assert (c.byte(0xfe30),c.word(0xfe32),c.word(0xfe34))==(identity,x,y),('Checkpoint activation',identity,c.byte(0xfe30),hex(c.word(0xfe32)),hex(c.word(0xfe34)))
  # Keep the same post loaded long enough to exercise its ball child's finish.
  c.run(45);assert c.byte(0xfe30)==identity,'Ball child became a checkpoint'
 # Normal restart must restore the last selected identity and position.
 x,y=points[2];c.word(0xfe02,1);c.run(480)
 assert c.byte(0xfe30)==2 and c.word(0xfe32)==x and c.word(0xfe34)==y
 assert abs(c.word(0xd010)-x)<=32,('Retry did not resume at saved checkpoint',hex(c.word(0xd010)),hex(x))
 # Sample immediately after Lamp_LoadInfo, before player gravity resumes.
 # A fixed slot invokes the real saved-info callback on the stationary player.
 long(0xd000,addr('TTZ_Return'));c.word(0xd010,0);c.word(0xd014,0)
 hook=struct.pack('>HIH',0x4eb9,addr('Lamp_LoadInfo'),0x4e75)
 for i,b in enumerate(hook):c.byte(0xf5c0+i,b)
 blank(slot);long(slot,0xfff5c0);c.run(3)
 assert (c.word(0xd010),c.word(0xd014))==(x,y)
 # Native placement scan must preserve the thirteenth Y bit, not wrap to0.
 for n in range(32,128):blank(0xd000+n*74)
 c.byte(0xf744,1);c.word(0xf700,1050);c.word(0xf704,4000);c.word(0xf76e,0xffff)
 c.word(0xd010,1200);c.word(0xd014,4050);c.run(4)
 springs=[0xd000+n*74 for n in range(32,128) if (c.word(0xd000+n*74)<<16|c.word(0xd000+n*74+2))==addr('BBZSpring') or (c.word(0xd000+n*74)<<16|c.word(0xd000+n*74+2))==addr('AASpring')]
 assert any(c.word(a+20)==4096 for a in springs),('13bit Y placement wrapped',[c.word(a+20) for a in springs])
 report=dict(region=region,rom_sha256=hashlib.sha256(em.test_rom()).hexdigest(),placement_y4096=True,checkpoint_sequence=[2,1,2],backtracking=True,ball_child_preserved=True,retry_identity=True,saved_position_restored=True)
 (ROOT/f'32x/generated/test-aa-checkpoints-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
