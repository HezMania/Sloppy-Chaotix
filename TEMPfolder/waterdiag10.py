import sys,os,struct,re
from pathlib import Path
root=Path(__file__).resolve().parents[1];sys.path.insert(0,str(root/'tools'))
os.environ.update(ENGINE_TEST_ROM=str(root/'TEMPfolder/water-compositor10.32x'),MM_TEST_ROM=str(root/'TEMPfolder/water-compositor10.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/water-compositor10.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/water-compositor10-sh2.lst'))
from test_mm_32x import *
c=core('auto',1,1,2);state=RenderState(c)
sh=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
labels={n:int(re.search(r'^([0-9A-F]+)[^\n]*\b'+n+':',sh,re.M)[1],16)&0x3ffff for n in ['StageMaskSpace','SSZCacheFirstBytes','SSZCacheCapacity','WaterActive','ObjectWorkerStatus','StageFrame','BGTexture','CTTZResidentSource']}
def sample():
 state.sample();b=state.buffer.raw;at=12;chunks={}
 while at+5<len(b):
  k,l=struct.unpack_from('<BI',b,at);at+=5;chunks[k]=b[at:at+l];at+=l
 raw=chunks[36];ram=bytearray(len(raw));ram[::2]=raw[1::2];ram[1::2]=raw[::2]
 vals={k:hex(struct.unpack_from('>I',ram,a)[0])for k,a in labels.items()}
 a=labels['StageMaskSpace']+19456+2944;vals['watermeta']=ram[a:a+24].hex()
 print(state.sample()[0],vals,'regs26',chunks[26].hex(),'regs29',chunks[29].hex(),flush=True)
sample();c.word(0xf700,1482);c.word(0xf704,512)
for p in (0xd000,0xd4a0):
 c.word(p+16,1642);c.word(p+20,592);c.byte(p+0x2a,2)
 for off in (0x18,0x1a,0x1c):c.word(p+off,0)
for frame in range(260):
 c.word(0xd034,127);c.word(0xd4d4,123);c.run(1)
 if frame%20==0:sample()
