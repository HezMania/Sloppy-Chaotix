from pathlib import Path
import os,sys,json,struct,ctypes as C
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm22-ring-probe.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-ringcache22.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-ring-probe-sh2.lst'))
import test_mm_32x as t
old=t.core;rows=[]
def core(*a,**kw):
 c=old(*a,**kw);run=c.run;ring=t.address('RingLoss');c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
 def wrapped(n):
  run(n)
  if n!=1 or len(rows)>=64:return
  slots=range(0xd940,0xf500,74)
  if sum((c.word(x)<<16|c.word(x+2))==ring for x in slots)<20:return
  assert c.dll.retro_serialize(buf,size);raw=buf.raw;at=12
  while at+5<size:
   k,z=struct.unpack_from('<BI',raw,at);at+=5
   if not z:break
   if k==36:
    data=raw[at:at+z];ram=bytearray(z);ram[::2]=data[1::2];ram[1::2]=data[::2]
    counts=[list(struct.unpack_from('>4I',ram,0x3f300+i*16))for i in range(8)];rows.append(counts);break
   at+=z
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,int(sys.argv[1])if len(sys.argv)>1 else 2)
except AssertionError:pass
counts=[[rows[-1][i][j]-rows[0][i][j]for j in range(4)]for i in range(8)];print('RING-PROBE',counts,flush=True);(r/'TEMPfolder/mm-ring-fast-eligibility.json').write_text(json.dumps(dict(samples=len(rows),fields=['entries','negativeX','unmasked_eligible','unused'],phase_counts=counts,raw=rows),indent=2));os._exit(0)

