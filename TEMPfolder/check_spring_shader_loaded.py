import os,sys,re,struct,json
from pathlib import Path
R=Path.cwd();os.environ.update(ENGINE_TEST_ROM=str(R/'TEMPfolder/spring-gpu-diag/DrawSonic.32x'),ENGINE_TEST_LISTING=str(R/'TEMPfolder/spring2-release6.lst'),ENGINE_TEST_SH2_LISTING=str(R/'TEMPfolder/spring2-release6-sh2.lst'));sys.path.insert(0,str(R/'tools'));import test_spring2_busy as t
original=t.RenderState.sample;done=False;pc=int(re.search(r'^([0-9A-F]+)[^\n]*\bDrawSonic:',(R/'TEMPfolder/spring2-release6-sh2.lst').read_text(),re.M)[1],16)&0x3ffff

def sample(self):
 global done
 r=original(self)
 if not done:
  done=True;raw=self.buffer.raw;p=12
  while p+5<len(raw):
   k,n=struct.unpack_from('<BI',raw,p);p+=5
   if k==36:
    d=raw[p:p+n];print('CODE',hex(pc),bytes((d[pc+1],d[pc],d[pc+3],d[pc+2])).hex(),flush=True);break
   p+=n
 return r
t.RenderState.sample=sample
try:t.scenario('auto',0,3,'launch')
except AssertionError as e:print(str(e),flush=True)
os._exit(0)
