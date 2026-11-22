import os,sys,ctypes as C,struct,re,json,collections,bisect
from pathlib import Path
r=Path.cwd();os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-metacache12.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-metacache12.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-metacache12-sh2.lst'));sys.path.insert(0,'tools');import test_mm_32x as t
labels=sorted((int(a,16),n)for a,n in re.findall(r'^([0-9A-F]+)[^\n]*?\s([A-Za-z_]\w*):',Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text(),re.M));hist={26:collections.Counter(),29:collections.Counter()};frames=[];old=t.core

def core(*args,**kw):
 c=old(*args,**kw);run=c.run;c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);samples=0
 def wrapped(n):
  nonlocal samples
  run(n)
  if n!=1 or samples>=128:return
  ring=t.address('RingLoss');slots=range(0xd940,0xf500,74);count=sum((c.word(a)<<16|c.word(a+2))==ring for a in slots)
  if count<20:return
  samples+=1;assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12;row={'frame':samples,'native':c.word(0xfe04),'rings':count}
  while at+5<size:
   k,z=struct.unpack_from('<BI',raw,at);at+=5
   if not z:break
   if k in(26,29):
    pc=struct.unpack_from('<I',raw,at+64)[0];i=bisect.bisect_right(labels,(pc,'zzzz'))-1;name=labels[i][1]if i>=0 else hex(pc);hist[k][name]+=1;row[str(k)]=[hex(pc),name];row['regs'+str(k)]=list(struct.unpack_from('<16I',raw,at))
   at+=z
  frames.append(row)
 c.run=wrapped;return c

t.core=core
try:t.busy('auto',1,1,False,30,0)
except AssertionError:pass
report={'histograms':{k:v.most_common(20)for k,v in hist.items()},'frames':frames};(r/'TEMPfolder/mm12-act2-gpu-pcs.json').write_text(json.dumps(report,indent=2));print(report['histograms']);os._exit(0)

