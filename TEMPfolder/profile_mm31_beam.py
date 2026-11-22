from pathlib import Path
import os,sys,struct,subprocess,concurrent.futures,re
r=Path.cwd();sys.path.insert(0,'tools');os.environ.update(MM_TEST_ROM=str(r/'TEMPfolder/mm-unroll31.32x'),ENGINE_TEST_LISTING=str(r/'TEMPfolder/mm-unroll31.lst'),ENGINE_TEST_SH2_LISTING=str(r/'TEMPfolder/mm-unroll31-sh2.lst'));import test_mm_32x as t
raw=t.ROM.read_bytes();at=raw.index(bytes.fromhex('0c3900dc00c00008'),t.address('Mars_WaitQueued'),t.address('Mars_WaitQueued')+80)+2
caps=[0x80,0xa0,0xb0,0xc0,0xd0,0xd4,0xd8,0xe0,0xe4]
for cap in caps:
 b=bytearray(raw);struct.pack_into('>H',b,at,cap);struct.pack_into('>H',b,0x18e,sum(struct.unpack('>'+str((len(b)-512)//2)+'H',b[512:]))&65535);Path(f'TEMPfolder/mm31-beam-{cap:X}.32x').write_bytes(b)
def run(cap):
 env=os.environ.copy();env['MM_TEST_ROM']=str(r/f'TEMPfolder/mm31-beam-{cap:X}.32x');p=subprocess.run([sys.executable,'tools/test_mm_32x.py','busy-auto','1','1','30','0'],env=env,capture_output=True,text=True);out=p.stdout+p.stderr;Path(f'TEMPfolder/mm31-beam-{cap:X}.log').write_text(out);m=re.search(r"[\"']gameplay_updates[\"']: (\d+)",out);h=re.search(r"[\"']longest_renderer_hold[\"']: (\d+)",out);print(hex(cap),p.returncode,m[1]if m else'?',h[1]if h else'?',flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as p:list(p.map(run,caps))
