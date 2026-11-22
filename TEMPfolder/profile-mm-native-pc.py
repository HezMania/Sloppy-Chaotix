import sys,os,re,json,struct,ctypes as C
from pathlib import Path
root=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(root/'TEMPfolder/mm-integrated6.32x'),ENGINE_TEST_LISTING=str(root/'TEMPfolder/mm-integrated6.lst'),ENGINE_TEST_SH2_LISTING=str(root/'TEMPfolder/mm-integrated6-sh2.lst'))
import test_mm_32x as t
labels=[]
for line in t.LIST.read_text().splitlines():
 m=re.match(r'^([0-9A-F]{8})[^;]*?\b([A-Za-z_]\w*):',line)
 if m and not re.search(r'\bequ\b',line,re.I):labels.append((int(m[1],16),m[2]))
labels.sort()
for act,time in ((0,2),(4,2),(4,4)):
 c=t.core('auto',1,act,time);cx,cy=((1904,1347),(1482,512),(2471,512),(3008,961),(3586,1023))[act];c.byte(0xf744,0);c.word(0xf700,cx);c.word(0xf704,cy)
 for a in(0xd000,0xd4a0):
  c.word(a+16,cx+160);c.word(a+20,cy+80);c.byte(a+0x2a,2)
  for off in(0x18,0x1a,0x1c):c.word(a+off,0)
  c.word(a+0x34,120)
 for n in range(30):c.word(0xd034,120);c.word(0xd4d4,120);c.run(1)
 ptr=lambda a:c.word(a)<<16|c.word(a+2)
 a=next(a for a in range(0xd940,0xf500,74)if not ptr(a));t.blank(c,a);t.long(c,a,t.address('RingLoss'));c.word(a+16,c.word(0xd010));c.word(a+20,c.word(0xd014)-24);c.word(0xfe20,99)
 c.dll.retro_serialize_size.restype=C.c_size_t;size=c.dll.retro_serialize_size();buf=C.create_string_buffer(size);last=c.word(0xfe04);rows=[]
 for frame in range(64):
  c.word(0xd034,120);c.word(0xd4d4,120);c.run(1);assert c.dll.retro_serialize(buf,size);pc=struct.unpack_from('<I',buf.raw,81)[0];label=max((a for a in labels if a[0]<=pc),default=(0,'NONE'));now=c.word(0xfe04);rows.append(dict(frame=frame,update=now!=last,PC=hex(pc),label=label[1],offset=pc-label[0]));last=now
 print('PROFILE',act+1,time,json.dumps([r for r in rows if not r['update']]),flush=True)
 Path(f'TEMPfolder/mm-native-pc-act{act+1}-time{time}.json').write_text(json.dumps(rows,indent=2)+'\n')
