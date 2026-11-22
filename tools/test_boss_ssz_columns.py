"""Actual 68000 SSZ column producer versus retail sub_888422/table semantics."""
import hashlib,json,os,struct,sys,traceback
from pathlib import Path
import test_spring2 as f
R=Path(__file__).resolve().parents[1]
def main():
 n=f.Native('auto',executor_address=0xa600);c=n.c
 counters=0x7d40;last=0x7d48;init=0x7d4a
 output=0x9c00;frame=0xfe04
 # Independent original pointer table, decoded from supplied retail ROM.
 from import_chaotix_boss_arenas import ROM
 raw=ROM[0x2bc872:0x2bc872+80]
 pointers=struct.unpack('>20I',raw);rates={0xffffc32e:0,0xffffc332:1,0xffffc336:2,0xffffc33a:3}
 selectors=[rates[p]for p in pointers]
 assert selectors==[3]*6+[0]*4+[2]*6+[1]*4
 c.byte(0xff8d,3);c.byte(0x7d7a,1);c.word(init,0)
 expected=[0]*4;previous=None;cases=0
 for tick,y in ((0,0),(0,0x123),(1,0x123),(1,0xffff),(2,0x200),(65535,0xfff0),(0,1),(0,2),(1,3)):
  c.word(frame,tick);c.word(0xf704,y)
  regs=n.call('CBMD_SSZColumns')
  assert regs==n.last_regs,('GPR preservation',cases)
  if previous!=tick:
   expected=[(v-i-1)&65535 for i,v in enumerate(expected)]
  previous=tick
  words=[y,0]*20
  for i,s in enumerate(selectors):words[i*2+1]=expected[s]
  actual=[c.word(output+i*2)for i in range(40)]
  assert actual==words,('Retail columns',tick,y,actual,words)
  assert [c.word(counters+i*2)for i in range(4)]==expected
  assert c.word(last)==tick and c.word(init)==1
  cases+=1
 report=dict(passed=True,rom_sha256=hashlib.sha256(n.image).hexdigest(),actual_cpu_cases=cases,source_routine='sub_888422',source_pointer_table='unk_9BC872',all80bytes=True,duplicate_update_does_not_tick=True,wrap_verified=True,performance_verified=False)
 (R/'32x/generated/test-boss-ssz-columns.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report),flush=True)
if __name__=='__main__':
 try:main();sys.stdout.flush();os._exit(0)
 except BaseException:traceback.print_exc();sys.stderr.flush();os._exit(1)
