import os,sys
from pathlib import Path
sys.path.insert(0,'tools')
for k in ['ENGINE_TEST_ROM','MM_TEST_ROM']:os.environ[k]=str(Path('TEMPfolder/knuckles-c.32x').resolve())
os.environ['ENGINE_TEST_LISTING']=str(Path('TEMPfolder/knuckles-c.lst').resolve());os.environ['ENGINE_TEST_SH2_LISTING']=str(Path('TEMPfolder/knuckles-c-sh2.lst').resolve())
s=Path('tools/test_water_pixels.py').read_text().replace("assert checked>200 and min(counts)>30,(region,time,mode,checked,counts)","c.save_frame(str(ROOT/'TEMPfolder/knux-water-debug.png'));from test_ring_loss import RenderState;st=RenderState(c);print('present',st.sample());rr=st.buffer.raw;off=12
 while off+5<len(rr):
  k,n=struct.unpack_from('<BI',rr,off);off+=5
  if k in(26,29):print(k,hex(struct.unpack_from('<I',rr,off+64)[0]),rr[off:off+64].hex())
  off+=n
 print('counts',checked,counts);print('flags',hex(c.word(0xf586)),hex(c.word(0xd00a)),c.byte(0xd022),c.byte(0xd004))")
exec(s.split("if __name__")[0]);print(scenario('auto',0,4))
