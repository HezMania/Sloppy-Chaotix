import os,sys,re,struct,json
from pathlib import Path
R=Path.cwd();os.environ.update(ENGINE_TEST_ROM=str(R/'TEMPfolder/spring2-release6.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(R/'TEMPfolder/spring2-release6-sh2.lst'));sys.path.insert(0,str(R/'tools'));import test_spring2_busy as t
text=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text();a=int(re.search(r'^([0-9A-F]+)[^\n]*\bBanks:',text,re.M)[1],16)&0x3ffff;orig=t.RenderState.sample;rows=[]
def sample(self):
 result=orig(self);raw=self.buffer.raw;p=12
 while p+5<len(raw):
  k,n=struct.unpack_from('<BI',raw,p);p+=5
  if k==36:
   d=raw[p:p+n];ram=bytearray(n);ram[::2]=d[1::2];ram[1::2]=d[::2];rows.append({name:ram[int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)&0x3ffff:(int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',text,re.M)[1],16)&0x3ffff)+8].hex()for name in('Command','TailsCommands','PackedFrame')});break
  p+=n
 return result
t.RenderState.sample=sample
try:t.scenario('auto',0,3,'launch')
except AssertionError:pass
(R/'TEMPfolder/spring6-body-packets.json').write_text(json.dumps(rows))
print(rows[:15],flush=True)
os._exit(0)
