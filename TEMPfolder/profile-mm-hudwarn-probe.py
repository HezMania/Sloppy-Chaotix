import os,sys,ctypes as C,struct,re,json,collections,bisect
from pathlib import Path
r=Path.cwd();os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm26-hudwarn-probe.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integration26.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-hudwarn-probe-sh2.lst'));sys.path.insert(0,'tools');import test_mm_32x as t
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
  # Dirty rectangles are recorded as X/Y longwords and packed W/H.
  data=None;scan=12
  while scan+5<size:
   kind,length=struct.unpack_from('<BI',raw,scan);scan+=5
   if not length:break
   if kind==36:
    z=raw[scan:scan+length];data=bytearray(length);data[::2]=z[1::2];data[1::2]=z[::2];break
   scan+=length
  if data is not None:
   addr=lambda name:next(a for a,n in labels if n==name)&0x3ffff
   get=lambda pos:int.from_bytes(data[pos:pos+4],'big')
   row['WarnFastCalls']=get(0x3f308);row['FullHudCalls']=get(0x3f30c);row['PrepareCalls']=get(0x3f300);row['OnlyYCalls']=get(0x3f304);row['HudBanks']=[[get(addr('HudBanks')+b*64+i)for i in(4,8,12,48,52)]for b in range(2)];row['HudCounterMask']=get(addr('HudCounterMask'));row['HudReuse']=get(addr('HudReuse'));row['HudFrame']=[get(addr('HudFrame')+i)for i in(0,8)];row['layout']=get(addr('LevelLayout'));row['clear_mode']=get(addr('AutoClearMode'));row['objectbank']=get(addr('ObjectArtBank'))
   for bank in range(2):
    count=get(addr('ObjectRectCounts')+bank*4);rects=[]
    for i in range(min(count,128)):
     at=addr('ObjectRects')+bank*1536+i*12;x=get(at);y=get(at+4);wh=get(at+8);rects.append((x,y,wh>>16,wh&65535))
    contained=sum(x>=px and y>=py and x+w<=px+pw and y+h<=py+ph for (px,py,pw,ph),(x,y,w,h)in zip(rects,rects[1:]))
    row['rects'+str(bank)]=dict(count=count,adjacent_contained=contained)
  frames.append(row)
 c.run=wrapped;return c

t.core=core
try:t.busy('auto',0,1,False,30,2)
except AssertionError:pass
report={'histograms':{k:v.most_common(20)for k,v in hist.items()},'frames':frames};(r/'TEMPfolder/mm-hudwarn-probe-profile.json').write_text(json.dumps(report,indent=2));print(report['histograms']);os._exit(0)

