import os,sys,struct,re
from pathlib import Path
sys.path.insert(0,'tools')
for k in ['ENGINE_TEST_ROM','MM_TEST_ROM']:os.environ[k]=str(Path('TEMPfolder/knuckles-c.32x').resolve())
os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/knuckles-c.lst').resolve());os.environ['ENGINE_TEST_SH2_LISTING']=str(Path('TEMPfolder/knuckles-c-sh2.lst').resolve())
from test_mm_32x import core
from test_ring_loss import RenderState
c=core('auto',4,1,0);st=RenderState(c);print('sample',st.sample());rr=st.buffer.raw;off=12
listing=Path(os.environ['ENGINE_TEST_SH2_LISTING']).read_text()
while off+5<len(rr):
 k,n=struct.unpack_from('<BI',rr,off);off+=5
 if k in(26,29):print(k,hex(struct.unpack_from('<I',rr,off+64)[0]),rr[off:off+64].hex())
 if k==36:
  data=rr[off:off+n];ram=bytearray(n);ram[::2]=data[1::2];ram[1::2]=data[::2]
  for name in ['PlayerWaterPlans','WaterGlobals','BGTexture','StageFrame']:
   a=int(re.search(r'^([0-9A-F]+)[^\n]*\b'+name+':',listing,re.M)[1],16)&0x3ffff
   print(name,hex(a),ram[a:a+96].hex())
 off+=n
c.run(600);print('later',st.sample())
