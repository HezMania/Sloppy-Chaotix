from pathlib import Path
import os,sys,json,struct,ctypes as C,collections
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm26-two-mirror-probe.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-integration26.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-two-mirror-probe-sh2.lst'))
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
    counts=list(struct.unpack_from('>3I',ram,0x3f300));log=[list(struct.unpack_from('>2I',ram,0x3f340+i*8))for i in range(64)]
    previous=rows[-1]['counts'][1]if rows else counts[1];events=[log[i&63]for i in range(previous,counts[1])];rows.append(dict(counts=counts,events=events));break
   at+=z
 c.run=wrapped;return c
t.core=core
try:t.busy('auto',0,1,False,30,int(sys.argv[1])if len(sys.argv)>1 else 2)
except AssertionError:pass
calls,misses,pixels=[rows[-1]['counts'][i]-rows[0]['counts'][i]for i in range(3)];events=[e for row in rows for e in row['events']];areas=collections.Counter(e[1]for e in events);sources=collections.Counter((hex(e[0]),e[1])for e in events);report=dict(samples=len(rows),calls=calls,misses=misses,cache_hits=calls-misses,decoded_pixels=pixels,miss_areas=dict(areas),miss_sources=[dict(source=p,area=a,count=n)for(p,a),n in sources.items()],raw=rows);print('MIRROR-PROBE',json.dumps({k:v for k,v in report.items()if k!='raw'}),flush=True);(r/'TEMPfolder/mm-two-mirror-cache-profile.json').write_text(json.dumps(report,indent=2));os._exit(0)
