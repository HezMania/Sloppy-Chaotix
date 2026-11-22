import os,sys,ctypes as C,struct,json,hashlib
from pathlib import Path
sys.path.insert(0,'tools');import test_aa_32x as t
root=Path.cwd();t.ROM=Path(os.environ['CRAM_TEST_ROM']);c=t.core(sys.argv[1],1);c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size)
def cram():
 assert c.dll.retro_serialize(buf,size);p=12
 while p+5<size:
  kind,n=struct.unpack_from('<BI',buf.raw,p);p+=5
  if kind==5:return buf.raw[p:p+n]
  p+=n
 raise AssertionError('No native CRAM')
report=[]
for act in range(1):
 for ordinal in range(1):
  c.word(0xfe30,0);c.word(0xfe10,0x400+act);c.word(0xff98,ordinal*2);c.word(0xfe02,1);c.run(480);assert c.byte(0xf600)==12
  c.byte(0xf744,1)
  for p in range(0xd000,0xf500,74):t.long(c,p,t.address('TTZ_Return'))
  c.byte(0xf56c,c.byte(0xf56c)|1);start=c.word(0xfe04)
  for frame in range(40):
   if frame in(24,48):c.word(0xff98,(c.word(0xff98)+1)&7)
   c.run(1);values=cram()+bytes(c.byte(0xfb00+i) for i in range(128))
   report.append([act,ordinal,frame,(c.word(0xfe04)-start)&65535,values.hex(),c.byte(0xffa7),c.byte(0xffa6)])
Path(os.environ['CRAM_TEST_OUTPUT']).write_text(json.dumps(report));print('PASS',len(report),flush=True);os._exit(0)
