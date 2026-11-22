"""Validate actual loaded SH2 pose-cache extents, including ordinary levels.

Reads runtime headers/control values, not reconstructed compiler budgets. This
catches register-clobbered capacity calculations even when assets round-trip.
"""
import hashlib,json,os,re,struct,sys,subprocess
from pathlib import Path
import test_egg_barrier as t
ROOT=t.ROOT

def main():
 listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
 def label(n):return int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',listing,re.M)[1],16)-0x06000000
 t.em.test_rom=lambda:t.ROM.read_bytes();c=t.em.Core(ROOT/'tools/32x/picodrive_libretro.dll',region='auto');c.run(720);t.press(c,3);c.run(480)
 cases=[]
 for name,encounter,stage in [('ssz',0,0x300),('aa',0,0x400),('mm1',0,0x500),('mm2',0,0x501),('cttz',0,0x600),('egg',1,0x504),('bbz-boss',2,0x204),('ssz-boss',3,0x304),('aa-boss',4,0x404),('cttz-boss',5,0x604),('selector',6,0x800),('kai',7,0x800)]:
  if name!=sys.argv[1]:continue
  c.word(0xff84,1);__import__('test_level_entry').request_stage(c,stage,encounter=encounter);live=0
  for _ in range(1800):
   c.word(t.P+0x34,127);c.word(t.Q+0x34,123);c.run(1);live=live+1 if c.byte(0xf600)==12 and c.byte(t.P+5)==2 else 0
   if live==8:break
  assert live==8,('Entry failed',name,c.byte(0xf600),c.byte(t.P+5))
  for sample in range(8):
   c.run(1);ram=t.swapped(t.state_chunks(c)[36])
   def value(n):return struct.unpack_from('>I',ram,label(n))[0]
   bank=value('ObjectArtBank');assert 2<=bank<=15,(name,bank)
   if encounter:assert bank=={1:9,2:10,3:11,4:12,5:13,6:14,7:15}[encounter],('Wrong resident encounter bank',name,bank)
   used=struct.unpack_from('>I',ram,label('BGTexture')+28)[0]
   art_capacity=72768 if bank==13 else 64576
   first=value('SSZCacheFirstBytes');base=value('SSZCacheFirstBase')&0x1fffffff
   expected_first=15232 if bank in(4,5) else 22016 if bank>=9 else 22528
   pool=16384 if bank>=10 and first==5632 else 0
   if pool:expected_first=5632
   expected_capacity=expected_first+art_capacity-used
   actual_capacity=value('SSZCacheCapacity')
   assert first==expected_first,(name,bank,'first span',first,expected_first)
   assert base==0x06000000+label('StageMaskSpace')+pool,(name,bank,'first base',hex(base),pool)
   assert value('SSZCacheTailOffset')==used,(name,bank,'tail offset',value('SSZCacheTailOffset'),used)
   assert actual_capacity==expected_capacity,(name,bank,'capacity',actual_capacity,expected_capacity,'packedUsed',used)
   assert value('SSZCachedEnd')<=actual_capacity,(name,bank,'allocation exceeds capacity')
   if bank>=9:assert first+pool<=22016,'Boss cache overlaps frame-owned CLUT'
  cases.append(dict(name=name,bank=bank,packed_used=used,first_bytes=first,capacity=actual_capacity,samples=8))
 result=dict(passed=True,rom_sha256=hashlib.sha256(t.ROM.read_bytes()).hexdigest(),cases=cases,scope='Actual runtime SDRAM ownership; no visual/gameplay/NTSC conclusion.')
 (ROOT/'32x/generated/test-runtime-object-cache-ownership.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':
 try:
  if len(sys.argv)>1:main()
  else:
   results=[]
   for name in ('ssz','aa','mm1','mm2','cttz','egg','bbz-boss','ssz-boss','aa-boss','cttz-boss','selector','kai'):
    child=subprocess.run([sys.executable,__file__,name],capture_output=True,text=True)
    assert child.returncode==0,(name,child.stdout,child.stderr)
    proof=json.loads(next(line for line in child.stdout.splitlines() if line.startswith('{')));results.extend(proof['cases'])
   result=dict(passed=True,rom_sha256=proof['rom_sha256'],cases=results,scope=proof['scope'])
   (ROOT/'32x/generated/test-runtime-object-cache-ownership.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
  sys.stdout.flush();os._exit(0)
 except BaseException:__import__('traceback').print_exc();sys.stderr.flush();os._exit(1)
