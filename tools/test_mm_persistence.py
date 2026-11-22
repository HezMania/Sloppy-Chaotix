"""Real placement bootstrap retains all MM persistent hulls across camera cells."""
import hashlib,json,os,sys,traceback
from pathlib import Path
from functools import lru_cache
import test_sound as em
from test_32x_sonic import address
address=lru_cache(None)(address)
ROOT=Path(__file__).resolve().parents[1];P=0xd000

def scenario(region='auto'):
 path=Path(os.environ.get('MM_TEST_ROM',str(ROOT/'sonic-engine.32x'))).resolve();image=path.read_bytes();em.test_rom=lambda:image
 c=em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region=region)
 def pointer(a):return c.word(a)<<16|c.word(a+2)
 def long(a,v):c.word(a,v>>16);c.word(a+2,v)
 c.run(720);c.word(0xff84,1);c.buttons.add(3);c.run(2);c.buttons.clear();c.run(480)
 rows=[]
 for act,expected in enumerate((5,3,3,6,9),1):
  c.word(0xff84,1 if act&1 else 3);c.word(0xfe10,0x500+act-1);c.byte(0xfe30,0);c.word(0xfe02,1);c.run(480)
  assert c.byte(0xf600)==12 and c.byte(P+5)==2
  def hulls():return [a for a in range(P+32*74,P+128*74,74) if pointer(a)==address('MM_Obj254')]
  initial=hulls();assert len(initial)==expected,('initial hull count',act,len(initial),expected)
  identities=[c.byte(a+0x47) for a in initial];assert len(set(identities))==expected and all(identities)
  for a in(P,P+16*74):long(a,address('TTZ_Return'))
  for x,y in((0,0),(1800,800),(3500,1600),(0,0)):
   c.word(0xf700,x);c.word(0xf704,y);c.byte(0xf744,1);c.run(3)
   assert hulls()==initial,('Persistent hull deleted or duplicated',act,x,y,len(hulls()))
  rows.append(dict(act=act,hulls=expected,placement_ids=identities));print('Checked persistent hulls',act,expected,flush=True)
 assert path.read_bytes()==image
 report=dict(region=region,rom_path=str(path),rom_sha256=hashlib.sha256(image).hexdigest(),acts=rows)
 (ROOT/f'32x/generated/test-mm-persistence-{region}.json').write_text(json.dumps(report,indent=2)+'\n');return report
if __name__=='__main__':
 try:print('REPORT '+json.dumps(scenario(sys.argv[1] if len(sys.argv)>1 else 'auto')),flush=True);os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
